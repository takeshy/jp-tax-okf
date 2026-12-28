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


def asset_methods(values):
    params = dict(values)
    params["tokurei_used_this_year"] = 0 if params.pop("within_annual_cap") else 3000000
    return [o["method"] for o in shori_kubun.run(params)["options"]]


class OntologyTest(unittest.TestCase):
    def test_definitions_and_diagrams(self):
        for path, note in NOTES.items():
            with self.subTest(note=path):
                graph = json.loads(note.split("```jsonld\n")[1].split("\n```")[0])["@graph"]
                for node in graph:
                    if "owl:intersectionOf" in node.get("owl:equivalentClass", {}):
                        parts = node["owl:equivalentClass"]["owl:intersectionOf"]["@list"]
                        for parent in node["rdfs:subClassOf"]:
                            self.assertEqual(parts.count(parent), 1, node["@id"])

                section = note.split("## 判定例　")[1].split("## 判定定義")[0]
                goal = next(n for n in graph if n.get("skos:prefLabel") == section.splitlines()[0])
                diagram = section.split("```mermaid\n")[1].split("\n```")[0]
                self.assertIn("未確定", diagram)
                links = re.findall(r"\]\(\.\./sources/([\w-]+)\.md\)", section)
                self.assertCountEqual(["ex:source/" + key for key in links],
                                      [ref["@id"] for ref in goal["dct:source"]])

    def test_asset_options(self):
        names = {"ShogakuAsset": "shogaku", "ChushoBeforeReform": "chusho_tokurei",
                 "ChushoTokureiOption": "chusho_tokurei", "IkkatsuOption": "ikkatsu", "NormalOption": "normal"}
        note = NOTES["ontologies/asset.md"]
        graph = json.loads(note.split("```jsonld\n")[1].split("\n```")[0])["@graph"]
        method = next(n for n in graph if n.get("@id") == "ex:AssetMethod")
        members = method["owl:equivalentClass"]["owl:oneOf"]["@list"]
        self.assertCountEqual([m["@id"] for m in members], ["ex:" + name for name in set(names.values())])
        for key, item in TESTS["individuals"].items():
            expected = TESTS["expected"][key]
            if item["types"] != ["Asset"] or any(expected[c] == "unknown" for c in names):
                continue
            with self.subTest(case=key):
                params = dict(item["values"])
                selected = params.pop("method", None)
                actual = asset_methods(params)
                self.assertCountEqual([names[c] for c in names if expected[c] == "entailed"], actual)
                if selected is not None:
                    self.assertEqual(expected["SelectedOption"], "entailed" if selected in actual else "refuted")

    def test_blue_tier(self):
        for key, item in TESTS["individuals"].items():
            params = item["values"]
            if params.get("tax_year") not in (2026, 2027) or "unknown" in TESTS["expected"][key].values():
                continue
            with self.subTest(case=key):
                result = aoiro_kojo.run(params)
                # 青色申告の承認なしと、2027年分の10万円の段の制限はどちらも tier が 0。
                tiers = [] if result["rules"] is None else [f"Blue{result['rules']}Tier{result['tier'] // 10000}"]
                self.assertEqual([name for name, v in TESTS["expected"][key].items() if v == "entailed"], tiers)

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
            self.assertEqual(len(TESTS["individuals"]), 64)
            self.assertEqual(sum(map(len, TESTS["expected"].values())), 357)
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
