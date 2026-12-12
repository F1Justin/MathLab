"""Export exact old-colour lists and induced edges for nontrivial components."""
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
    assert [i for i, v in enumerate(contacts) if len(v) >= 5] == list(range(2744))
    assert all(len(v) >= 4 for v in contacts)
    pairs = [(a, b) for a, row in enumerate(near) for b in sorted(row) if a < b]
    assert len(pairs) == 18432
    yield f"{len(contacts)} {len(bank)} {len(pairs)}"
    for row in palettes:
        for value in row.allowed:
            yield format(value, f"0{len(bank)}b")[::-1]
    for i, j in pairs:
        yield f"{i} {j}"


def support(group, near, palettes, world):
    labels = {}

    def solve(todo, available):
        if not todo:
            return available
        v, *rest = todo
        forbidden = {labels[u] for u in labels if u in near[v]}
        found = 0
        for c in range(5):
            now = available & ~found & palettes[v].allowed[c]
            if c not in forbidden and now:
                labels[v] = c
                found |= solve(rest, now)
                del labels[v]
        return found

    return solve(group, world)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, default=HERE)
    parser.add_argument("--more", type=Path, action="append", default=[])
    parser.add_argument("--executable", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mode", choices=("split", "connected", "both"), required=True)
    parser.add_argument("--expect-closed", action="store_true")
    args = parser.parse_args()
    assert sys.flags.optimize == 0
    info = base["read_data"](args.source, args.inputs, args.more)
    points, edges, contacts, near, bank, rows, palettes, masks = info
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "instance.txt"
        digest = sha256()
        with path.open("wb") as file:
            for line in instance(info):
                data = (line + "\n").encode()
                digest.update(data)
                file.write(data)
        result = json.loads(subprocess.check_output([str(args.executable.resolve()), str(path), args.mode]))
    assert result["models"] == len(bank) and result["sites"] == 5426
    assert result["mode"] == args.mode
    assert len(result["first_missing"]) == min(500, result["missing_count"])
    for group in result["first_missing"]:
        assert group == sorted(set(group)) and len(group) == 5
        assert all(0 <= i < 5426 and len(contacts[i]) + len(near[i].intersection(group)) >= 5 for i in group)
        assert support(group, near, palettes, (1 << len(bank)) - 1) == 0
    result["geometry_sha256"] = base["geo"]["geometry_digest"](points, edges)
    result["instance_sha256"] = digest.hexdigest()
    args.output.write_text(json.dumps(result, sort_keys=True) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "first_missing"}, sort_keys=True), flush=True)
    if args.expect_closed:
        assert not result["missing_count"]


if __name__ == "__main__":
    main()
