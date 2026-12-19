"""regen.py の描画が、sources/ の写しと同じ形になるかを確かめる（ネット不要）。"""
import json, sys, unittest
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import regen

MANIFEST = {e["file"]: e for e in json.loads(regen.MANIFEST.read_text(encoding="utf-8"))["sources"]}

class RenderTest(unittest.TestCase):
    def test_fixtures_match_sources(self):
        for fx in sorted((HERE / "fixtures").glob("*.json")):
            with self.subTest(fx.name):
                data = json.loads(fx.read_text(encoding="utf-8"))
                items = (MANIFEST[fx.stem].get("suppl") or {}).get("items")
                md = (regen.ROOT / "sources" / f"{fx.stem}.md").read_text(encoding="utf-8")
                self.assertEqual(regen.render(data["law_full_text"], items), regen.extract_text(md))
                self.assertEqual(data["revision_info"]["law_revision_id"], regen.extract_revision(md))

    def test_items_filter_keeps_only_listed_items(self):
        data = json.loads((HERE / "fixtures" / "sochiho-fusoku-r8-12-1.json").read_text(encoding="utf-8"))
        text = regen.render(data["law_full_text"], ["5"])
        self.assertIn("五　次に掲げる規定　令和九年一月一日", text)
        self.assertNotIn("令和八年五月一日", text)  # 第1号は落とす

    def test_rates_table(self):
        sys.path.insert(0, str(HERE.parent))
        import rates
        self.assertEqual(rates.kanji_positional("一〇〇"), "100")
        self.assertEqual(rates.kanji_positional("〇・二五〇"), "0.250")
        table = json.loads(rates.OUT.read_text(encoding="utf-8"))["rates"]
        self.assertEqual((table["2"], table["4"], table["10"], table["100"]), ("0.500", "0.250", "0.100", "0.010"))
        self.assertEqual(len(table), 99)

class CircularTest(unittest.TestCase):
    """html/ は 2026-12-19 に国税庁から保存した実際のページ（Shift_JIS 宣言、charset ヘッダなし）。"""
    def page(self, name):
        import check_circulars as cc
        return cc.decode((HERE / "html" / f"{name}.html").read_bytes())

    def test_saved_pages(self):
        import check_circulars as cc
        for path, url, text in cc.circulars():
            self.assertIn(cc.squash(text), cc.page_text(self.page(path.stem)), path.stem)
        html = self.page("kihon-tsutatsu-45-1-45-2").replace("50％を超える", "50％以上の")
        self.assertNotIn(cc.squash("50％を超える"), cc.page_text(html))

    def test_decode_charset(self):
        import check_circulars as cc
        raw = '<meta content="text/html; charset=shift_jis" http-equiv="Content-Type"><p>45－1 家事関連費</p>'.encode("cp932")
        self.assertIn("45－1", cc.decode(raw))                # meta の Shift_JIS を cp932 で読む
        self.assertIn("45－1", cc.decode(raw, "Shift_JIS"))   # ヘッダの Shift_JIS も同じ
        self.assertEqual(cc.decode("家事".encode("utf-8")), "家事")  # 宣言がなければ UTF-8

if __name__ == "__main__":
    unittest.main()
