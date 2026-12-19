"""減価償却資産の処理区分の判定（所得税・個人）。

concepts/genka-shokyaku/shori-kubun.md の手順をそのまま実装したもの。
条文の数値は e-Gov の条文による。中小特例は取得日で新旧の条文を使い分ける
（令和八年法律第十二号附則35条、令和八年政令第九十八号附則9条）。
入力も出力も JSON にできる値だけを使う。
"""
from datetime import date

SHOGAKU_LIMIT = 100_000          # 所得税法施行令138条1項
IKKATSU_LIMIT = 200_000          # 所得税法施行令139条1項
TOKUREI_YEAR_CAP = 3_000_000     # 租税特別措置法28条の2第1項
REFORM_DATE = date(2026, 4, 1)   # 令和八年法律第十二号の施行日（附則1条）

# 取得日が REFORM_DATE より前: 旧条文（附則35条・政令附則9条により従前の例）
# 旧条文（2026-01-01施行版）の従業員500人以下の基準は 2020-04-01施行版の政令から続く。
# それより前の取得日は、このバンドルが取り込んだ条文の範囲外として特例を判定しない。
TOKUREI_OLD = {"limit": 300_000, "employees": 500, "from": date(2020, 4, 1), "until": date(2026, 3, 31),
               "cite": ["/sources/sochiho-28-2-r20260101.md", "/sources/sochiho-shikorei-18-5-r20260101.md",
                        "/sources/sochiho-fusoku-r8-12-35.md", "/sources/sochiho-shikorei-fusoku-r8-98-9.md"]}
# 取得日が REFORM_DATE 以後: 現行条文
TOKUREI_NEW = {"limit": 400_000, "employees": 400, "from": REFORM_DATE, "until": date(2029, 3, 31),
               "cite": ["/sources/sochiho-28-2.md", "/sources/sochiho-shikorei-18-5.md",
                        "/sources/sochiho-fusoku-r8-12-35.md"]}


def run(params: dict) -> dict:
    cost = int(params["acquisition_cost"])
    acquired = date.fromisoformat(params["acquired_on"])
    lease = bool(params.get("lease_asset", False))
    short_life = bool(params.get("useful_life_under_1_year", False))
    lent = bool(params.get("lent_not_main_business", False))
    blue = bool(params.get("blue_return", False))
    employees = params.get("employees")
    used = int(params.get("tokurei_used_this_year", 0))
    months = int(params.get("business_months_this_year", 12))
    if not 1 <= months <= 12:
        raise ValueError("business_months_this_year は 1〜12")

    options, notes = [], []

    if lease:
        notes.append("リース資産はこの判定の対象外（リース期間定額法）。")
        return {"options": options, "notes": notes}

    if (cost < SHOGAKU_LIMIT and not lent) or short_life:
        options.append({
            "method": "shogaku",
            "label": "少額の減価償却資産（全額を業務に使った年の必要経費）",
            "mandatory": True,
            "cite": ["/sources/shotokuzeiho-shikorei-138.md"],
        })
        return {"options": options, "notes": notes}

    if cost < IKKATSU_LIMIT and not lent:
        options.append({
            "method": "ikkatsu",
            "label": "一括償却資産（取得価額の合計の3分の1ずつを3年）",
            "mandatory": False,
            "cite": ["/sources/shotokuzeiho-shikorei-139.md"],
        })

    cap = TOKUREI_YEAR_CAP if months == 12 else TOKUREI_YEAR_CAP * months // 12
    rule = TOKUREI_OLD if acquired < REFORM_DATE else TOKUREI_NEW
    sme = (
        blue and employees is not None and int(employees) <= rule["employees"]
        and rule["from"] <= acquired <= rule["until"]
        and SHOGAKU_LIMIT <= cost < rule["limit"] and not lent
    )
    if sme:
        if used + cost <= cap:
            options.append({
                "method": "chusho_tokurei",
                "label": "中小事業者の少額減価償却資産の特例（全額を必要経費）",
                "mandatory": False,
                "year_cap": cap,
                "cap_remaining_after": cap - used - cost,
                "price_limit": rule["limit"],
                "cite": rule["cite"],
            })
        else:
            notes.append(f"中小特例はその年の限度 {cap} 円を超えるため使えない（使用済み {used} 円）。")

    if blue and SHOGAKU_LIMIT <= cost < rule["limit"] and not lent:
        if employees is None:
            notes.append("従業員数が未入力のため、中小特例は判定していない。")
        if acquired < TOKUREI_OLD["from"]:
            notes.append("2020-04-01より前の取得は、取り込んだ条文の範囲外のため中小特例を判定していない。")

    options.append({
        "method": "normal",
        "label": "通常の減価償却（償却方法を選んでいなければ、令120条の2第1項1号イ・2号の資産は定額法）",
        "mandatory": False,
        "cite": ["/sources/shotokuzeiho-49-1.md", "/sources/shotokuzeiho-shikorei-125.md"],
    })
    return {"options": options, "notes": notes}
