#!/usr/bin/env python3
"""減価償却資産の耐用年数等に関する省令 別表第八（定額法の償却率）を e-Gov から取り、JSON にする。

  python3 tools/rates.py --write   # references/data/teigaku-shokyakuritsu.json を作り直す
  python3 tools/rates.py --check   # 今の e-Gov の表と JSON を照合する（書き換えない）

別表第八は「平成十九年四月一日以後に取得をされた減価償却資産の定額法の償却率表」。
"""
import argparse, json, sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import regen

LAW_ID = "340M50000040015"
TABLE_TITLE = "別表第八"
OUT = regen.ROOT / "references" / "data" / "teigaku-shokyakuritsu.json"
DIGITS = {c: i for i, c in enumerate("〇一二三四五六七八九")}


def kanji_positional(s: str) -> str:
    """「一〇」→「10」、「〇・二五〇」→「0.250」。位取り記数の漢数字だけを扱う。"""
    out = []
    for ch in s.strip():
        if ch in DIGITS:
            out.append(str(DIGITS[ch]))
        elif ch == "・":
            out.append(".")
        else:
            raise ValueError(f"想定外の文字: {s!r}")
    return "".join(out)


def find_table(full: dict) -> dict:
    def walk(n):
        if isinstance(n, dict):
            if n.get("tag") == "AppdxTable":
                yield n
                return
            for c in n.get("children", []):
                yield from walk(c)
    for t in walk(full["law_full_text"]):
        title = regen.child(t, "AppdxTableTitle")
        if title and regen.inline(title).strip() == TABLE_TITLE:
            return t
    raise SystemExit(f"{TABLE_TITLE} が見つからない")


def parse(full: dict) -> dict:
    table = find_table(full)
    rows = []
    def walk(n):
        if isinstance(n, dict):
            if n.get("tag") == "TableRow":
                cols = [regen.inline(c).strip() for c in n["children"] if isinstance(c, dict) and c["tag"] == "TableColumn"]
                rows.append(cols)
                return
            for c in n.get("children", []):
                walk(c)
    walk(table)
    rates = {}
    for cols in rows:
        if len(cols) != 2 or not cols[0] or not cols[1]:
            continue
        try:
            years, rate = int(kanji_positional(cols[0])), kanji_positional(cols[1])
        except ValueError:
            continue  # 見出しの行（耐用年数／償却率、年）
        rates[str(years)] = rate
    info = full["revision_info"]
    return {
        "title": "減価償却資産の耐用年数等に関する省令 別表第八（平成十九年四月一日以後に取得をされた減価償却資産の定額法の償却率表）",
        "law_id": LAW_ID,
        "law_revision_id": info["law_revision_id"],
        "source": f"{regen.API}/law_data/{info['law_revision_id']}?response_format=json",
        "rates": rates,
    }


def main() -> int:
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--write", action="store_true")
    a = p.parse_args()
    new = parse(regen.fetch_json(f"{regen.API}/law_data/{LAW_ID}?response_format=json"))
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    same = old.get("rates") == new["rates"] and old.get("law_revision_id") == new["law_revision_id"]
    print(("OK  " if same else "DIFF") + f" 別表第八 {len(new['rates'])}件  {old.get('law_revision_id')} -> {new['law_revision_id']}")
    if a.write and not same:
        new["retrieved_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        OUT.write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0 if same or a.write else 1


if __name__ == "__main__":
    sys.exit(main())
