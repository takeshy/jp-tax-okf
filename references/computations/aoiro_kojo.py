"""青色申告特別控除の額（所得税・個人）。

concepts/aoiro/tokubetsu-kojo-2026.md と tokubetsu-kojo-2027.md の x-jptax-tiers を実装したもの。
tax_year が 2027 以上なら 2027-01-01 施行版（令和9年分以後に適用）、それ以外は現行版で判定する。
入力の事実（正規の簿記で記帳しているか等）は利用側が判断して渡す。この計算はその判断をしない。
"""

REFORM_YEAR = 2027  # 令和9年分以後（財務省「令和8年度税制改正」、附則1条5号ロ）

SRC_2026 = "/sources/sochiho-25-2.md"
SRC_2027 = "/sources/sochiho-25-2-r20270101.md"
KISOKU_2026 = "/sources/sochiho-kisoku-9-6.md"
KISOKU_2027 = "/sources/sochiho-kisoku-9-6-r20270101.md"

FACTS = {
    "blue_return": False,             # 青色申告の承認を受けている
    "has_jigyo": False,               # 事業所得を生ずべき事業を営む
    "has_fudosan_jigyo": False,       # 不動産所得を生ずべき事業（事業的規模）を営む
    "cash_basis_67": False,           # 所得税法67条1項（現金主義の特例）の適用を受ける
    "double_entry": False,            # 所得税法施行規則57〜62条・64条のとおり記録し作成（措規9条の6第1項）
    "bs_pl_attached": False,          # 申告書に控除の記載とBS・PL等を添付（2026年版6項）
    "filed_on_time": False,           # 申告書を期限内に提出（2026年版6項）
    "etax_on_time": False,            # 期限内にe-Taxで申告書とBS・PL等の情報を送信
    "books_electronic": False,        # 仕訳帳・総勘定元帳を最初から電磁的記録で備付け・保存（2027年版5項）
    "yuryo_denshi_choubo": False,     # 優良な電子帳簿の要件を満たし、届出書を出している
    "denshi_torihiki_measures": False,  # 特定電子計算機処理システムで電子取引の記録を保存し、届出書を出している（2027年版5項2号）
}


def _int(params, key):
    return int(params.get(key, 0) or 0)


def run(params: dict) -> dict:
    year = int(params["tax_year"])
    f = {k: bool(params.get(k, v)) for k, v in FACTS.items()}
    income_main = max(_int(params, "income_fudosan_jigyo"), 0)          # 控除前の不動産所得＋事業所得
    income_all = max(income_main + _int(params, "income_sanrin"), 0)    # ＋山林所得
    notes = []
    if not f["blue_return"]:
        return {"rules": None, "tier": 0, "amount": 0, "cite": [], "notes": ["青色申告の承認がないため控除はない。"]}

    business = f["has_jigyo"] or f["has_fudosan_jigyo"]
    if year >= REFORM_YEAR:
        rules = "2027"
        main = business and not f["cash_basis_67"] and f["double_entry"] and f["etax_on_time"]
        if main:
            if f["books_electronic"] and (f["yuryo_denshi_choubo"] or f["denshi_torihiki_measures"]):
                tier, para, cap = 750_000, "5", income_main
            else:
                tier, para, cap = 650_000, "4", income_main
            cite = [SRC_2027, KISOKU_2027]
        else:
            rev_f = _int(params, "prior2_gross_revenue_fudosan")
            rev_j = _int(params, "prior2_gross_revenue_jigyo")
            limited = not f["cash_basis_67"] and (
                (f["has_fudosan_jigyo"] and rev_f > 10_000_000) or (f["has_jigyo"] and rev_j > 10_000_000))
            if limited:
                tier, para, cap = 0, "2", 0
                notes.append("前々年分の総収入金額が1000万円を超え、65万円の段にも当たらないため、10万円控除も適用されない。")
                if f["has_fudosan_jigyo"] and f["has_jigyo"]:
                    notes.append("事業所得と不動産所得の事業の両方がある場合、どちらかが1000万円超なら制限されると読んでいる（条文の読み方として未確認）。")
            else:
                tier, para, cap = 100_000, "1", income_all
            cite = [SRC_2027]
    else:
        rules = "2026"
        if year < 2026:
            notes.append("現行条文（2026-12-01施行版）で判定した。2025年分以前の条文とは照らし合わせていない。")
        p3 = business and not f["cash_basis_67"] and f["double_entry"]
        tier = None
        if p3 and f["etax_on_time"]:
            tier, para = 650_000, "4-2"
        elif p3 and f["bs_pl_attached"] and f["filed_on_time"]:
            tier, para = (650_000, "4-1") if f["yuryo_denshi_choubo"] else (550_000, "3")
        if tier:
            cap, cite = income_main, [SRC_2026, KISOKU_2026]
        else:
            tier, para, cap, cite = 100_000, "1", income_all, [SRC_2026]
    amount = min(tier, cap)
    return {"rules": rules, "paragraph": para, "tier": tier, "amount": amount, "cite": cite, "notes": notes}
