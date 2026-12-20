"""実行例の期待値をバンドルの計算と照合し、配布先で出典を開けることを確認する。"""
from io import BytesIO
import json
import posixpath
import re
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

NOTES = {path: (ROOT / path).read_text(encoding="utf-8") for path in package_ontology.NOTES}
TESTS = {"individuals": {}, "expected": {}}
for note in NOTES.values():
    for case in re.findall(r"```json\n(.*?)\n```", note, re.S):
        test = json.loads(case)
        if len(test["individuals"]) != 1 or set(test["individuals"]) & TESTS["individuals"].keys():
            raise ValueError("各例に一意の個体が1件必要です")
        for key in TESTS:
            TESTS[key].update(test[key])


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
            refs = set()
            root = "Knowledge/jp-tax-okf/"
            index = archive.read(root + "index.md").decode()
            for path, note in NOTES.items():
                self.assertEqual(archive.read(root + path).decode(), note)
                self.assertIn("type: Ontology", note)
                self.assertIn(f"({path})", index)
                graph = json.loads(note.split("```jsonld\n")[1].split("\n```")[0])["@graph"]
                cited = {node["dct:references"] for node in graph if "dct:references" in node}
                self.assertTrue(cited)
                refs.update(cited)
            self.assertEqual(len(TESTS["individuals"]), 33)
            self.assertEqual(sum(map(len, TESTS["expected"].values())), 162)
            allowed = {"index.md", "log.md", "LICENSE", *NOTES}
            for folder, pattern in (("concepts", "*.md"), ("computations", "*.md"),
                                    ("sources", "*.md"), ("references/data", "*.json")):
                allowed.update(p.relative_to(ROOT).as_posix() for p in (ROOT / folder).rglob(pattern))
            self.assertEqual(set(archive.namelist()), {root + s for s in allowed})
            for ref in refs:
                self.assertEqual(archive.read(ref).decode(),
                                 (ROOT / ref.removeprefix(root)).read_text(encoding="utf-8"))
            for path in sorted(allowed):
                if not path.endswith(".md"):
                    continue
                text = archive.read(root + path).decode()
                if path.startswith("computations/"):
                    self.assertNotIn("Attested Computation", text)
                    self.assertNotIn("/references/computations/", text)
                for link in re.findall(r"\]\(([^):#]+\.(?:md|json))\)", text):
                    self.assertIn(posixpath.normpath(posixpath.join(posixpath.dirname(path), link)), allowed, path)
                for resource in re.findall(r"resource: /([^\s]+)", text):
                    self.assertIn(resource, allowed, path)
