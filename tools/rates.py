#!/usr/bin/env python3
"""減価償却資産の耐用年数等に関する省令の別表を e-Gov から取り、JSON にする。

  python3 tools/rates.py --write   # references/data/ の JSON を作り直す
  python3 tools/rates.py --check   # 今の e-Gov の表と JSON を照合する（書き換えない）

- 別表第八（平成十九年四月一日以後に取得をされた減価償却資産の定額法の償却率表）
  → references/data/teigaku-shokyakuritsu.json
- 別表第一〜第六（資産の種類ごとの耐用年数）→ references/data/taiyo-nensu.json

別表第一〜第六は、表の行を上から順に「行」の番号を振って並べる。結合されたセル（rowspan）と、
細目より左の空欄（上と同じ）は埋める。耐用年数が空の行は、下の行をまとめる見出しの行
（耐用年数 null）。表には字下げの情報がないので、見出しがどこまでの行をまとめるかは
機械的には決めず、行の順序のまま残す。
"""
import argparse, json, sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import regen

LAW_ID = "340M50000040015"
TABLE_TITLE = "別表第八"
OUT = regen.ROOT / "references" / "data" / "teigaku-shokyakuritsu.json"
LIFE_OUT = regen.ROOT / "references" / "data" / "taiyo-nensu.json"
LIFE_TABLES = ["別表第一", "別表第二", "別表第三", "別表第四", "別表第五", "別表第六"]
LIFE_TITLES = {
    "別表第一": "機械及び装置以外の有形減価償却資産の耐用年数表",
    "別表第二": "機械及び装置の耐用年数表",
    "別表第三": "無形減価償却資産の耐用年数表",
    "別表第四": "生物の耐用年数表",
    "別表第五": "公害防止用減価償却資産の耐用年数表",
    "別表第六": "開発研究用減価償却資産の耐用年数表",
}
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


def find_table(full: dict, name: str = TABLE_TITLE) -> dict:
    def walk(n):
        if isinstance(n, dict):
            if n.get("tag") == "AppdxTable":
                yield n
                return
            for c in n.get("children", []):
                yield from walk(c)
    for t in walk(full["law_full_text"]):
        title = regen.child(t, "AppdxTableTitle")
        if title and regen.inline(title).strip() == name:
            return t
    raise SystemExit(f"{name} が見つからない")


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


def table_rows(table: dict) -> list:
    """TableRow ごとに [(rowspan, 文字列)] を返す。"""
    rows = []
    def walk(n):
        if isinstance(n, dict):
            if n.get("tag") == "TableRow":
                rows.append([(int(c.get("attr", {}).get("rowspan") or 1), regen.inline(c).strip().strip("\u3000"))
                             for c in n["children"] if isinstance(c, dict) and c["tag"] == "TableColumn"])
                return
            for c in n.get("children", []):
                walk(c)
    walk(table)
    return rows


def parse_life_table(table: dict) -> dict:
    raw = table_rows(table)
    header = [v for _, v in raw[0]]
    n = len(header)
    if header[-1] != "耐用年数":
        raise SystemExit(f"想定外の見出し: {header}")
    pending = [(0, "")] * n
    prev = [""] * n
    rows = []
    for r in raw[1:]:
        cells, it = [], iter(r)
        for k in range(n):
            left, val = pending[k]
            if left > 0:
                cells.append(val)
                pending[k] = (left - 1, val)
                continue
            span, v = next(it)
            cells.append(v)
            if span > 1:
                pending[k] = (span - 1, v)
        if next(it, None) is not None:
            raise SystemExit(f"列が多すぎる行: {r}")
        if cells[-1] == "年":
            continue  # 単位の行
        for k in range(n - 2):          # 細目より左の空欄は上と同じ
            if not cells[k]:
                cells[k] = prev[k]
        prev = cells
        years = int(kanji_positional(cells[-1])) if cells[-1] else None
        row = {"行": len(rows) + 1}
        row.update(dict(zip(header[:-1], cells[:-1])))
        row["耐用年数"] = years
        rows.append(row)
    return {"columns": header, "rows": rows}


def parse_lives(full: dict) -> dict:
    info = full["revision_info"]
    return {
        "title": "減価償却資産の耐用年数等に関する省令 別表第一〜第六（耐用年数表）",
        "law_id": LAW_ID,
        "law_revision_id": info["law_revision_id"],
        "source": f"{regen.API}/law_data/{info['law_revision_id']}?response_format=json",
        "note": "行は表の上からの行の順（1始まり）。耐用年数が null の行は下の行をまとめる見出し。どこまでをまとめるかは表に字下げの情報がなく決めていない。",
        "tables": {name: {"title": LIFE_TITLES[name], **parse_life_table(find_table(full, name))} for name in LIFE_TABLES},
    }


def compare(label: str, path: Path, new: dict, key: str, count: int, write: bool) -> bool:
    old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    same = old.get(key) == new[key] and old.get("law_revision_id") == new["law_revision_id"]
    print(("OK  " if same else "DIFF") + f" {label} {count}件  {old.get('law_revision_id')} -> {new['law_revision_id']}")
    if write and not same:
        new["retrieved_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        path.write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return same


def main() -> int:
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--write", action="store_true")
    a = p.parse_args()
    full = regen.fetch_json(f"{regen.API}/law_data/{LAW_ID}?response_format=json")
    rates = parse(full)
    lives = parse_lives(full)
    ok = compare("別表第八", OUT, rates, "rates", len(rates["rates"]), a.write)
    n = sum(len(t["rows"]) for t in lives["tables"].values())
    ok = compare("別表第一〜第六", LIFE_OUT, lives, "tables", n, a.write) and ok
    return 0 if ok or a.write else 1


if __name__ == "__main__":
    sys.exit(main())
