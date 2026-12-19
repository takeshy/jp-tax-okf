#!/usr/bin/env python3
"""e-Gov 法令API v2 から条文を取り直し、sources/*.md を作り直す／照合する。

標準ライブラリだけで動く。

  python3 tools/regen.py --check       # 現在の条文と sources/ の写しを照合（書き換えない）
  python3 tools/regen.py --write       # sources/ を取り直した条文で書き換える
  python3 tools/regen.py --revisions   # 各法令の未施行の改正（UnEnforced）を一覧する
  python3 tools/regen.py --check --fixtures tools/tests/fixtures   # ネットに出ず JSON から照合

manifest.json の各項目:
  file         sources/<file>.md
  law_id       e-Gov の法令ID（例 340AC0000000033 = 所得税法）
  revision_id  省略可。指定すると、その改正版に固定して取る（未施行版を見るとき）
  elm          取り出す要素（例 MainProvision-Article_37, MainProvision-Article_45-Paragraph_1）
  suppl        省略可。改正法の附則を取るとき {"amend_law_num": "令和八年三月三一日法律第一二号",
               "article": "35", "items": ["5"]}。法令全体を取り、その改正法の附則から条を取り出す。
               items を書くと、その条の第1項の柱書と、挙げた号だけを描画する。
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API = "https://laws.e-gov.go.jp/api/2"
ROOT = Path(__file__).resolve().parent.parent
MANIFEST = Path(__file__).resolve().parent / "manifest.json"
FENCE_OPEN = "```text"
FENCE_CLOSE = "```"
IGNORED_TAGS = {"Rt"}  # ルビの読みは本文に含めない


# ---------------------------------------------------------------- 取得

def api_url(entry: dict) -> str:
    target = entry.get("revision_id") or entry["law_id"]
    params = {"response_format": "json"}
    if entry.get("elm"):
        params["elm"] = entry["elm"]
    return f"{API}/law_data/{target}?{urllib.parse.urlencode(params)}"


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as res:
        return json.load(res)


_FULL_CACHE: dict[str, dict] = {}


def find_suppl_article(full: dict, suppl: dict) -> dict:
    def walk(n):
        if isinstance(n, dict):
            if n.get("tag") == "SupplProvision":
                yield n
                return
            for c in n.get("children", []):
                yield from walk(c)
    for sp in walk(full["law_full_text"]):
        if sp.get("attr", {}).get("AmendLawNum") == suppl["amend_law_num"]:
            for a in sp.get("children", []):
                if isinstance(a, dict) and a.get("tag") == "Article" and a["attr"].get("Num") == suppl["article"]:
                    return a
    raise SystemExit(f"附則が見つからない: {suppl}")


def load(entry: dict, fixtures: Path | None) -> dict:
    if fixtures:
        return json.loads((fixtures / f"{entry['file']}.json").read_text(encoding="utf-8"))
    if not entry.get("suppl"):
        return fetch_json(api_url(entry))
    key = entry.get("revision_id") or entry["law_id"]
    if key not in _FULL_CACHE:
        _FULL_CACHE[key] = fetch_json(api_url({**entry, "elm": None}))
    full = _FULL_CACHE[key]
    return {"law_info": full["law_info"], "revision_info": full["revision_info"],
            "law_full_text": find_suppl_article(full, entry["suppl"])}


# ---------------------------------------------------------------- 描画

def inline(node) -> str:
    if isinstance(node, str):
        return node
    if node.get("tag") in IGNORED_TAGS:
        return ""
    return "".join(inline(c) for c in node.get("children", []))


def child(node: dict, tag: str):
    for c in node.get("children", []):
        if isinstance(c, dict) and c.get("tag") == tag:
            return c
    return None


def sentence_text(node) -> str:
    if node is None:
        return ""
    cols = [c for c in node.get("children", []) if isinstance(c, dict) and c.get("tag") == "Column"]
    if cols:
        return "　".join(inline(c) for c in cols)
    return inline(node)


LEVELS = ["Item", "Subitem1", "Subitem2", "Subitem3", "Subitem4", "Subitem5"]


def render_item(node: dict, lines: list[str]) -> None:
    tag = node["tag"]
    title = inline(child(node, f"{tag}Title") or "")
    body = sentence_text(child(node, f"{tag}Sentence"))
    lines.append(f"{title}　{body}" if title else body)
    for c in node.get("children", []):
        if isinstance(c, dict) and c.get("tag") in LEVELS:
            render_item(c, lines)
        elif isinstance(c, dict) and c.get("tag") not in (f"{tag}Title", f"{tag}Sentence"):
            warn(f"未対応の要素 {c.get('tag')} を読み飛ばしました")


def render_paragraph(node: dict, lines: list[str], article_title: str | None) -> None:
    num = inline(child(node, "ParagraphNum") or "")
    prefix = num or article_title or ""
    body = sentence_text(child(node, "ParagraphSentence"))
    lines.append(f"{prefix}　{body}" if prefix else body)
    for c in node.get("children", []):
        if not isinstance(c, dict):
            continue
        if c.get("tag") == "Item":
            render_item(c, lines)
        elif c.get("tag") not in ("ParagraphNum", "ParagraphSentence", "ParagraphCaption"):
            warn(f"未対応の要素 {c.get('tag')} を読み飛ばしました")


def only_items(article: dict, items: list[str]) -> dict:
    """第1項の柱書と、指定した号だけを残した条を作る（附則の施行期日の条など、長い条の一部を引くため）。"""
    out = {**article, "children": []}
    first = True
    for c in article.get("children", []):
        if isinstance(c, dict) and c.get("tag") == "Paragraph":
            if not first:
                continue
            first = False
            kept = [x for x in c["children"] if not (isinstance(x, dict) and x.get("tag") == "Item")
                    or x["attr"].get("Num") in items]
            out["children"].append({**c, "children": kept})
        else:
            out["children"].append(c)
    return out


def render(full_text: dict, items: list[str] | None = None) -> str:
    if items:
        full_text = only_items(full_text, items)
    lines: list[str] = []
    tag = full_text.get("tag")
    if tag == "Article":
        title = None
        for c in full_text.get("children", []):
            if not isinstance(c, dict):
                continue
            if c["tag"] == "ArticleCaption":
                lines.append(inline(c))
            elif c["tag"] == "ArticleTitle":
                title = inline(c)
            elif c["tag"] == "Paragraph":
                render_paragraph(c, lines, title)
                title = None
    elif tag == "Paragraph":
        render_paragraph(full_text, lines, None)
    elif tag in LEVELS:
        render_item(full_text, lines)
    else:
        raise SystemExit(f"未対応の最上位要素: {tag}")
    return "\n".join(lines)


def warn(msg: str) -> None:
    print(f"warning: {msg}", file=sys.stderr)


# ---------------------------------------------------------------- 書き出し

def yaml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def source_markdown(entry: dict, data: dict, text: str, retrieved: str) -> str:
    info = data["revision_info"]
    law = data["law_info"]
    law_name = info["law_title"]
    title = f"{law_name} {entry['label']}（{entry['caption']}）"
    tags = ", ".join(yaml_str(t) for t in [law_name] + entry.get("tags", []))
    desc = f"{law_name}（{law['law_num']}）{entry['label']}の本文。e-Gov法令API v2から取得した写し。"
    lines = [
        "---",
        "type: Statute Provision",
        f"title: {yaml_str(title)}",
        f"description: {yaml_str(desc)}",
        f"resource: {yaml_str(api_url({**entry, 'revision_id': info['law_revision_id'], 'elm': None if entry.get('suppl') else entry.get('elm')}))}",
        f"tags: [{tags}]",
        f"generated: {{ by: \"process:egov-regen\", at: {yaml_str(retrieved)} }}",
        f"x-jptax-law-id: {yaml_str(law['law_id'])}",
        f"x-jptax-law-num: {yaml_str(law['law_num'])}",
        f"x-jptax-law-revision-id: {yaml_str(info['law_revision_id'])}",
        f"x-jptax-revision-status: {yaml_str(info['current_revision_status'])}",
        f"x-jptax-amendment-enforcement-date: {yaml_str(info['amendment_enforcement_date'] or '')}",
        f"x-jptax-amendment-law-num: {yaml_str(info['amendment_law_num'] or '')}",
        *( [f"x-jptax-suppl-amend-law-num: {yaml_str(entry['suppl']['amend_law_num'])}",
             f"x-jptax-suppl-article: {yaml_str(entry['suppl']['article'])}"]
           + ([f"x-jptax-suppl-items: [{', '.join(yaml_str(i) for i in entry['suppl']['items'])}]"] if entry['suppl'].get('items') else [])
           if entry.get("suppl") else [f"x-jptax-elm: {yaml_str(entry['elm'])}"] ),
        "---",
        "",
        "# 条文",
        "",
    ]
    if entry.get("suppl", {}).get("items"):
        lines += [f"第1項の柱書と、第{'・'.join(entry['suppl']['items'])}号だけを抜き出しています（ほかの号はこの写しにありません）。", ""]
    if entry.get("caption_note"):
        lines += [f"見出し「{entry['caption']}」について: {entry['caption_note']}", ""]
    lines += [FENCE_OPEN, text, FENCE_CLOSE, ""]
    if info["current_revision_status"] != "CurrentEnforced":
        lines += [
            "# 注意",
            "",
            f"この写しは現行ではなく、{info['amendment_enforcement_date']} 施行予定の版"
            f"（{info['law_revision_id']}、状態 {info['current_revision_status']}）です。"
            "どの年分から適用されるかは改正法の附則で決まります。",
            "",
        ]
    return "\n".join(lines)


def extract_text(md: str) -> str | None:
    if FENCE_OPEN not in md:
        return None
    body = md.split(FENCE_OPEN, 1)[1]
    return body.split("\n" + FENCE_CLOSE, 1)[0].strip("\n")


def extract_revision(md: str) -> str | None:
    for line in md.splitlines():
        if line.startswith("x-jptax-law-revision-id:"):
            return json.loads(line.split(":", 1)[1].strip())
    return None


# ---------------------------------------------------------------- コマンド

def cmd_sync(write: bool, fixtures: Path | None) -> int:
    entries = json.loads(MANIFEST.read_text(encoding="utf-8"))["sources"]
    retrieved = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    status = 0
    for entry in entries:
        path = ROOT / "sources" / f"{entry['file']}.md"
        data = load(entry, fixtures)
        text = render(data["law_full_text"], (entry.get("suppl") or {}).get("items"))
        old = path.read_text(encoding="utf-8") if path.exists() else ""
        old_text = extract_text(old)
        old_rev = extract_revision(old)
        new_rev = data["revision_info"]["law_revision_id"]
        same = old_text == text
        mark = "OK  " if same and old_rev == new_rev else ("REV " if same else "DIFF")
        print(f"{mark} {entry['file']}  {old_rev} -> {new_rev}")
        if not same:
            status = 1
            if not write:
                show_diff(old_text or "", text)
        if write and (not same or old_rev != new_rev):
            path.write_text(source_markdown(entry, data, text, retrieved), encoding="utf-8")
    if status and not write:
        print("\n条文が変わっています。--write で sources/ を更新し、それを引く概念の記述も見直してください。")
    return status


def show_diff(old: str, new: str) -> None:
    import difflib
    for line in difflib.unified_diff(old.splitlines(), new.splitlines(), "sources(old)", "e-Gov(new)", lineterm=""):
        print("    " + line)


def cmd_revisions() -> int:
    entries = json.loads(MANIFEST.read_text(encoding="utf-8"))["sources"]
    for law_id in sorted({e["law_id"] for e in entries}):
        data = fetch_json(f"{API}/law_revisions/{law_id}?response_format=json")
        title = data["revisions"][0]["law_title"] if data.get("revisions") else law_id
        future = [r for r in data.get("revisions", []) if r["current_revision_status"] == "UnEnforced"]
        print(f"{title} ({law_id}): 未施行の改正 {len(future)} 件")
        for r in sorted(future, key=lambda r: r["amendment_enforcement_date"]):
            print(f"  {r['amendment_enforcement_date']}  {r['amendment_law_num']}  {r['law_revision_id']}")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--write", action="store_true")
    g.add_argument("--revisions", action="store_true")
    p.add_argument("--fixtures", type=Path, help="API の代わりに読む JSON のディレクトリ（<file>.json）")
    a = p.parse_args()
    if a.revisions:
        return cmd_revisions()
    return cmd_sync(write=a.write, fixtures=a.fixtures)


if __name__ == "__main__":
    sys.exit(main())
