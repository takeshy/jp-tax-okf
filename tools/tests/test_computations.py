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

class Attester(unittest.TestCase):
    def test_ok_and_tampered(self):
        rc = runner.execute("teigakuho", {"acquisition_cost": 300_000, "rate": "0.250"})
        self.assertTrue(recompute.attest(rc)["ok"])
        rc["result"]["expense"] += 1
        self.assertFalse(recompute.attest(rc)["ok"])
        rc2 = runner.execute("teigakuho", {"acquisition_cost": 300_000, "rate": "0.250"})
        rc2["code_sha256"] = "0" * 64
        self.assertFalse(recompute.attest(rc2)["ok"])

if __name__ == "__main__":
    unittest.main()
