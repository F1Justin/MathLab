"""Verify every ordinary three-point extension that has an exterior center."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import reduce
from itertools import combinations
import json
from math import lcm
from operator import or_
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
exact = run_path(str(HERE / "finish-unit-circle-cover.py"))
SCALE = 343


def read_exterior(path):
    data = json.loads(path.read_text())
    assert data["threshold"]==3
    rows = {}
    for entry in data["outside_M3"]:
        assert entry["scale"]==SCALE
        center = tuple(Fraction(*pair) for pair in entry["scaled_cyclotomic_coordinates"])
        neighbours = tuple(entry["old_unit_neighbours"])
        assert len(center)==12 and len(neighbours)==3 and center not in rows
        assert neighbours==tuple(sorted(set(neighbours)))
        rows[center] = neighbours
    assert data["counts_at_least"]=={"3":len(rows),"4":0,"5":0}
    return rows


def mixed_edges(points, old, ext_rows, seed):
    directions = [(7**abs(k), seed.multiply(seed.delta_power_numerator(k), seed.power(j)))
                  for k in range(-5,6) for j in range(42)]
    assert len(directions)==462
    groups = []
    for center, contacts in ext_rows:
        divisor = lcm(*(x.denominator for x in center))
        num = tuple(int(x*divisor) for x in center)
        offset = tuple(x-divisor*y for x,y in zip(num,old[contacts[0]]))
        found = set()
        for factor, turn in directions:
            rotated = seed.multiply(offset,turn)
            values = tuple(factor*x-y for x,y in zip(num,rotated))
            base = factor*divisor
            if any(x%base for x in values):
                continue
            row = tuple(x//base for x in values)
            if row in points:
                found.add(points[row])
        groups.append(found)
    return groups


def exterior_geometry(geo, exterior):
    seed = geo.seed
    unit = (SCALE**2,)+seed.ZERO[1:]
    pi3 = seed.power_of_pi(3)
    for center, contacts in exterior:
        assert any(Fraction(x,SCALE).denominator!=1 for x in seed.multiply(center,pi3))
        assert tuple(exact["contacts"](center,geo.points,seed.squared_modulus)) == contacts
    local = {geo.unpack(point):point for point in geo.third}
    middle = mixed_edges(local,geo.points,exterior,seed)
    outside = [set() for _ in exterior]
    for (i,(a,_)),(j,(b,_)) in combinations(enumerate(exterior),2):
        if seed.squared_modulus(seed.difference(a,b))==unit:
            outside[i].add(j)
            outside[j].add(i)
    return middle,outside


def path_support(middle,left,right):
    available = (a & ~b & ~c for a,b,c in zip(middle.allowed,left.singleton,right.singleton))
    return left.nonempty & right.nonempty & reduce(or_,available,0)


def triangle_support(middle,left,right):
    pairs = ((a&b)|(a&c)|(b&c) for a,b,c in zip(middle.singleton,left.singleton,right.singleton))
    triples = (a&b&c for a,b,c in zip(middle.confined,left.confined,right.confined))
    fail = reduce(or_,pairs,0) | reduce(or_,triples,0)
    return middle.nonempty & left.nonempty & right.nonempty & ~fail


def check_shapes(geo, exterior, mixed, outside):
    # A local site is (0, packed coordinates); an exterior site is (1, row index).
    ext_palettes = [geo.helper["three_points"].list_masks(contacts,geo.rows,geo.full)
                    for _,contacts in exterior]

    def adjacent(left,right):
        a,x = left
        b,y = right
        if a==b==0:
            return x-y in geo.unit
        if a==b==1:
            return x in outside[y]
        return (x in mixed[y]) if a==0 else (y in mixed[x])

    def degree_four(site):
        flag,index = site
        return not flag and index in geo.fourth

    def palette(site):
        flag,index = site
        return ext_palettes[index] if flag else geo.palette(index)

    def point(site):
        flag,index = site
        return exterior[index][0] if flag else geo.unpack(index)

    tested = Counter()
    support_minimum = {}
    failures = []
    triangles = set()
    for i,centre in enumerate(ext_palettes):
        center = (1,i)
        neighbours = sorted([(0,j) for j in mixed[i]]+[(1,j) for j in outside[i]])
        for left,right in combinations(neighbours,2):
            if adjacent(left,right):
                key = tuple(sorted((left,center,right)))
                if key in triangles:
                    continue
                triangles.add(key)
                shape = "triangle"
                support = triangle_support(centre,palette(left),palette(right))
            elif degree_four(left) and degree_four(right):
                shape = "path"
                support = path_support(centre,palette(left),palette(right))
            else:
                continue
            tested[shape] += 1
            count = support.bit_count()
            support_minimum[shape] = min(count,support_minimum.get(shape,count))
            if not support:
                failures.append({"shape":shape,"scale":SCALE,"positions":[
                    exact["q_out"](point(site)) for site in (left,center,right)]})
    return {"tested":dict(tested),"min_five_support":support_minimum,"failures":failures}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("centers",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--cross-check",type=Path)
    parser.add_argument("--expect-closed",action="store_true")
    args = parser.parse_args()
    rows = read_exterior(args.centers)
    if args.cross_check:
        assert rows==read_exterior(args.cross_check)
    frontier = run_path(str(args.source / "new-terminal-frontier.py"))
    geo = frontier["Geometry"](args.source,args.inputs,[])
    exterior = sorted(rows.items())
    mixed, outside = exterior_geometry(geo,exterior)
    result = {"exterior_sites":len(rows),"five_colour_base_models":len(geo.bank),
              "mixed_edges":sum(map(len,mixed)),"exterior_edges":sum(map(len,outside))//2,
              **check_shapes(geo,exterior,mixed,outside)}
    args.output.write_text(json.dumps(result)+"\n")
    print(json.dumps(result,sort_keys=True))
    if args.expect_closed:
        assert not result["failures"]


if __name__ == "__main__":
    main()
