#!/usr/bin/env python3
"""sources/index.md を manifest.json と sources/ の frontmatter から作り直す。

  python3 tools/build_index.py           # 書き換える
  python3 tools/build_index.py --check   # 今の index.md と同じか確かめる（書き換えない）

法令ごとに条の番号順に並べ、附則はその法令の最後に置く。通達・告示・その他は sources/ の type で分ける。
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources"
TODAY = "2026-12-19"  # 未施行かどうかを決める基準日（取得日）
LAWS = [
    ("340AC0000000033", "所得税法"), ("340CO0000000096", "所得税法施行令"), ("340M50000040011", "所得税法施行規則"),
    ("332AC0000000026", "租税特別措置法"), ("332CO0000000043", "租税特別措置法施行令"), ("332M50000040015", "租税特別措置法施行規則"),
    ("410M50000040043", "電子帳簿保存法施行規則"), ("337AC0000000066", "国税通則法"), ("337CO0000000135", "国税通則法施行令"),
]
OTHERS = [("Tax Circular", "通達"), ("Public Notice", "告示"), ("NTA Guidance", "国税庁の案内（法令・通達ではない）"), ("Government Publication", "その他")]


def key(e: dict):
    if e.get("suppl"):
        return (1, int(e["suppl"]["article"]), 0, 0, 0, "")
    a = re.search(r"Article_(\d+)(?:_(\d+))?", e["elm"])
    par = re.search(r"Paragraph_(\d+)", e["elm"])
    it = re.search(r"Item_(\d+)", e["elm"])
    return (0, int(a.group(1)), int(a.group(2) or 0), int(par.group(1)) if par else 0,
            int(it.group(1)) if it else 0, e.get("revision_id", ""))


def front(p: Path, k: str) -> str:
    m = re.search(rf'^{k}:\s*"?(.*?)"?$', p.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else ""


def build() -> str:
    entries = json.loads((ROOT / "tools" / "manifest.json").read_text(encoding="utf-8"))["sources"]
    out = []
    for law_id, name in LAWS:
        es = sorted((e for e in entries if e["law_id"] == law_id), key=key)
        if not es:
            continue
        out.append(f"# {name}\n")
        for e in es:
            line = f"* [{e['label']}（{e['caption']}）]({e['file']}.md)"
            rid = e.get("revision_id")
            if rid:
                d = rid.split("_")[1]
                d = f"{d[:4]}-{d[4:6]}-{d[6:]}"
                if d > TODAY:
                    line += f" - 未施行（{d}施行版）"
                elif "旧条文" in e["label"]:
                    line += " - 旧条文"
                else:
                    line += f" - 過去の版（{d}施行版）"
            out.append(line)
        out.append("")
    files = sorted(p for p in SOURCES.glob("*.md") if p.name != "index.md")
    pages = [p for p in files if front(p, "type") == "Statute Provision" and front(p, "x-jptax-page-check") == "true"]
    if pages:
        out.append("# 改正法の附則（衆議院のページから）\n")
        out += [f"* [{front(p, 'title')}]({p.name})" for p in pages]
        out.append("")
    for typ, head in OTHERS:
        items = [p for p in files if front(p, "type") == typ]
        if items:
            out.append(f"# {head}\n")
            out += [f"* [{front(p, 'title')}]({p.name})" for p in items]
            out.append("")
    text = "\n".join(out).rstrip() + "\n"
    missing = [p.name for p in files if f"({p.name})" not in text]
    if missing:
        raise SystemExit(f"index に載らない写し: {missing}")
    return text


def main() -> int:
    text = build()
    idx = SOURCES / "index.md"
    if "--check" in sys.argv:
        same = idx.read_text(encoding="utf-8") == text
        print("OK   sources/index.md" if same else "DIFF sources/index.md")
        return 0 if same else 1
    idx.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
