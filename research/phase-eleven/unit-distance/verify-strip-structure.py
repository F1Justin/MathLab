"""Verify the three-slab core, fibre projections, and fixed-witness compatibility."""

import argparse
from collections import Counter
import importlib.util
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("line_strip", HERE / "verify-line-strip.py")
strip = importlib.util.module_from_spec(spec)
spec.loader.exec_module(strip)


def check_core(order, edges):
    neighbours = [set() for _ in range(order)]
    for i, j in edges:
        neighbours[i].add(j)
        neighbours[j].add(i)
    kept = set(range(order))
    removed = []
    while True:
        leaving = {i for i in kept if len(neighbours[i] & kept) < 5}
        if not leaving:
            break
        kept.difference_update(leaving)
        removed.append(len(leaving))
    assert removed == [14, 6, 3]
    assert (len(kept), sum(len(neighbours[i]&kept) for i in kept)//2) == (3439, 22223)
    degree_five = {i for i in kept if len(neighbours[i] & kept) == 5}
    census = Counter(len(neighbours[i] & degree_five) for i in degree_five)
    assert census == {0: 28, 1: 8}
    print("5-core: 3439/22223; the degree-five vertices induce 28 singletons and 4 edges.")


def fibre_coordinates(points, z, r):
    i,j = next((i,j) for i,j in combinations(range(12),2) if z[i]*r[j] != z[j]*r[i])
    determinant = z[i]*r[j]-z[j]*r[i]
    ids = {}
    answer = []
    for x in points:
        a = (x[i]*r[j]-x[j]*r[i])//determinant
        b = (z[i]*x[j]-z[j]*x[i])//determinant
        base = tuple(v-a*g-b*h for v,g,h in zip(x,z,r))
        answer.append((ids.setdefault(base, len(ids)), a-b))
    return answer


def check_fibres(reps, edges):
    points = [x[:5]+(x[5]+343*j,)+x[6:] for x in reps for j in range(3)]
    z = tuple(343*a for a in strip.seed.power(19))
    r = strip.seed.multiply(z, strip.seed.power(7))
    fibres = fibre_coordinates(points, z, r)
    assert len({i for i,_ in fibres}) == 688
    gains = {}
    reduced = set()
    for u,v in edges:
        i,a = fibres[u]
        j,b = fibres[v]
        if i != j:
            if i > j:
                i,j,a,b = j,i,b,a
            assert gains.setdefault((i,j),(a-b)%5) == (a-b)%5
        left,right = (i,a%3),(j,b%3)
        assert left != right
        reduced.add(tuple(sorted((left,right))))
    assert len(gains) == 4228
    assert (len({(i,a%3) for i,a in fibres}),len(reduced)) == (2064,13855)
    print("Parallel-fibre projections: 688 phases / 4228 gains, 2064 mod-three classes / 13855 edges.")


def check_compatibility(reps, voltages):
    base = json.loads((HERE/"strip-colourings.json").read_text())["2"]["model"]
    extra = json.loads((HERE/"strip-second-pair-colours.json").read_text())
    size = len(reps)
    assert all(len(r) == size for r in extra)
    states = [[list(map(int,base[t::2])) for t in range(2)],extra]
    for left,right in states:
        witness = "".join(str(c) for row in zip(left,right) for c in row)
        strip.seed.check_colours(witness,size*2,strip.slab_edges(voltages,2))
    cross = [(i,j) if k == 1 else (j,i) for i,j,k in voltages if k]
    results = []
    for left,a in states:
        low = [0]*size
        for i,j in cross:low[j] |= 1<<left[i]
        for b,right in states:
            for change in permutations(range(5)):
                high = [0]*size
                for i,j in cross:high[i] |= 1<<change[right[j]]
                results.append(sum(bool(((low[i]|high[i]) >> a[i]) & 1)
                                   and bool(((low[i]|high[i]) >> change[b[i]]) & 1)
                                   for i in range(size)))
    assert len(results) == 480 and min(results) == 74
    print("The 480 fixed-witness middles each have at least 74 points with both choices forbidden.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    representatives, voltages = strip.voltage_graph(strip.seed.read_seeds(args.inputs))
    edges = strip.slab_edges(voltages,3)
    check_core(len(representatives)*3,edges)
    check_fibres(representatives,edges)
    check_compatibility(representatives,voltages)


if __name__ == "__main__":
    main()
