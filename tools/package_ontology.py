"""Obsidian 用に分野別の判定定義と、閲覧用の OKF を配布する。"""
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import yaml

ROOT = Path(__file__).resolve().parents[1]
OKF = "Knowledge/jp-tax-okf"
TOPICS = ("asset", "expense", "shared-expense", "blue-return")
NOTES = tuple(f"ontologies/{topic}.md" for topic in TOPICS)
OUT = ROOT / "dist" / "jp-tax-okf-ontology.zip"
INDEX = """---
okf_version: "0.3"
title: 日本の所得税（個人事業）
description: 2026-12-19 収録の資料に基づく参考判定。専門家未確認。
license: CC-BY-4.0
---

# 個人事業の所得税

- [概念と条件](concepts/index.md)
- [計算方法](computations/index.md)
- [条文・通達・公的資料](sources/index.md)
- [変更履歴](log.md)

## 判定ノート

- [減価償却・少額資産](ontologies/asset.md)
- [必要経費](ontologies/expense.md)
- [家事按分](ontologies/shared-expense.md)
- [青色申告特別控除](ontologies/blue-return.md)

減価償却ノートの「確認する処理」は任意の4択です。Accounting では 0.10.0 以降を使ってください。
Accounting の「税務判定」か、LLM Hub・Local LLM Hub の「知識」から判定ノートを選びます。
申告に使う前に適用年分、原文、専門家の見解を確認してください。

[takeshy / jp-tax-okf](https://github.com/takeshy/jp-tax-okf) ・ [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
この閲覧用の配布版には計算プログラムを含みません。
"""


def reading_copy(path):
    text = path.read_text(encoding="utf-8")
    if path.parent.name == "computations" and path.name != "index.md":
        # Keep the explanation and its sources without advertising an executable tool.
        _, header, body = text.split("---\n", 2)
        fields = yaml.safe_load(header)
        fields["type"] = "Calculation Guide"
        for key in ("runtime", "computation", "executor", "attester"):
            fields.pop(key)
        body = re.sub(r"^# 例\n.*?(?=^# |\Z)", "", body, flags=re.S | re.M)
        text = "---\n" + yaml.safe_dump(fields, allow_unicode=True, sort_keys=False) + "---\n" + body
    if path.name == "index.md":
        text = re.sub(r"\]\(([a-z0-9-]+/)\)", r"](\1index.md)", text)
    return text


def files():
    for name in NOTES:
        note = (ROOT / name).read_text(encoding="utf-8")
        graph = json.loads(note.split("```jsonld\n", 1)[1].split("\n```", 1)[0])["@graph"]
        sources = {node["dct:references"] for node in graph if node.get("@type") == "dct:BibliographicResource"}
        if not sources or any(not re.fullmatch(rf"{OKF}/sources/[a-z0-9-]+\.md", ref) for ref in sources):
            raise ValueError(f"{name} の出典パスを確認してください")
        yield f"{OKF}/{name}", note
    yield f"{OKF}/index.md", INDEX
    for name in ("LICENSE", "log.md", "references/data/taiyo-nensu.json", "references/data/teigaku-shokyakuritsu.json"):
        yield f"{OKF}/{name}", (ROOT / name).read_text(encoding="utf-8")
    for folder in ("concepts", "computations", "sources"):
        for path in sorted((ROOT / folder).rglob("*.md")):
            yield f"{OKF}/{path.relative_to(ROOT).as_posix()}", reading_copy(path)


def write_archive(path):
    entries = list(files())
    with ZipFile(path, "w") as archive:
        for name, text in entries:
            # 改行、順序、時刻、権限を固定し、同じ入力から同じ配布物を作る。
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, text.encode("utf-8"), compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    for command in [
        ["node", "tools/ontology/build.mjs", "--check"],
        [sys.executable, "tools/check_bundle.py"],
        [sys.executable, "-m", "unittest", "discover", "-s", "tools/tests"],
    ]:
        subprocess.run(command, cwd=ROOT, check=True)
    OUT.parent.mkdir(exist_ok=True)
    write_archive(OUT)
    print(OUT)
