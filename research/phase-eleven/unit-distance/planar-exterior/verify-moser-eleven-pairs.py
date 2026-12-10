"""Export the old points and audit the prime-11 filter for Moser anchors."""

import argparse
from collections import Counter
import gzip
import json
from pathlib import Path
from runpy import run_path
import sys


HERE = Path(__file__).resolve().parent
SCALE = 343
P = 11


def valuation(row):
    assert any(row)
    exponent = 0
    while all(x%P==0 for x in row):
        row = tuple(x//P for x in row)
        exponent += 1
    return exponent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--export",type=Path)
    mode.add_argument("--pairs",type=Path)
    parser.add_argument("--output",type=Path)
    args = parser.parse_args()
    sys.path.insert(0,str(args.source.resolve()))
    helper = run_path(str(args.source/"verify-reduced-terminal-distances.py"))
    seed = helper["seed"]
    with gzip.open(args.source/"seed-amalgam-colourings.json.gz","rt") as file:
        placed = next(r["placements"] for r in json.load(file)["amalgams"] if r["points"]==1693)
    old = seed.point_set(seed.read_seeds(args.inputs),3,placed)
    assert len(old)==1693
    if args.export:
        with args.export.open("w") as stream:
            print(len(old),SCALE,file=stream)
            for row in old:
                print(*row,file=stream)
        return

    assert args.output
    trig = run_path(str(HERE/"export-unit-circles.py"))
    intervals = [row[0] for row in trig["trig_intervals"]()]
    opposite = (4*SCALE**2,)+seed.ZERO[1:]
    stats = Counter()
    potential = []
    with args.pairs.open() as stream:
        for row in stream:
            u,v,r = map(int,row.split())
            assert 0<=u<v<len(old) and r in (0,4)
            stats[f"residue_{r}"] += 1
            D = seed.squared_modulus(seed.difference(old[u],old[v]))
            residue = tuple(x%P for x in D)
            assert residue==((r*SCALE**2)%P,)+seed.ZERO[1:]
            if D==opposite:
                stats["tangent"] += 1
                continue
            upper = seed.difference(opposite,D)
            lower_bound = sum(a*(l if a>=0 else h) for a,(l,h) in zip(upper,intervals))
            upper_bound = sum(a*(h if a>=0 else l) for a,(l,h) in zip(upper,intervals))
            if upper_bound<0:
                stats["far"] += 1
            elif lower_bound<=0:
                raise AssertionError("tighten the signed chord enclosure")
            elif (valuation(upper)-valuation(D))%2==0:
                stats["even_valuation"] += 1
            else:
                potential.append({"old_pair":[u,v],"scaled_squared_distance":D,
                                  "scale":SCALE,"valuation":valuation(upper)-valuation(D)})
    result = {"counts":dict(stats),"old_pairs_not_ruled_out":potential}
    args.output.write_text(json.dumps(result)+"\n")
    print(json.dumps({**result,"old_pairs_not_ruled_out":len(potential)},sort_keys=True))


if __name__=="__main__":
    main()
