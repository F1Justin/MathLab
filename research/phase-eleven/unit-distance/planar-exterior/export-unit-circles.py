"""Export rigorous old coordinates and old pairs with a known lattice center."""

import argparse
from collections import defaultdict
from fractions import Fraction
import gzip
import json
from math import factorial
from pathlib import Path
from runpy import run_path
import sys


sys.dont_write_bytecode = True
S = 1 << 30
TRIG_SCALE = 1 << 80


def arctan_at_inverse(n, terms):
    partial = sum(Fraction((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(terms))
    error = Fraction(1,(2*terms+1)*n**(2*terms+1))
    return partial-error,partial+error


def trig_intervals():
    a,b = arctan_at_inverse(5,50),arctan_at_inverse(239,25)
    lo,hi = 16*a[0]-4*b[1],16*a[1]-4*b[0]
    # Machin's identity and the alternating-series bounds above certify this pi interval.
    table = []
    for k in range(12):
        center = (lo+hi)*k/42
        radius = (hi-lo)*k/42
        row = []
        for parity in (0,1):
            estimate = sum((-1)**j*center**(2*j+parity)/factorial(2*j+parity) for j in range(18))
            cost = radius+center**(36+parity)/factorial(36+parity)
            row.append((floor((estimate-cost)*TRIG_SCALE),ceiling((estimate+cost)*TRIG_SCALE)))
        table.append(row)
    return table


def ceiling(x):
    return -((-x.numerator)//x.denominator)


def floor(x):
    return x.numerator//x.denominator


def enclosing(row, table):
    bounds = []
    denominator = 343*TRIG_SCALE
    for axis in (0,1):
        lo = hi = 0
        for a,values in zip(row,table):
            left,right = values[axis]
            lo += a*(left if a >= 0 else right)
            hi += a*(right if a >= 0 else left)
        assert lo <= hi
        bounds.extend((lo*S//denominator,-(-hi*S//denominator)))
    return bounds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    sys.path.insert(0,str(args.source.resolve()))
    helper = run_path(str(args.source/"verify-reduced-terminal-distances.py"))
    seed,ext = helper["seed"],helper["extension"]
    with gzip.open(args.source/"seed-amalgam-colourings.json.gz","rt") as source:
        placed = next(row["placements"] for row in json.load(source)["amalgams"] if row["points"]==1693)
    points = seed.point_set(seed.read_seeds(args.inputs),3,placed)
    old = {ext.packed(x):i for i,x in enumerate(points)}
    graph = seed.edge_set(points,3,2)
    assert (len(points),len(graph)) == (1693,10182)
    known = defaultdict(list)
    for u,v in graph:
        known[ext.packed(points[u])].append(v)
        known[ext.packed(points[v])].append(u)
    directions = tuple(ext.all_steps())
    assert len(set(directions)) == 294
    for x,i in old.items():
        for d in directions:
            y = x+d
            if y not in old:
                known[y].append(i)
    existing = [tuple(sorted(neighbours)) for _,neighbours in sorted(known.items())
                if len(neighbours) >= 2]
    table = trig_intervals()
    with args.output.open("w") as out:
        print(len(points),len(existing),file=out)
        for point in points:
            print(*enclosing(point,table),file=out)
        for neighbours in existing:
            assert len(neighbours)==len(set(neighbours))
            print(len(neighbours),*neighbours,file=out)
    print(f"Prepared {len(points)} fixed-field old points and {len(existing)} known contact centers.")


if __name__ == "__main__":
    main()
