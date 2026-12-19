#!/usr/bin/env python3
"""計算を実行し、受領証（receipt）を JSON で出す。

  python3 references/computations/run.py teigakuho '{"acquisition_cost": 300000, "rate": "0.250", "months_in_service": 4}'

受領証は computations/*.md の executor.receipt に挙げた項目を持つ。
"""
import hashlib, importlib.util, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name: str):
    path = HERE / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"okf_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, path


def execute(name: str, params: dict) -> dict:
    mod, path = load(name)
    receipt = {
        "computation": f"/references/computations/{name}.py",
        "code_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "params": params,
        "result": mod.run(params),
    }
    data = getattr(mod, "DATA_FILES", [])
    if data:
        root = HERE.parents[1]
        receipt["data_sha256"] = {"/" + str(Path(f).resolve().relative_to(root)): hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in data}
    return receipt


if __name__ == "__main__":
    print(json.dumps(execute(sys.argv[1], json.loads(sys.argv[2])), ensure_ascii=False, indent=2))
