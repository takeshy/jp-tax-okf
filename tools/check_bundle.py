#!/usr/bin/env python3
"""バンドルが OKF v0.3 の約束と、このバンドル独自の約束を守っているかを調べる。

  python3 tools/check_bundle.py      # 問題があれば終了コード1

調べること:
  - .md の frontmatter が YAML として読めるか、concept に type があるか
  - サブディレクトリの index.md に frontmatter がないか、log.md の日付見出し
  - リンクとパス項目（resource など）がバンドル内で解決するか
  - 脚注のラベルが sources[].id にあるか、sources の id が本文で使われているか
  - Attested Computation に runtime と attester があるか
  - superseded_by が status: deprecated と一緒か、stale_after が読めるか
PyYAML が必要（pip install pyyaml）。
"""
import re, sys
from datetime import date, datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RESERVED = {"index.md", "log.md"}
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
FOOT_REF = re.compile(r"\[\^([^\]]+)\](?!:)")
FOOT_DEF = re.compile(r"^\[\^([^\]]+)\]:", re.M)
errors, warnings = [], []


def err(p, m): errors.append(f"{p.relative_to(ROOT)}: {m}")
def warn(p, m): warnings.append(f"{p.relative_to(ROOT)}: {m}")


def split(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return "BROKEN", text
    return text[4:end], text[end + 5:]


def resolve(src: Path, target: str):
    if re.match(r"^[a-z][a-z0-9+.-]*:", target):
        return None  # 外部 URL
    target = target.split("#", 1)[0]
    if not target:
        return None
    p = (ROOT / target.lstrip("/")) if target.startswith("/") else (src.parent / target)
    return p.resolve()


def strip_code(body):
    return re.sub(r"```.*?```", "", body, flags=re.S)


def check_target(src, target, what):
    p = resolve(src, target)
    if p is None:
        return
    if ROOT not in p.parents and p != ROOT:
        err(src, f"{what} がバンドルの外を指している: {target}")
    elif not p.exists():
        warn(src, f"{what} の行き先がない: {target}")


def check_concept(p, fm, body):
    if not isinstance(fm, dict):
        err(p, "frontmatter がマッピングでない"); return
    if not fm.get("type"):
        warn(p, "type がない（概念として扱われない）"); return
    for key in ("resource", "computation", "superseded_by"):
        if fm.get(key):
            check_target(p, str(fm[key]), key)
    for key in ("executor", "attester"):
        if isinstance(fm.get(key), dict) and fm[key].get("resource"):
            check_target(p, fm[key]["resource"], f"{key}.resource")
    ids = set()
    for s in fm.get("sources") or []:
        if not isinstance(s, dict) or not s.get("resource"):
            err(p, "sources の項目に resource がない"); continue
        if s.get("id"):
            ids.add(s["id"])
        if str(s["resource"]).startswith("/"):
            check_target(p, s["resource"], "sources.resource")
    text = strip_code(body)
    refs, defs = set(FOOT_REF.findall(text)), set(FOOT_DEF.findall(text))
    for r in refs - ids:
        err(p, f"脚注 [^{r}] に対応する sources の id がない")
    for r in refs - defs:
        err(p, f"脚注 [^{r}] の定義行がない")
    for i in ids - refs:
        warn(p, f"sources の id '{i}' が本文で使われていない")
    if fm.get("type") == "Attested Computation":
        if not fm.get("runtime") or not fm.get("attester"):
            err(p, "Attested Computation に runtime か attester がない")
    if fm.get("superseded_by") and fm.get("status") != "deprecated":
        err(p, "superseded_by は status: deprecated のときだけ使う")
    sa = fm.get("stale_after")
    if sa:
        try:
            sa if isinstance(sa, (date, datetime)) else datetime.fromisoformat(str(sa).replace("Z", "+00:00"))
        except ValueError:
            err(p, f"stale_after が読めない: {sa}")
    return True


def main():
    concepts = 0
    for p in sorted(ROOT.rglob("*.md")):
        rel = p.relative_to(ROOT)
        if "node_modules" in rel.parts or any(part.startswith(".") for part in rel.parts):
            continue
        text = p.read_text(encoding="utf-8")
        raw, body = split(text)
        if raw == "BROKEN":
            err(p, "frontmatter が閉じていない"); continue
        fm = None
        if raw is not None:
            try:
                fm = yaml.safe_load(raw)
            except yaml.YAMLError as e:
                err(p, f"frontmatter が YAML として読めない: {e}"); continue
        if p.name == "index.md":
            if fm is not None and p.parent != ROOT:
                err(p, "サブディレクトリの index.md に frontmatter がある")
            if p.parent == ROOT and not (fm or {}).get("okf_version"):
                warn(p, "ルートの index.md に okf_version がない")
        elif p.name == "log.md":
            if fm is not None:
                err(p, "log.md に frontmatter がある")
            for h in re.findall(r"^## (.+)$", body, re.M):
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", h.strip()):
                    err(p, f"log.md の見出しが YYYY-MM-DD でない: {h}")
        elif fm is None:
            pass  # README など。概念ではない
        elif check_concept(p, fm, body):
            concepts += 1
        for target in LINK.findall(strip_code(body)):
            check_target(p, target, "リンク")
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("error:", e)
    print(f"概念 {concepts} 件、エラー {len(errors)} 件、警告 {len(warnings)} 件")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
