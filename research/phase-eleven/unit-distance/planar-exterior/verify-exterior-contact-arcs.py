"""Enumerate exterior three-contact centers through residue-forced chords."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import gzip
import json
from math import isqrt
from pathlib import Path
from runpy import run_path
import sys


HERE = Path(__file__).resolve().parent
exact = run_path(str(HERE / "finish-unit-circle-cover.py"))
PRIME = 2147483647
SCALE = 343


def scale(factor, row):
    return tuple(factor*x for x in row)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def reciprocal(row, seed):
    parts = exact["inverse"](row)
    result = tuple(parts+[0]*(12-len(parts)))
    assert seed.multiply(result,row) == seed.power(0)
    return result


def signatures(seed):
    one = seed.power(0)
    table = defaultdict(set)
    for exponent in (1,2):
        for j in range(42):
            turn = scale(Fraction(1,7**exponent),seed.multiply(
                seed.delta_power_numerator(exponent),seed.power(j)))
            chord = seed.difference(one,turn)
            squared = scale(SCALE**2,seed.squared_modulus(chord))
            table[squared].add(reciprocal(chord,seed))
    return table


def evaluate(row, root):
    value = 0
    for x in reversed(row):
        element = Fraction(x)
        value = (value*root+element.numerator*pow(element.denominator,-1,PRIME)) % PRIME
    return value


def modular_inputs(points, targets):
    assert PRIME%42==1 and all(PRIME%d for d in range(2,isqrt(PRIME)+1))
    for candidate in range(2,PRIME):
        root = pow(candidate,(PRIME-1)//42,PRIME)
        if all(pow(root,42//d,PRIME)!=1 for d in (2,3,7)):
            break
    assert pow(root,42,PRIME)==1 and evaluate(exact["PHI"],root)==0
    conjugate = pow(root,-1,PRIME)
    assert evaluate(exact["PHI"],conjugate)==0
    residues = {evaluate(row,root) for row in targets}
    first = [evaluate(p,root) for p in points]
    second = [evaluate(p,conjugate) for p in points]
    return residues, (root,conjugate), first, second


def locate(points, seed):
    chords = signatures(seed)
    opposite = scale(4*SCALE**2,seed.power(0))
    residues, roots, first, second = modular_inputs(points,{*chords,opposite})
    pi3 = seed.power_of_pi(3)
    inspected, exterior = set(), {}
    counts = Counter()

    def inspect(center):
        if center in inspected:
            return
        inspected.add(center)
        masked = seed.multiply(center,pi3)
        if all(Fraction(x,SCALE).denominator==1 for x in masked):
            return
        counts["outside_centers_probed"] += 1
        center = tuple(map(Fraction,center))
        if any(x.denominator%PRIME==0 for x in center):
            candidates = list(range(len(points)))
        else:
            a,b = (evaluate(center,root) for root in roots)
            candidates = [i for i,(x,y) in enumerate(zip(first,second))
                          if (a-x)*(b-y)%PRIME == SCALE**2]
            assert len(candidates)>=2
            if len(candidates)==2:
                return
        counts["outside_centers_exactly_checked"] += 1
        matching = exact["contacts"](center,[points[i] for i in candidates],seed.squared_modulus)
        neighbors = [candidates[i] for i in matching]
        assert 2 <= len(neighbors) <= 5
        if len(neighbors)>=3:
            exterior[center] = neighbors

    for u,p in enumerate(points):
        a,b = first[u],second[u]
        for v in range(u+1,len(points)):
            if (a-first[v])*(b-second[v])%PRIME not in residues:
                continue
            counts["residue_pairs"] += 1
            q = points[v]
            displacement = seed.difference(q,p)
            squared = seed.squared_modulus(displacement)
            if squared==opposite:
                counts["diameter_pairs"] += 1
                inspect(scale(Fraction(1,2),add(p,q)))
            if squared not in chords:
                continue
            counts["chord_length_pairs"] += 1
            # Either orientation gives both unit-circle intersections.
            inverse = min(chords[squared])
            direction = seed.multiply(displacement,inverse)
            assert seed.squared_modulus(direction) == scale(SCALE**2,seed.power(0))
            inspect(add(p,direction))
            inspect(seed.difference(q,direction))
    return exterior,counts,len(chords)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    sys.path.insert(0,str(args.source.resolve()))
    helper = run_path(str(args.source/"verify-reduced-terminal-distances.py"))
    seed = helper["seed"]
    with gzip.open(args.source/"seed-amalgam-colourings.json.gz","rt") as file:
        placed = next(r["placements"] for r in json.load(file)["amalgams"] if r["points"]==1693)
    old = seed.point_set(seed.read_seeds(args.inputs),3,placed)
    assert len(old)==1693
    exterior,counts,squared = locate(old,seed)
    out = [{"scaled_cyclotomic_coordinates":exact["q_out"](center),"scale":SCALE,
            "old_unit_neighbours":neighbors} for center,neighbors in sorted(exterior.items())]
    result = {"threshold":3,"chord_squared_lengths":squared,"counts":dict(counts),
              "counts_at_least":{str(m):sum(len(row)>=m for row in exterior.values()) for m in (3,4,5)},
              "outside_M3":out}
    args.output.write_text(json.dumps(result)+"\n")
    print(json.dumps({**result,"outside_M3":len(out)},sort_keys=True))


if __name__ == "__main__":
    main()
