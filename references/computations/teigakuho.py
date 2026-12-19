"""定額法の償却費と必要経費算入額（所得税・個人、平成19年4月1日以後取得）。

concepts/genka-shokyaku/teigakuho.md を実装したもの。
償却率は、入力 rate があればそれを、なければ耐用年数から耐用年数省令 別表第八
（references/data/teigaku-shokyakuritsu.json）で引く。耐用年数は useful_life で渡すか、
asset（{"table": "別表第一", "row": 412} のように別表第一〜第六の表と行）で渡すと
references/data/taiyo-nensu.json から引く。
1円未満の端数処理は取得した法令に定めがないため、切り捨てにしている。
"""
import json
from decimal import Decimal, ROUND_FLOOR
from pathlib import Path

RATES_FILE = Path(__file__).resolve().parents[1] / "data" / "teigaku-shokyakuritsu.json"
LIFE_FILE = RATES_FILE.parent / "taiyo-nensu.json"
DATA_FILES = [RATES_FILE, LIFE_FILE]  # run.py と recompute.py が内容のハッシュを受領証に入れて照合する


def _floor(x: Decimal) -> int:
    return int(x.to_integral_value(rounding=ROUND_FLOOR))


def useful_life(params: dict):
    """耐用年数と、表から引いたときはその行を返す。"""
    asset = params.get("asset")
    life = params.get("useful_life")
    row = None
    if asset is not None:
        tables = json.loads(LIFE_FILE.read_text(encoding="utf-8"))["tables"]
        table = tables.get(asset.get("table"))
        if table is None:
            raise ValueError(f"耐用年数の表がない: {asset.get('table')}（別表第一〜第六）")
        n = int(asset["row"])
        if not 1 <= n <= len(table["rows"]):
            raise ValueError(f"{asset['table']} に行 {n} はない")
        row = table["rows"][n - 1]
        if row["耐用年数"] is None:
            raise ValueError(f"{asset['table']} の行 {n} は見出しの行で、耐用年数がない")
        if life is not None and int(life) != row["耐用年数"]:
            raise ValueError(f"useful_life {life} と表の耐用年数 {row['耐用年数']} が違う")
        life = row["耐用年数"]
    return (int(life) if life is not None else None), row


def run(params: dict) -> dict:
    cost = int(params["acquisition_cost"])
    life, row = useful_life(params)
    if params.get("rate") is not None:
        rate = Decimal(str(params["rate"]))        # 定額法償却率（例 "0.250"）
    else:
        if life is None:
            raise ValueError("rate、useful_life、asset のどれかが要る")
        rates = json.loads(RATES_FILE.read_text(encoding="utf-8"))["rates"]
        if str(life) not in rates:
            raise ValueError(f"別表第八にない耐用年数: {life}")
        rate = Decimal(rates[str(life)])
    months = int(params.get("months_in_service", 12))  # その年に業務に使った月数（1月未満は1月）
    accumulated = int(params.get("accumulated", 0))     # 前年以前の償却費の累積額
    ratio = Decimal(str(params.get("business_ratio", "1")))
    intangible = bool(params.get("intangible", False))
    if not 1 <= months <= 12:
        raise ValueError("months_in_service は 1〜12")
    if not Decimal(0) <= ratio <= Decimal(1):
        raise ValueError("business_ratio は 0〜1")

    full_year = Decimal(cost) * rate                       # 令120条の2第1項1号イ(1)
    this_year = _floor(full_year * months / 12)            # 令132条1項1号イ
    limit = cost if intangible else cost - 1               # 令134条1項2号イ・ロ
    capped = False
    if accumulated + this_year > limit:
        this_year = max(limit - accumulated, 0)
        capped = True
    expense = _floor(Decimal(this_year) * ratio)           # 家事兼用は業務分だけ（令96条）
    result = {
        "rate": str(rate),
        "depreciation": this_year,
        "expense": expense,
        "book_value_after": cost - accumulated - this_year,
        "capped_by_limit": capped,
    }
    if life is not None:
        result["useful_life"] = life
    if row is not None:
        result["asset_row"] = row
    return result
