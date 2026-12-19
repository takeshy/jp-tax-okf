"""計算の結果を、条文から手で出した値と照らし合わせる。"""
import sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "references" / "computations"))
sys.path.insert(0, str(ROOT / "references" / "attesters"))
import run as runner
import recompute

def methods(params):
    return [o["method"] for o in runner.execute("shori_kubun", params)["result"]["options"]]

class ShoriKubun(unittest.TestCase):
    base = {"acquired_on": "2026-06-01", "blue_return": True, "employees": 1}
    def test_under_100k_is_mandatory(self):
        self.assertEqual(methods({**self.base, "acquisition_cost": 99_999}), ["shogaku"])
    def test_short_life_is_shogaku_even_if_expensive(self):
        self.assertEqual(methods({**self.base, "acquisition_cost": 500_000, "useful_life_under_1_year": True}), ["shogaku"])
    def test_100k_to_200k(self):
        self.assertEqual(methods({**self.base, "acquisition_cost": 100_000}), ["ikkatsu", "chusho_tokurei", "normal"])
    def test_200k_to_400k(self):
        self.assertEqual(methods({**self.base, "acquisition_cost": 399_999}), ["chusho_tokurei", "normal"])
    def test_400k(self):
        self.assertEqual(methods({**self.base, "acquisition_cost": 400_000}), ["normal"])
    def test_white_return(self):
        self.assertEqual(methods({**self.base, "blue_return": False, "acquisition_cost": 300_000}), ["normal"])
    def test_year_cap(self):
        self.assertEqual(methods({**self.base, "acquisition_cost": 300_000, "tokurei_used_this_year": 2_800_000}), ["normal"])
    def test_start_year_cap(self):  # 4か月営業なら 300万÷12×4 = 100万
        r = runner.execute("shori_kubun", {**self.base, "acquisition_cost": 300_000, "business_months_this_year": 4, "tokurei_used_this_year": 700_000})
        opt = [o for o in r["result"]["options"] if o["method"] == "chusho_tokurei"][0]
        self.assertEqual((opt["year_cap"], opt["cap_remaining_after"]), (1_000_000, 0))
    def test_lent_asset(self):
        self.assertEqual(methods({**self.base, "acquisition_cost": 50_000, "lent_not_main_business": True}), ["normal"])
    def test_after_sunset(self):
        self.assertEqual(methods({**self.base, "acquired_on": "2029-04-01", "acquisition_cost": 300_000}), ["normal"])
    def test_old_rule_300k_limit(self):  # 2026-03-31以前の取得は旧条文（30万円未満）
        old = {**self.base, "acquired_on": "2026-03-31"}
        self.assertEqual(methods({**old, "acquisition_cost": 299_999}), ["chusho_tokurei", "normal"])
        self.assertEqual(methods({**old, "acquisition_cost": 300_000}), ["normal"])
    def test_old_rule_500_employees(self):
        self.assertIn("chusho_tokurei", methods({**self.base, "acquired_on": "2025-06-01", "employees": 450, "acquisition_cost": 250_000}))
        self.assertNotIn("chusho_tokurei", methods({**self.base, "acquired_on": "2026-06-01", "employees": 450, "acquisition_cost": 250_000}))
    def test_before_2020_04_not_judged(self):  # 2020-03-31以前の取得は取り込んだ条文の範囲外
        r = runner.execute("shori_kubun", {**self.base, "acquired_on": "2020-03-31", "acquisition_cost": 250_000})["result"]
        self.assertNotIn("chusho_tokurei", [o["method"] for o in r["options"]])
        self.assertTrue(any("2020-04-01" in n for n in r["notes"]))
        self.assertIn("chusho_tokurei", methods({**self.base, "acquired_on": "2020-04-01", "acquisition_cost": 250_000}))
    def test_missing_employees_note(self):
        r = runner.execute("shori_kubun", {"acquired_on": "2026-06-01", "blue_return": True, "acquisition_cost": 250_000})["result"]
        self.assertTrue(any("従業員数" in n for n in r["notes"]))

