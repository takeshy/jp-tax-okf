"""実行例の期待値をバンドルの計算と照合し、配布先で出典を開けることを確認する。"""
from io import BytesIO
import json
from pathlib import Path
import sys
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "references" / "computations"))
import package_ontology
import aoiro_kojo
import shori_kubun

NOTE = (ROOT / "ontology.md").read_text(encoding="utf-8")
TESTS = json.loads(NOTE.split("```json\n")[1].split("\n```")[0])


class OntologyTest(unittest.TestCase):
    def test_asset_options(self):
        names = {"ShogakuAsset": "shogaku", "ChushoBeforeReform": "chusho_tokurei",
                 "ChushoTokureiOption": "chusho_tokurei", "IkkatsuOption": "ikkatsu", "NormalOption": "normal"}
        for key, item in TESTS["individuals"].items():
            expected = TESTS["expected"][key]
            if item["types"] != ["Asset"] or "unknown" in expected.values():
                continue
            with self.subTest(case=key):
                params = dict(item["values"])
                params["tokurei_used_this_year"] = 0 if params.pop("within_annual_cap") else 3000000
                actual = shori_kubun.run(params)["options"]
                self.assertCountEqual([names[c] for c, status in expected.items() if status == "entailed"],
                                      [o["method"] for o in actual])

    def test_blue_tier(self):
        for key, item in TESTS["individuals"].items():
            params = item["values"]
            if params.get("tax_year") not in (2026, 2027) or "unknown" in TESTS["expected"][key].values():
                continue
            with self.subTest(case=key):
                tier = aoiro_kojo.run(params)["tier"] // 10000
                self.assertEqual([name for name, v in TESTS["expected"][key].items() if v == "entailed"],
                                 [f"Blue{params['tax_year']}Tier{tier}"])

    def test_zip(self):
        first, second = BytesIO(), BytesIO()
        package_ontology.write_archive(first)
        package_ontology.write_archive(second)
        self.assertEqual(first.getvalue(), second.getvalue())
        with ZipFile(first) as archive:
            self.assertIsNone(archive.testzip())
            note = archive.read("jp-tax-okf/ontology.md").decode()
            self.assertEqual(note, NOTE)
            self.assertIn("type: Ontology", note)
            graph = json.loads(note.split("```jsonld\n")[1].split("\n```")[0])["@graph"]
            refs = {node["dct:references"] for node in graph if "dct:references" in node}
            self.assertTrue(refs)
            allowed = {"jp-tax-okf/" + s for s in ("index.md", "log.md", "ontology.md", "LICENSE")}
            self.assertEqual(set(archive.namelist()), allowed | {"jp-tax-okf" + ref for ref in refs})
            for ref in refs:
                self.assertEqual(archive.read("jp-tax-okf" + ref).decode(),
                                 (ROOT / ref[1:]).read_text(encoding="utf-8"))
