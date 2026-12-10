"""Resolve the remaining circle-intersection cells in Q[zeta_42]."""

import argparse
from collections import defaultdict
from fractions import Fraction
import gzip
import json
from math import lcm
from pathlib import Path
from runpy import run_path
import sys


sys.dont_write_bytecode = True
PHI = (1,1,0,-1,-1,0,1,0,-1,-1,0,1,1)


def trim(poly):
    poly = list(poly)
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def subtract(a,b):
    result = list(a)+[0]*max(0,len(b)-len(a))
    for i,v in enumerate(b):
        result[i] -= v
    return trim(result)


def multiply(a,b):
    result = [0]*max(0,len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[i+j] += x*y
    return trim(result)


def divmod_poly(a,b):
    a = trim(a)
    b = trim(b)
    assert b
    result = [Fraction(0)]*max(0,len(a)-len(b)+1)
    while len(a) >= len(b):
        index = len(a)-len(b)
        scale = Fraction(a[-1],b[-1])
        result[index] = scale
        for i,x in enumerate(b):
            a[i+index] -= scale*x
        a = trim(a)
    return trim(result),a


def inverse(a):
    x,y = trim(PHI),trim(a)
    u,v = [],[1]
    while y:
        q,r = divmod_poly(x,y)
        x,y = y,r
        u,v = v,subtract(u,multiply(q,v))
    assert len(x)==1 and x[0]
    return [Fraction(t,x[0]) for t in u]


def possible_centers(*, old, helper, u,v, common):
    seed = helper["seed"]
    conj = lambda row: helper["galois"](row,-1)
    add = lambda a,b: tuple(x+y for x,y in zip(a,b))
    sub = seed.difference
    p,q = old[u],old[v]
    g = sub(q,p)
    ng = seed.squared_modulus(g)
    for j in common:
        h = sub(old[j],p)
        den = sub(seed.multiply(conj(g),h),seed.multiply(conj(h),g))
        if den == seed.ZERO:
            continue
        num = sub(seed.multiply(ng,h),seed.multiply(seed.squared_modulus(h),g))
        norm_d = seed.squared_modulus(den)
        if seed.squared_modulus(num) != tuple(343**2*x for x in norm_d):
            continue
        small = inverse(den)
        inv = tuple(small+[0]*(12-len(small)))
        assert seed.multiply(den,inv) == seed.power(0)
        x = add(p,seed.multiply(num,inv))
        y = sub(add(p,q),x)
        assert all(seed.squared_modulus(sub(z,t)) == (343**2,)+seed.ZERO[1:]
                   for z in (x,y) for t in (p,q))
        return {tuple(map(Fraction,z)) for z in (x,y)}
    return set()


def q_out(row):
    return [[x.numerator,x.denominator] for x in map(Fraction,row)]


def contacts(center, old, squared_modulus):
    denominator = lcm(*(x.denominator for x in center))
    numerator = tuple(int(x*denominator) for x in center)
    target = ((343*denominator)**2,)+(0,)*11
    return [i for i, point in enumerate(old)
            if squared_modulus(tuple(x-denominator*y for x,y in zip(numerator,point))) == target]


def check_cells(rows, old, minimum, helper):
    seed = helper["seed"]
    count = len(old)
    pi3 = seed.power_of_pi(3)
    required_pairs = minimum*(minimum-1)//2
    searched_pairs = set()
    inspected_centers = set()
    discovered = []
    cells = attempts = 0

    for row in rows:
        _,_,*codes = map(int,row.split())
        cells += 1
        assert len(codes) >= required_pairs and codes == sorted(set(codes))
        neighbors = defaultdict(set)
        for code in codes:
            u,v = divmod(code,count)
            assert 0 <= u < v < count
            neighbors[u].add(v)
            neighbors[v].add(u)
        for edge in codes:
            if edge in searched_pairs:
                continue
            u,v = divmod(edge,count)
            shared = neighbors[u] & neighbors[v]
            if len(shared) < minimum-2:
                continue
            attempts += 1
            centers = possible_centers(old=old,helper=helper,u=u,v=v,common=sorted(shared))
            if not centers:
                continue
            searched_pairs.add(edge)
            for center in centers:
                if center in inspected_centers:
                    continue
                inspected_centers.add(center)
                test = seed.multiply(center,pi3)
                assert any(Fraction(x,343).denominator!=1 for x in test)
                full = contacts(center,old,seed.squared_modulus)
                if len(full)>=minimum:
                    discovered.append({"scaled_cyclotomic_coordinates":q_out(center),"scale":343,
                                       "old_unit_neighbours":full})
    return discovered,cells,attempts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("cells",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    sys.path.insert(0,str(args.source.resolve()))
    helper = run_path(str(args.source/"verify-reduced-terminal-distances.py"))
    seed = helper["seed"]
    with gzip.open(args.source/"seed-amalgam-colourings.json.gz","rt") as file:
        placed = next(r["placements"] for r in json.load(file)["amalgams"] if r["points"]==1693)
    old = seed.point_set(seed.read_seeds(args.inputs),3,placed)
    with args.cells.open() as file:
        n,minimum = map(int,next(file).split())
        assert n==len(old)==1693 and minimum>=3
        discovered,cells,tried = check_cells(file,old,minimum,helper)
    discovered.sort(key=lambda entry: entry["scaled_cyclotomic_coordinates"])
    result = {"threshold": minimum,"unresolved_cells_checked": cells,
              "exact_pair_attempts": tried,"outside_M3": discovered,
              "counts_at_least":{"%i" % m:sum(len(entry["old_unit_neighbours"])>=m
                                             for entry in discovered)
                                 for m in range(minimum,6)}}
    args.output.write_text(json.dumps(result)+"\n")
    print(json.dumps({**result,"outside_M3": len(discovered)},sort_keys=True))


if __name__ == "__main__":
    main()
