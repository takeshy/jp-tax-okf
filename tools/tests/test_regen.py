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

    def test_useful_life_tables(self):
        import json, rates
        d = json.loads(rates.LIFE_OUT.read_text(encoding="utf-8"))
        counts = {k: len(t["rows"]) for k, t in d["tables"].items()}
        self.assertEqual(counts, {"別表第一": 492, "別表第二": 118, "別表第三": 18, "別表第四": 44, "別表第五": 2, "別表第六": 8})
        rows = d["tables"]["別表第一"]["rows"]
        pc = rows[411]
        self.assertEqual((pc["行"], pc["種類"], pc["耐用年数"]), (412, "器具及び備品", 4))
        wood = [x for x in rows if x["構造又は用途"] == "木造又は合成樹脂造のもの" and x["細目"].startswith("店舗用、住宅用")]
        self.assertEqual([x["耐用年数"] for x in wood], [22])
        self.assertIsNone(rows[2]["耐用年数"])  # 見出しの行
        soft = [x for x in d["tables"]["別表第三"]["rows"] if x["種類"] == "ソフトウエア"]
        self.assertEqual([x["耐用年数"] for x in soft], [3, 5])

class CircularTest(unittest.TestCase):
    """html/ は 2026-12-19 に国税庁・衆議院・財務省から保存した実際のページ（Shift_JIS 宣言、charset ヘッダなし。大きいものは .html.gz、PDF は .pdf。決算の手引きの PDF は3ページ目だけ）。"""
    def page(self, name):
        import check_circulars as cc
        return cc.decode(cc.saved_page(HERE / "html", name))

    def test_saved_pages(self):
        import check_circulars as cc, shutil
        if not shutil.which("pdftotext"):
            self.skipTest("pdftotext がない")
        found = [p.stem for p, _, _ in cc.circulars()]
        self.assertIn("nta-kokuji-r7-2", found)  # 告示（Public Notice）も照合の対象
        self.assertIn("sochiho-fusoku-r8-12-33", found)  # 衆議院のページから写した附則も対象
        self.assertIn("zaimusho-kokuji-s42-112", found)  # 財務省の告示の PDF も対象
        self.assertIn("nta-kessan-tebiki-r6", found)     # 国税庁の案内（NTA Guidance）も対象
        for path, url, _ in cc.circulars():
            body = cc.body_text(cc.saved_page(HERE / "html", path.stem))
            for block in cc.text_blocks(path.read_text(encoding="utf-8")):
                self.assertIn(cc.squash(block), body, path.stem)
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
