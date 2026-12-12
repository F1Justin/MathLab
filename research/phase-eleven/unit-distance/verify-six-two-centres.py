"""Export exact contact palettes and both cyclotomic residual coordinates."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
import subprocess
import sys
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("inputs", type=Path)
parser.add_argument("--source", type=Path, required=True)
parser.add_argument("--executable", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--expect-closed", action="store_true")
args = parser.parse_args()
assert not sys.flags.optimize
front = run_path(str(args.source/"new-terminal-frontier.py"))
base = run_path(str(args.source/"planar-exterior/verify-five-exterior-attachments.py"))
geo = front["Geometry"](args.source, args.inputs, [])
pool = base["Pool"](geo, args.source/"verification/k-double-contacts.json.gz")
arcs = base["arcs"]
prime = arcs["PRIME"]
old = len(geo.points)
assert old == 1693 and len(geo.bank) == 984 and len(pool.coordinates) == 38059
assert all(len(row) >= 2 for row in pool.contacts)
for word in geo.bank:
    assert len(word) == old and set(word) <= set("01234")

_, roots, first, second = arcs["modular_inputs"]([*geo.points, *pool.coordinates], set())
a = geo.seed.difference(geo.seed.power(14), geo.seed.power(-14))
pa, qa = (arcs["evaluate"](a, r) for r in roots)
assert (pa * pa + 3) % prime == 0 and qa == (-pa) % prime
digest = sha256()

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder)/"image.txt"
    with path.open("wb") as out:
        def emit(*items):
            raw = (" ".join(map(str, items))+"\n").encode()
            digest.update(raw)
            out.write(raw)

        emit(prime, pa, qa, pow(6, -1, prime), old, len(pool.coordinates), len(geo.bank))
        for i in range(old):
            emit(first[i], second[i], "".join(word[i] for word in geo.bank))
        for i, row in enumerate(pool.contacts):
            assert len(set(row)) == len(row) and all(0 <= x < old for x in row)
            emit(first[old+i], second[old+i], len(row), *row)
    report = json.loads(subprocess.check_output([str(args.executable.resolve()), str(path)]))
assert report["positions"] == 38059 and report["models"] == 984
inside_links = sum(p+d in pool.local_index for p in pool.local for d in geo.unit)
assert inside_links % 2 == 0
assert report["site_links"] == inside_links//2 + 6893 + 538
assert report["old_links"] == sum(map(len, pool.contacts))
report["instance_sha256"] = digest.hexdigest()
report["roots"] = roots
args.output.write_text(json.dumps(report, sort_keys=True)+"\n")
print(json.dumps({k:v for k,v in report.items() if k!="examples"}, sort_keys=True), flush=True)
if args.expect_closed:
    assert report["gaps"] == 0