class Teigakuho(unittest.TestCase):
    def r(self, **p):
        return runner.execute("teigakuho", p)["result"]
    def test_monthly(self):
        self.assertEqual(self.r(acquisition_cost=300_000, rate="0.250", months_in_service=4)["depreciation"], 25_000)
    def test_limit_leaves_one_yen(self):
        x = self.r(acquisition_cost=300_000, rate="0.250", accumulated=250_000)
        self.assertEqual((x["depreciation"], x["book_value_after"], x["capped_by_limit"]), (49_999, 1, True))
    def test_intangible_to_zero(self):
        x = self.r(acquisition_cost=300_000, rate="0.250", accumulated=250_000, intangible=True)
        self.assertEqual(x["book_value_after"], 0)
    def test_business_ratio(self):
        self.assertEqual(self.r(acquisition_cost=300_000, rate="0.250", business_ratio="0.6")["expense"], 45_000)

    def test_useful_life_lookup(self):
        x = self.r(acquisition_cost=300_000, useful_life=4, months_in_service=4)
        self.assertEqual((x["rate"], x["depreciation"]), ("0.250", 25_000))
    def test_asset_row_lookup(self):  # 別表第一の412行目はパーソナルコンピュータ（4年）
        x = self.r(acquisition_cost=300_000, asset={"table": "別表第一", "row": 412}, months_in_service=4)
        self.assertEqual((x["useful_life"], x["rate"], x["depreciation"]), (4, "0.250", 25_000))
        self.assertIn("パーソナルコンピュータ", x["asset_row"]["細目"])
    def test_asset_row_errors(self):
        with self.assertRaises(ValueError):  # 3行目は見出しの行（耐用年数なし）
            self.r(acquisition_cost=300_000, asset={"table": "別表第一", "row": 3})
        with self.assertRaises(ValueError):  # 年数が表と違う
            self.r(acquisition_cost=300_000, asset={"table": "別表第一", "row": 412}, useful_life=5)
        with self.assertRaises(ValueError):
            self.r(acquisition_cost=300_000, asset={"table": "別表第九", "row": 1})

class AoiroKojo(unittest.TestCase):
    def r(self, **p):
        base = {"blue_return": True, "has_jigyo": True, "double_entry": True, "income_fudosan_jigyo": 5_000_000}
        return runner.execute("aoiro_kojo", {**base, **p})["result"]
    def test_2026_tiers(self):
        self.assertEqual(self.r(tax_year=2026, etax_on_time=True)["amount"], 650_000)
        self.assertEqual(self.r(tax_year=2026, bs_pl_attached=True, filed_on_time=True, yuryo_denshi_choubo=True)["amount"], 650_000)
        self.assertEqual(self.r(tax_year=2026, bs_pl_attached=True, filed_on_time=True)["amount"], 550_000)
        self.assertEqual(self.r(tax_year=2026, bs_pl_attached=True)["amount"], 100_000)
        self.assertEqual(self.r(tax_year=2026, etax_on_time=True, cash_basis_67=True)["amount"], 100_000)
    def test_2027_tiers(self):
        self.assertEqual(self.r(tax_year=2027, etax_on_time=True, books_electronic=True, yuryo_denshi_choubo=True)["amount"], 750_000)
        self.assertEqual(self.r(tax_year=2027, etax_on_time=True, books_electronic=True, denshi_torihiki_measures=True)["amount"], 750_000)
        self.assertEqual(self.r(tax_year=2027, etax_on_time=True, yuryo_denshi_choubo=True)["amount"], 650_000)
        self.assertEqual(self.r(tax_year=2027, bs_pl_attached=True, filed_on_time=True)["amount"], 100_000)
    def test_2027_over_10m_loses_10man(self):
        self.assertEqual(self.r(tax_year=2027, prior2_gross_revenue_jigyo=10_000_001)["amount"], 0)
        self.assertEqual(self.r(tax_year=2027, prior2_gross_revenue_jigyo=10_000_000)["amount"], 100_000)
        self.assertEqual(self.r(tax_year=2027, prior2_gross_revenue_jigyo=20_000_000, cash_basis_67=True)["amount"], 100_000)
    def test_capped_by_income(self):
        self.assertEqual(self.r(tax_year=2026, etax_on_time=True, income_fudosan_jigyo=300_000)["amount"], 300_000)
    def test_not_blue(self):
        self.assertEqual(self.r(tax_year=2026, blue_return=False)["amount"], 0)

class Attester(unittest.TestCase):
    def test_ok_and_tampered(self):
        rc = runner.execute("teigakuho", {"acquisition_cost": 300_000, "rate": "0.250"})
        self.assertTrue(recompute.attest(rc)["ok"])
        rc["result"]["expense"] += 1
        self.assertFalse(recompute.attest(rc)["ok"])
        rc2 = runner.execute("teigakuho", {"acquisition_cost": 300_000, "rate": "0.250"})
        rc2["code_sha256"] = "0" * 64
        self.assertFalse(recompute.attest(rc2)["ok"])
    def test_data_hash(self):
        rc = runner.execute("teigakuho", {"acquisition_cost": 300_000, "useful_life": 4})
        self.assertTrue(recompute.attest(rc)["ok"])
        rc["data_sha256"] = {k: "0" * 64 for k in rc["data_sha256"]}
        self.assertFalse(recompute.attest(rc)["ok"])
        rc.pop("data_sha256")
        self.assertFalse(recompute.attest(rc)["ok"])

if __name__ == "__main__":
    unittest.main()
