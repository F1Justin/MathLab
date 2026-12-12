"""Derive independent-site masks from the geometric graph and replay the exact search."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
base = run_path(str(HERE / "verify-five-triple-prefix.py"))


def instance(info):
    points, edges, contacts, near, bank, rows, palettes, masks = info
    sites = [i for i, row in enumerate(contacts) if len(row) >= 5]
    assert sites == list(range(2744))
    pairs = sorted((a, b) for a in sites for b in near[a] if a < b < len(sites))
    assert len(pairs) == 6888
    yield f"{len(sites)} {len(bank)} {len(pairs)}"
    for i in sites:
        assert all(0 <= a < 1693 for a in contacts[i])
        yield format(palettes[i].nonempty, f"0{len(bank)}b")[::-1]
    for a, b in pairs:
        yield f"{a} {b}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, default=HERE)
    parser.add_argument("--more", type=Path, action="append", default=[])
    parser.add_argument("--executable", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--expect-closed", action="store_true")
    args = parser.parse_args()
    assert sys.flags.optimize == 0
    info = base["read_data"](args.source, args.inputs, args.more)
    points, edges, contacts, near, bank, rows, palettes, masks = info
    data = ("\n".join(instance(info)) + "\n").encode()
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "independent.txt"
        path.write_bytes(data)
        result = json.loads(subprocess.check_output([str(args.executable.resolve()), str(path)]))
    assert result["models"] == len(bank) and result["sites"] == 2744
    assert len(result["first_missing"]) == min(500, result["missing_count"])
    for group in result["first_missing"]:
        assert group == sorted(set(group)) and len(group) == 5
        assert all(0 <= i < 2744 and not near[i].intersection(group) for i in group)
        for word in bank:
            assert any(len({word[a] for a in contacts[i]}) == 5 for i in group)
    result["geometry_sha256"] = base["geo"]["geometry_digest"](points, edges)
    result["instance_sha256"] = sha256(data).hexdigest()
    args.output.write_text(json.dumps(result, sort_keys=True) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "first_missing"}, sort_keys=True), flush=True)
    if args.expect_closed:
        assert not result["missing_count"]


if __name__ == "__main__":
    main()
