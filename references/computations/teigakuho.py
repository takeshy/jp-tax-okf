"""定額法の償却費と必要経費算入額（所得税・個人、平成19年4月1日以後取得）。

concepts/genka-shokyaku/teigakuho.md を実装したもの。
償却率（耐用年数省令の別表）は入力で受け取る。端数処理は条文で未確認のため切り捨て。
"""
from decimal import Decimal, ROUND_FLOOR


def _floor(x: Decimal) -> int:
    return int(x.to_integral_value(rounding=ROUND_FLOOR))


def run(params: dict) -> dict:
    cost = int(params["acquisition_cost"])
    rate = Decimal(str(params["rate"]))            # 定額法償却率（例 "0.250"）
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
    return {
        "depreciation": this_year,
        "expense": expense,
        "book_value_after": cost - accumulated - this_year,
        "capped_by_limit": capped,
    }
