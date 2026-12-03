"""Check the published inputs, then elaborate the raw blocks serially."""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
FINAL = "MathLab.PhaseTen.Counterexample."


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_inputs():
    manifest = json.loads((ROOT / "inputs.json").read_text())
    for name, expected in manifest["sha256"].items():
        if digest(ROOT / name) != expected:
            raise SystemExit(f"SHA-256 mismatch: {name}")
    return manifest


def check_axioms(output):
    for name in ("row18420_laguerre", "row18420_not_splits"):
        match = re.search(re.escape(f"'{FINAL}{name}' depends on axioms:") +
                          r"\s*\[([^\]]*)\]", output)
        if not match or set(map(str.strip, match[1].split(","))) != AXIOMS:
            raise SystemExit(f"Unexpected axiom report for {name}:\n{output}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-inputs", action="store_true")
    parser.add_argument("--resume", action="store_true",
                        help="reuse your own successful module receipts in .checked")
    args = parser.parse_args()
    manifest = verify_inputs()
    order = manifest["build_order"]
    print(f"Verified {len(order)} local Lean sources and the pinned project inputs.", flush=True)
    if args.check_inputs:
        return
    lean = shutil.which("lean")
    if not lean:
        raise SystemExit("Install the pinned toolchain and run lake env python3 verify.py.")
    version = subprocess.check_output([lean, "--version"], text=True).strip()
    if "version 4.35.0," not in version:
        raise SystemExit(f"Expected Lean 4.35.0, found {version}")
    out = ROOT / ".checked"
    out.mkdir(exist_ok=True)
    manifest_key = digest(ROOT / "inputs.json")
    env = dict(os.environ)
    env["LEAN_PATH"] = os.pathsep.join([str(out), env.get("LEAN_PATH", "")])
    env["LEAN_NUM_THREADS"] = "1"
    print(version, flush=True)
    for index, name in enumerate(order, 1):
        suffix = Path(*name.split("."))
        obj = (out / suffix).with_suffix(".olean")
        receipt = obj.with_suffix(".json")
        if args.resume and name not in ("AuditRow18420", "Row18420PureKernel") and obj.is_file() and receipt.is_file():
            cached = json.loads(receipt.read_text())
            if cached == [version, manifest_key, digest(obj)]:
                continue
        obj.parent.mkdir(parents=True, exist_ok=True)
        src = (ROOT / "src" / suffix).with_suffix(".lean")
        res = subprocess.run([lean, "-j1", "--root=" + str(ROOT / "src"),
                              "-o", str(obj), str(src)], env=env, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if res.returncode:
            raise SystemExit(f"{name} failed:\n{res.stdout}")
        if name == "Row18420PureKernel":
            check_axioms(res.stdout)
            print(res.stdout, end="", flush=True)
        if index % 50 == 0 or index == len(order):
            print(f"{index}/{len(order)}  {name}", flush=True)
        tmp = receipt.with_suffix(".tmp")
        tmp.write_text(json.dumps([version, manifest_key, digest(obj)]))
        tmp.replace(receipt)
    print("Exact rational mark and labelled-partition coefficient type checked.")


if __name__ == "__main__":
    main()
