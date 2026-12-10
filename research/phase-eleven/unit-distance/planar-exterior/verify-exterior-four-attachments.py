"""Check the four-point minimum-degree candidates with an exterior attachment."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from math import lcm
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
exact = run_path(str(HERE / "finish-unit-circle-cover.py"))
arcs = run_path(str(HERE / "verify-exterior-contact-arcs.py"))
SCALE = 343


def read_exterior(path):
    data = json.loads(path.read_text())
    result = {}
    for entry in data["outside_M3_in_K"]:
        assert entry["scale"]==SCALE
        center = tuple(Fraction(*p) for p in entry["scaled_cyclotomic_coordinates"])
        contacts = tuple(entry["old_unit_neighbours"])
        assert len(center)==12 and center not in result
        assert 2<=len(contacts)<=3 and contacts==tuple(sorted(set(contacts)))
        result[center]=contacts
    return sorted(result.items())


def mixed_edges(geo, exterior, local):
    seed = geo.seed
    turns = [(7**abs(k), seed.multiply(seed.delta_power_numerator(k),seed.power(j)))
             for k in range(-6,7) for j in range(42)]
    assert len(turns)==546
    to_inside = defaultdict(set)
    to_outside = defaultdict(set)
    for i,(center,contacts) in enumerate(exterior):
        den = lcm(*(x.denominator for x in center))
        num = tuple(int(x*den) for x in center)
        direction = tuple(x-den*y for x,y in zip(num,geo.points[contacts[0]]))
        for factor,turn in turns:
            rotated = seed.multiply(direction,turn)
            values = tuple(factor*x-y for x,y in zip(num,rotated))
            scale = factor*den
            if any(x%scale for x in values):
                continue
            row = tuple(x//scale for x in values)
            mate = local.get(row)
            if mate is not None:
                to_inside[i].add(mate)
                to_outside[mate].add(i)
        assert len(to_inside[i])<=7
    return to_inside,to_outside


def external_edges(exterior,seed):
    unit = (SCALE**2,)+seed.ZERO[1:]
    roots = [i for i,(x,_) in enumerate(exterior)
             if all(a.denominator%arcs["PRIME"] for a in x)]
    residues,_,img,bar = arcs["modular_inputs"]([exterior[i][0] for i in roots],{unit})
    unit_mod, = residues
    projections = {i:(a,b) for i,a,b in zip(roots,img,bar)}
    result = defaultdict(set)
    for (i,(x,_)),(j,(y,_)) in combinations(enumerate(exterior),2):
        if i in projections and j in projections:
            a,b = projections[i]
            c,d = projections[j]
            if (a-c)*(b-d)%arcs["PRIME"] != unit_mod:
                continue
        if seed.squared_modulus(seed.difference(x,y))==unit:
            result[i].add(j)
            result[j].add(i)
    return result


def support(palettes,links,total):
    size = len(palettes)
    masks = [[False]*size for _ in range(size)]
    for a,b in links:
        masks[a][b]=masks[b][a]=True
    order = sorted(range(size),key=lambda i:(-sum(masks[i]),palettes[i].nonempty.bit_count()))
    placed = [-1]*size

    def next_color(k,models):
        if k==size:
            return models
        i = order[k]
        for c,allowed in enumerate(palettes[i].allowed):
            shared = models & allowed
            if shared and not any(masks[i][j] and placed[j]==c for j in order[:k]):
                placed[i] = c
                found = next_color(k+1,shared)
                if found:
                    return found
        return 0

    return next_color(0,total)


def audit(geo, exterior):
    # A site (0,z) is a packed module point and (1,i) is an exterior row.
    local = {geo.unpack(x):x for x,contacts in geo.contacts.items() if len(contacts)>=2}
    inside = set(local.values())
    mixed,reversed_mixed = mixed_edges(geo,exterior,local)
    outer_edges = external_edges(exterior,geo.seed)
    triple = {i for i,(_,contacts) in enumerate(exterior) if len(contacts)==3}
    assert len(triple)==14
    assert all(x not in geo.third for i in triple for x in mixed[i])
    assert sum(len(outer_edges[i] & triple) for i in triple)==4
    palettes = [geo.helper["three_points"].list_masks(contacts,geo.rows,geo.full)
                for _,contacts in exterior]
    tested = Counter()
    seen = set()
    failures = []

    def contacts(site):
        flag,i = site
        return exterior[i][1] if flag else geo.contacts[i]

    def point(site):
        flag,i = site
        return exterior[i][0] if flag else geo.unpack(i)

    def palette(site):
        flag,i = site
        return palettes[i] if flag else geo.palette(i)

    def adjacent(a,b):
        u,x = a
        v,y = b
        if u==v==0:
            return x-y in geo.unit
        if u==v==1:
            return x in outer_edges[y]
        return (x in mixed[y]) if u==0 else (y in mixed[x])

    def candidates(center):
        flag,i = center
        if flag:
            neighbours = [(0,x) for x in mixed[i]]+[(1,j) for j in outer_edges[i]]
            yield from combinations(sorted(neighbours),3)
            return
        neighbours = sorted([(0,i+d) for d in geo.unit if i+d in inside]+
                            [(1,j) for j in reversed_mixed[i]])
        for first in neighbours:
            if not first[0]:
                continue
            for a,b in combinations((x for x in neighbours if not x[0] or first<x),2):
                yield first,a,b

    centers = [(0,x) for x in reversed_mixed if len(geo.contacts[x])==2]
    centers.extend((1,i) for i,(_,row) in enumerate(exterior) if len(row)==2)
    for center in sorted(centers):
        for leaves in candidates(center):
            tested["star_choices"]+=1
            sites = (center,*leaves)
            links = [(0,1),(0,2),(0,3)]
            degrees = [3,1,1,1]
            for a,b in combinations((1,2,3),2):
                if adjacent(sites[a],sites[b]):
                    links.append((a,b))
                    degrees[a]+=1
                    degrees[b]+=1
            if any(len(contacts(x))+d<5 for x,d in zip(sites,degrees)):
                continue
            key = tuple(sorted(sites))
            if key in seen:
                continue
            seen.add(key)
            tested[f"min_degree_four_sites_{sum(flag for flag,_ in sites)}_exterior"]+=1
            found = support([palette(x) for x in sites],links,geo.full)
            if not found:
                failures.append({"scale":SCALE,"points":[exact["q_out"](point(x)) for x in sites],
                                 "old_neighbors":[contacts(x) for x in sites],"new_edges":links})
    return {"exterior_sites":len(exterior),"external_edges":sum(map(len,outer_edges.values()))//2,
            "mixed_edges":sum(map(len,mixed.values())),"star_centres":len(centers),
            "counts":dict(tested),"failures":failures}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("centers",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--expect-closed",action="store_true")
    args = parser.parse_args()
    frontier = run_path(str(args.source / "new-terminal-frontier.py"))
    geo = frontier["Geometry"](args.source,args.inputs,[])
    result = audit(geo,read_exterior(args.centers))
    args.output.write_text(json.dumps(result,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))
    if args.expect_closed:
        assert not result["failures"]


if __name__ == "__main__":
    main()
