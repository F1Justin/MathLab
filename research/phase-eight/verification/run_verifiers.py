#!/usr/bin/env python3
"""Replay Phase Eight primary certificates and record source hashes.

The primary path uses only the standard library. Optional independent algebra
checks require python-flint; optional kernel checks use the formal project's
Lean toolchain. Results are acceptance receipts, not substitutes for the
analytic and combinatorial proofs in the notes.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
BASE = "529dca03680f98aca20f9e06b7ee059aa4e2dc5b"

def one(task):
    name, command, cwd = task
    begin = time.perf_counter()
    result = subprocess.run(command, cwd=cwd, text=True, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, timeout=600)
    return {
        "name": name,
        "command": [str(x) for x in command],
        "working_directory": str(cwd.relative_to(REPO)),
        "exit_code": result.returncode,
        "elapsed_seconds": round(time.perf_counter() - begin, 3),
        "output": result.stdout,
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--with-lean", action="store_true")
    parser.add_argument("--with-independent-motzkin", action="store_true")
    parser.add_argument("--output", type=Path,
                        default=HERE / "verification/final-verification.json")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O; assertions must be enabled.")
    rel = Path("research/phase-eight")
    tasks = [
        ("schubert_all_ranks", [sys.executable, str(rel/"schubert/verify_fixed_heights.py")], REPO),
        ("wt_fourier_certificates", [sys.executable, str(rel/"wt/verify_negative_mass.py")], REPO),
        ("gamma_continuous_halfline", [sys.executable, str(rel/"ordered/check_gamma_bridge.py")], REPO),
        ("gamma_three_way_small_cases", [sys.executable, str(rel/"verification/gamma-small-check.py")], REPO),
    ]
    if args.with_independent_motzkin:
        tasks.append(("independent_motzkin_identities",
                      [sys.executable, str(rel/"verification/independent_motzkin_audit.py")], REPO))
    if args.with_lean:
        lake = os.environ.get("MATHLAB_LAKE") or shutil.which("lake")
        if not lake:
            raise SystemExit("Set MATHLAB_LAKE or add the declared Lean toolchain to PATH.")
        tasks.append(("height_four_lean_kernel",
                      [lake, "env", "lean", "../research/phase-eight/lean/HeightFourPositivity.lean"],
                      REPO/"formal"))
    results = []
    with ThreadPoolExecutor(max_workers=3) as pool:
        for future in as_completed([pool.submit(one, task) for task in tasks]):
            result = future.result()
            results.append(result)
            print(json.dumps({k: result[k] for k in
                  ("name", "exit_code", "elapsed_seconds")}), flush=True)
    source_hashes = {}
    for path in sorted(HERE.rglob("*")):
        if path.is_file() and path.suffix in (".py", ".lean", ".md"):
            source_hashes[str(path.relative_to(HERE))] = hashlib.sha256(path.read_bytes()).hexdigest()
    for path in (REPO/"formal/lean-toolchain", REPO/"formal/lake-manifest.json"):
        if path.exists():
            source_hashes[str(path.relative_to(REPO))] = hashlib.sha256(path.read_bytes()).hexdigest()
    receipt = {
        "date_utc": datetime.now(timezone.utc).isoformat(),
        "base_commit": BASE,
        "python": platform.python_version(),
        "python_optimization": sys.flags.optimize,
        "source_sha256": source_hashes,
        "checks": sorted(results, key=lambda r:r["name"]),
        "all_passed": all(r["exit_code"] == 0 for r in results),
        "scope": {
            "full_ordered_conjecture": "open",
            "full_signed_wt_sharp_width": "open",
            "row_18420_pure_kernel_and_combinatorial_bridge": "open",
            "elementary_partition_propagation": "open",
            "schubert_lean": "four H=4 numerator positivity statements only"
        },
    }
    args.output.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"all_passed": receipt["all_passed"],
                      "checks": len(results),
                      "receipt": str(args.output.relative_to(REPO))}), flush=True)
    if not receipt["all_passed"]:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
