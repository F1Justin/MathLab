"""Rebuild the 31,677 local sites in M3, their old palettes and all induced edges."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
import subprocess
import sys
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--executable", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--expect-closed", action="store_true")
    args = parser.parse_args()
    assert not sys.flags.optimize
    frontier = run_path(str(args.source / "new-terminal-frontier.py"))
    geo = frontier["Geometry"](args.source, args.inputs, [args.source / "triple-prefix-extra.json.gz"])
    assert len(geo.points) == 1693 and len(geo.bank) == 985
    assert all(len(row) == 1693 and set(row) <= set("01234") for row in geo.bank)
    sites = sorted((p for p, row in geo.contacts.items() if len(row) >= 2),
                   key=lambda p: (-len(geo.contacts[p]), p))
    index = {p: i for i, p in enumerate(sites)}
    assert len(sites) == len(index) == 31677
    pairs = sorted(tuple(sorted((index[a], index[b]))) for a, b in geo.edges(index))
    assert len(pairs) == len(set(pairs)) == 203460
    digest = sha256()
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / "instance.txt"
        with path.open("wb") as stream:
            def write(line):
                row = (line + "\n").encode()
                digest.update(row)
                stream.write(row)

            write(f"{len(sites)} {len(geo.bank)} {len(pairs)}")
            for row in geo.bank:
                write(row)
            for v in sites:
                row = geo.contacts[v]
                assert len(row) == len(set(row)) and all(0 <= x < 1693 for x in row)
                write(" ".join(map(str, (len(row), *row))))
            for a, b in pairs:
                write(f"{a} {b}")
        result = json.loads(subprocess.check_output([str(args.executable.resolve()), str(path)]))
    assert result["sites"] == len(sites) and result["models"] == len(geo.bank)
    edges = set(pairs)
    for group in result["first_missing"]:
        assert group == sorted(set(group)) and len(group) == 6 and all(0 <= x < len(sites) for x in group)
        links = [(i, j) for i in range(6) for j in range(i+1, 6) if (group[i], group[j]) in edges]
        assert all(len(geo.contacts[sites[x]]) + sum(i in e for e in links) >= 5
                   for i, x in enumerate(group))
    result["instance_sha256"] = digest.hexdigest()
    args.output.write_text(json.dumps(result, sort_keys=True)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k != "first_missing"}, sort_keys=True), flush=True)
    if args.expect_closed:
        assert not result["missing_count"]


if __name__ == "__main__":
    main()
