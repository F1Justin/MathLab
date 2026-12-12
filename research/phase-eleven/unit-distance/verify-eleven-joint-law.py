"""Check three residue colourings and export exact geometry for the integer replay."""

from collections import defaultdict
from itertools import combinations, product
import argparse
import gzip
import json
from pathlib import Path
from runpy import run_path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
WORDS = (
    (217, 169, "0121020424224021430134134032434032012402124014303143013214243213400201240212431340310401421324321403424124031213034131030"),
    (214, 175, "0121020424224021430134134032434032012402024014303143013214243213400201240412431341310301421324321203424124034213034131030"),
    (210, 171, "0121020424224021430131134032434032012402124014313143013214203213400201240412431340310301421324321203424124034213034131030"),
)


def residue_profiles():
    points = list(product(range(11), repeat=2))
    counts = [0]*11
    for a, b, word in WORDS:
        assert len(word) == 121 and set(word) <= set("01234")
        counts = [0]*11
        same = [0]*11
        for i, j in combinations(range(121), 2):
            x, y = (s-t for s, t in zip(points[i], points[j]))
            k = (x*x+x*y+y*y) % 11
            counts[k] += 1
            same[k] += word[i] == word[j]
        assert counts == [0]+[726]*10
        assert same[1] == 0 and same[3] == a and same[4] == b
        assert 10*a < 3*726 and 100*b > 23*726
        print("residue profile for squared distances 1 through 10", *same[1:])
    (x, y, _), (u, v, _), (a, b, _) = WORDS
    det = (x-a)*(v-b)-(y-b)*(u-a)
    assert abs(det) == 36
    print("twice the unscaled triangle area", abs(det))


def export_seed(source, inputs):
    sys.path.insert(0, str(source.resolve()))
    verifier = run_path(str(source / "verify-disconnected-triple-terminals.py"))
    helper = run_path(str(source / "verify-reduced-terminal-distances.py"))
    seed, extension, old = helper["seed"], helper["extension"], helper["old"]
    unpack, pack = helper["unpack"], extension.packed
    with gzip.open(source / "seed-amalgam-colourings.json.gz", "rt") as f:
        placement = next(row["placements"] for row in json.load(f)["amalgams"]
                         if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(inputs), 3, placement)
    sites = {pack(p): i for i, p in enumerate(points)}
    unit = set(extension.all_steps())
    a = seed.difference(seed.power(14), seed.power(28))
    sqrt3 = {pack(seed.multiply(a, unpack(s))) for s in unit}
    diameter = set(old["double_new"].added.length_two_directions())
    assert (len(sites), len(unit), len(sqrt3), len(diameter)) == (1693, 294, 294, 882)
    for k, directions in ((1, unit), (3, sqrt3), (4, diameter)):
        assert all(seed.squared_modulus(unpack(s)) == (k*343**2,)+seed.ZERO[1:]
                   for s in directions)

    def pairs(directions):
        return sorted((i, sites[x+s]) for x, i in sites.items() for s in directions
                      if x+s in sites and i < sites[x+s])

    edges = pairs(unit)
    assert edges == sorted(tuple(sorted(e)) for e in seed.edge_set(points, 3, 2))
    short, long = pairs(sqrt3), pairs(diameter)
    assert (len(edges), len(short), len(long)) == (10182, 454, 237)
    files = [source / f"disconnected-{name}-colourings.json.gz"
             for name in ("extra", "one-edge", "third", "fourth")]
    bank = verifier["read_bank"](source, old, files)
    assert len(bank) == 984
    assert all(len(c) == 1693 and set(c) <= set("01234") for c in bank)
    assert all(c[u] != c[v] for c in bank for u, v in edges)
    contacts = defaultdict(list)
    for y, i in sites.items():
        for s in unit:
            if y+s not in sites:
                contacts[y+s].append(i)
    heavy = [contacts[x] for x in sorted(contacts) if len(contacts[x]) >= 5]
    assert len(heavy) == 2744
    print("edges and observed pairs", len(edges), len(short), len(long),
          "seed colourings", len(bank), "high-contact sites", len(heavy))
    entries = [f"{u} {v}" for u, v in edges+short+long] + bank
    entries.extend(" ".join(map(str, (len(row), *row))) for row in heavy)
    return "\n".join(entries)+"\n"


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("worker", type=Path)
    parser.add_argument("--source", type=Path, default=HERE)
    args = parser.parse_args()
    residue_profiles()
    data = export_seed(args.source, args.inputs)
    sys.stdout.flush()
    subprocess.run([str(args.worker.resolve())], input=data, text=True, check=True)


if __name__ == "__main__":
    main()
