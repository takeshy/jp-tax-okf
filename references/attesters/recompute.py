#!/usr/bin/env python3
"""受領証を検証する（LLMを使わない決定的な検査）。

1. receipt の code_sha256 が、バンドル内の計算ファイルの今の内容と一致するか
2. 計算が使うデータファイル（DATA_FILES）があれば、data_sha256 が今の内容と一致するか
3. 同じ params で計算し直した結果が receipt の result と一致するか

  python3 references/attesters/recompute.py < receipt.json
出力: {"ok": true} または {"ok": false, "reason": "..."}
"""
import hashlib, importlib.util, json, sys
from pathlib import Path

BUNDLE = Path(__file__).resolve().parents[2]


def attest(receipt: dict) -> dict:
    rel = receipt.get("computation", "")
    path = (BUNDLE / rel.lstrip("/")).resolve()
    if BUNDLE not in path.parents or not path.is_file():
        return {"ok": False, "reason": f"計算ファイルが見つからない: {rel}"}
    if hashlib.sha256(path.read_bytes()).hexdigest() != receipt.get("code_sha256"):
        return {"ok": False, "reason": "計算ファイルの内容が受領証と違う"}
    for rel_data, digest in (receipt.get("data_sha256") or {}).items():
        dp = (BUNDLE / rel_data.lstrip("/")).resolve()
        if BUNDLE not in dp.parents or not dp.is_file():
            return {"ok": False, "reason": f"データファイルが見つからない: {rel_data}"}
        if hashlib.sha256(dp.read_bytes()).hexdigest() != digest:
            return {"ok": False, "reason": f"データファイルの内容が受領証と違う: {rel_data}"}
    spec = importlib.util.spec_from_file_location("okf_attest", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    declared = {"/" + str(Path(f).resolve().relative_to(BUNDLE)) for f in getattr(mod, "DATA_FILES", [])}
    if declared != set((receipt.get("data_sha256") or {}).keys()):
        return {"ok": False, "reason": "受領証のデータファイルの一覧が計算の宣言と違う"}
    again = mod.run(receipt.get("params", {}))
    if again != receipt.get("result"):
        return {"ok": False, "reason": f"計算し直した結果が違う: {again}"}
    return {"ok": True}


if __name__ == "__main__":
    print(json.dumps(attest(json.load(sys.stdin)), ensure_ascii=False))
