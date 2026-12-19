"""Obsidian 用に判定定義と参照する出典だけを配布する。"""
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "jp-tax-okf-ontology.zip"
INDEX = """---
okf_version: "0.3"
title: 日本の所得税（個人事業）判定用オントロジー
description: 2026-12-19 収録の資料に基づく参考判定。専門家未確認。
license: CC-BY-4.0
---

# 個人事業の所得税

- [判定の範囲・使い方・テスト](ontology.md)
- [参照する条文と通達](sources/)
- [変更履歴](log.md)

フォルダごと Vault に置き、Accounting の「OKF のルールで判定」でこのフォルダの ontology.md を選びます。
出典を開くには sources フォルダが必要です。申告に使う前に適用年分、原文、専門家の見解を確認してください。

[takeshy / jp-tax-okf](https://github.com/takeshy/jp-tax-okf) ・ [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
この配布版には、リポジトリの計算プログラムや収録資料の全件は含まれません。
"""


def files():
    note = (ROOT / "ontology.md").read_text(encoding="utf-8")
    graph = json.loads(note.split("```jsonld\n", 1)[1].split("\n```", 1)[0])["@graph"]
    refs = {node["dct:references"] for node in graph if node.get("@type") == "dct:BibliographicResource"}
    if not refs or any(not re.fullmatch(r"/sources/[a-z0-9-]+\.md", ref) for ref in refs):
        raise ValueError("出典パスを確認してください")
    yield "index.md", INDEX
    yield "ontology.md", note
    for name in ["LICENSE", "log.md", *sorted(ref[1:] for ref in refs)]:
        yield name, (ROOT / name).read_text(encoding="utf-8")


def write_archive(path):
    entries = list(files())
    with ZipFile(path, "w") as archive:
        for name, text in entries:
            # 改行、順序、時刻、権限を固定し、同じ入力から同じ配布物を作る。
            info = ZipInfo("jp-tax-okf/" + name)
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
