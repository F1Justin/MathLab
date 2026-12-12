#!/usr/bin/env python3
"""Prepare a fresh Lean 4.33.1 tree from the v1.0.0 reproduction package.

Usage: python3 prepare.py PATH/TO/lean NEW_DIRECTORY
Requires Python 3.10+ and Git. Runs offline and does not invoke Lean or Lake.
"""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

PORT = Path(__file__).resolve().parent
INPUTS_SHA = "b5c3076ea0d0265f657321c206bcd1eaa1515a286f535567c179ba4c577faac5"
SCRIPT_SHA = "bc58dce3c13d4ffc5d5416fc6cc4813e7dfdd66554eae215c958797370e7a978"
OLD_MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
NEW_MATHLIB = "0df444a360eaa60ab8c11dca51a86af692955474"
CONFIG = {
    "lean-toolchain": "3aac669c7a910ec2389f4e4f921b605adf6ebf2d1e0c9b9cd0be4d33f3f5db71",
    "lakefile.toml": "1eeab8b41a2c1da3c4deb02f64488261740274c5c0bf297cfda974674a1f2b71",
    "lake-manifest.json": "c8ffc0d59f492007162fe54c68396e4b9f2f305fcf69210a7fbaf0b18fcd8cd9",
}
FIXED_LEAN = {
    "Erdos66.lean",
    "StatementCheck.lean",
    "Verify.lean",
    "FormalConjectures/ErdosProblems/66.lean",
    "FormalConjecturesForMathlib/Algebra/Group/Indicator.lean",
    "FormalConjecturesForMathlib/Combinatorics/Additive/Convolution.lean",
}


def digest(data):
    return sha256(data).hexdigest()


def checked(root, name, expected):
    path = root / name
    if not path.is_file() or path.resolve() != path:
        raise ValueError(f"Missing regular file: {name}")
    data = path.read_bytes()
    if digest(data) != expected:
        raise ValueError(f"SHA-256 mismatch: {name}")
    return data


def read_release(root):
    manifest = checked(root, "INPUTS.sha256", INPUTS_SHA)
    script = checked(root, "verify.sh", SCRIPT_SHA)
    files = {}
    for row in manifest.decode("utf-8").splitlines():
        checksum, name = row.split("  ", 1)
        files[name] = checked(root, name, checksum)
    lean = {name for name in files if name.endswith(".lean")}
    if len(files) != 209 or len(lean) != 203 or not FIXED_LEAN <= lean:
        raise ValueError("Unexpected v1.0.0 inventory")
    if script.count(OLD_MATHLIB.encode()) != 1:
        raise ValueError("Expected a single Mathlib pin in verify.sh")
    return files, script.replace(OLD_MATHLIB.encode(), NEW_MATHLIB.encode())


def apply_patch(stage, allowed):
    patch = (PORT / "compat.patch").read_bytes()
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CEILING_DIRECTORIES=str(stage.parent), LC_ALL="C")

    def git_apply(*flags):
        run = subprocess.run(
            ["git", "apply", "--no-index", "-p1", "--whitespace=error-all", *flags],
            cwd=stage, env=env, input=patch, capture_output=True,
        )
        if run.returncode:
            raise ValueError("Git could not apply compat.patch to the v1.0.0 sources")
        return run.stdout

    edits = set()
    for record in git_apply("--numstat", "-z").decode("utf-8").split("\0"):
        if not record:
            continue
        added, removed, name = record.split("\t", 2)
        if name not in allowed or not added.isdecimal() or not removed.isdecimal():
            raise ValueError("Expected only edits to existing Erdos66/*.lean files")
        edits.add(name)
    if not edits:
        raise ValueError("Empty compatibility patch")
    git_apply()
    return edits


def manifest(files):
    return "".join(f"{digest(data)}  {name}\n" for name, data in files.items()).encode()


def prepare(source, output):
    if output.exists() or output.is_symlink():
        raise ValueError("Choose an output directory that does not already exist")
    if output.resolve().is_relative_to(source):
        raise ValueError("Keep the output directory outside the original release")
    files, script = read_release(source)
    config = {name: checked(PORT, name, checksum) for name, checksum in CONFIG.items()}
    packages = json.loads(config["lake-manifest.json"])["packages"]
    if [p["rev"] for p in packages if p["name"] == "mathlib"] != [NEW_MATHLIB]:
        raise ValueError("Unexpected Mathlib revision in the port")
    allowed = {n for n in files if n.startswith("Erdos66/") and n.endswith(".lean")}
    with TemporaryDirectory(dir=output.parent) as tmp:
        stage = Path(tmp).resolve()
        for name, data in files.items():
            path = stage / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        edits = apply_patch(stage, allowed)
        actual = {p.relative_to(stage).as_posix() for p in stage.rglob("*") if p.is_file()}
        if actual != files.keys() or any(p.is_symlink() for p in stage.rglob("*")):
            raise ValueError("Compatibility patch changed the source inventory")
        for name in files.keys() - edits:
            checked(stage, name, digest(files[name]))
        for name in edits:
            files[name] = (stage / name).read_bytes()

    files.update(config)
    files["INPUTS.sha256"] = manifest(files)
    files["verify.sh"] = script
    files["SHA256SUMS"] = manifest(dict(sorted(files.items())))
    output.mkdir()
    for name, data in files.items():
        path = output / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    (output / "verify.sh").chmod(0o755)
    for name, data in files.items():
        checked(output, name, digest(data))
    print(f"Prepared 203 Lean sources for 4.33.1 with {len(edits)} compatibility edits.")
    print("The theorem entry points, upstream modules and verification declarations are unchanged.")
    print(f"{digest(files['INPUTS.sha256'])}  INPUTS.sha256")
    print(f"{digest(script)}  verify.sh")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", type=Path, help="lean directory of the v1.0.0 release")
    parser.add_argument("output", type=Path, help="new directory in an existing parent")
    args = parser.parse_args()
    try:
        prepare(args.source.resolve(), args.output.parent.resolve() / args.output.name)
    except OSError as exc:
        parser.exit(1, f"Preparation failed: {exc.strerror}\n")
    except ValueError as exc:
        parser.exit(1, f"Preparation failed: {exc}\n")
