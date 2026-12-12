"""Construct and verify base colourings with limited singleton obstructions."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
import subprocess
import sys
import tarfile
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("inputs", type=Path)
parser.add_argument("--source", type=Path, required=True)
parser.add_argument("--executable", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--bank", type=Path, required=True)
args = parser.parse_args()
assert not sys.flags.optimize
frontier = run_path(str(args.source / "new-terminal-frontier.py"))
geo = frontier["Geometry"](args.source, args.inputs, [args.source / "triple-prefix-extra.json.gz"])
sites = sorted(geo.fifth,key=lambda p: (-len(geo.contacts[p]), p))
assert len(sites)==2744
edges = sorted(geo.seed.edge_set(geo.points,3,2))
assert len(edges)==10182
base=list(geo.bank)
archive=args.source/"verification"
for dataset in ("dense-induced-1943","dense-active-1747"):
    base.append((archive/dataset/"witness-5.txt").read_text().strip()[:1693])
base.extend(json.loads(gzip.decompress((archive/"dense-seed-incremental-4437/new-bottom-five.json.gz").read_bytes())))
with tarfile.open(archive/"five-fixed-prefix/artifacts.tar.xz") as tf:
    contents=tf.extractfile("result/true-coloured-coverings.json.gz")
    base.extend(item["colours"][:1693] for item in json.loads(gzip.decompress(contents.read())))
base=list(dict.fromkeys(base))
for row in base: geo.seed.check_colours(row,1693,edges)
with tempfile.TemporaryDirectory() as temp:
    path = Path(temp)/"input"
    with path.open("w") as out:
        print(len(base),file=out)
        for row in base:
            print(row,file=out)
        for a,b in edges:
            print(a,b,file=out)
        for p in sites:
            print(len(geo.contacts[p]),*geo.contacts[p],file=out)
    lines = subprocess.check_output([str(args.executable.resolve()), str(path)]).decode().splitlines()
bank = []
counts = []
for line in lines:
    count,row = line.split()
    geo.seed.check_colours(row,1693,edges)
    assert int(count)==sum(len({row[i] for i in geo.contacts[p]})==5 for p in sites)
    bank.append(row)
    counts.append(int(count))
args.bank.write_bytes(gzip.compress(json.dumps(bank).encode(), mtime=0))
report = {"bank":len(bank),"distinct":len(set(bank)), "minimum":min(counts),"maximum":max(counts),
          "mean":sum(counts)/len(counts),"histogram":dict(Counter(counts)),
          "sha256":sha256(args.bank.read_bytes()).hexdigest()}
args.output.write_text(json.dumps(report,sort_keys=True)+"\n")
print(json.dumps(report,sort_keys=True))
