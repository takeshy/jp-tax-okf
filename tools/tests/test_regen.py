"""regen.py の描画が、sources/ の写しと同じ形になるかを確かめる（ネット不要）。"""
import json, sys, unittest
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import regen

class RenderTest(unittest.TestCase):
    def test_fixtures_match_sources(self):
        for fx in sorted((HERE / "fixtures").glob("*.json")):
            with self.subTest(fx.name):
                data = json.loads(fx.read_text(encoding="utf-8"))
                md = (regen.ROOT / "sources" / f"{fx.stem}.md").read_text(encoding="utf-8")
                self.assertEqual(regen.render(data["law_full_text"]), regen.extract_text(md))
                self.assertEqual(data["revision_info"]["law_revision_id"], regen.extract_revision(md))

if __name__ == "__main__":
    unittest.main()
