"""Check a single-old-contact hub whose four leaves have a unit edge."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
import gzip
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
arcs = run_path(str(HERE / "verify-exterior-contact-arcs.py"))
exact = run_path(str(HERE / "finish-unit-circle-cover.py"))
SCALE = 343
PRIME = arcs["PRIME"]
MODES = ("leaf_path","path_and_isolate","two_leaf_edges","edge_and_two_isolates")
EXTERIOR_SHA = "052a5648b7633291ccb7b4ffcab6b5c9c18d5a1e98a559d0d034a0e4789a2c99"


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(factor,row):
    return tuple(factor*x for x in row)


def union(rows):
    result = 0
    for row in rows:
        result |= row
    return result


class Positions:
    def __init__(self,geo,archive):
        self.geo = geo
        self.seed = geo.seed
        self.pi3 = geo.seed.power_of_pi(3)
        self.norms = {(r*SCALE**2,)+geo.seed.ZERO[1:]:r for r in (1,3,4)}
        raw = archive.read_bytes()
        assert sha256(raw).hexdigest()==EXTERIOR_SHA
        data = json.loads(gzip.decompress(raw))
        assert data["degree_distribution"] == {"2":6368,"3":14}
        self.exterior = {}
        for item in data["outside_M3_in_K"]:
            point = tuple(Fraction(*x) for x in item["scaled_cyclotomic_coordinates"])
            assert item["scale"] == SCALE and point not in self.exterior
            assert isinstance(self.key(point),tuple)
            self.exterior[point] = tuple(item["old_unit_neighbours"])
        assert len(self.exterior) == 6382
        self.third_out = tuple(sorted(x for x,row in self.exterior.items() if len(row)==3))
        assert len(self.third_out) == 14

        leaves = sorted(geo.third)
        points = [*geo.points,*(geo.unpack(p) for p in leaves)]
        mod_targets, self.roots, first,second = arcs["modular_inputs"](points,set(self.norms))
        assert mod_targets == {r*SCALE**2 for r in (1,3,4)}
        ids = [geo.ext.packed(p) for p in geo.points]+leaves
        self.projections = dict(zip(ids,zip(first,second)))
        self.projected_third = [(p,*self.projections[p]) for p in leaves]
        self.projected_fourth = [(p,*self.projections[p]) for p in sorted(geo.fourth)]
        self.projected_old = [(p,*self.projections[p]) for p in ids[:len(geo.points)]]
        self.rotations = {k:self.seed.power(k) for k in (7,-7,14,-14,28)}
        self.a = self.seed.difference(self.rotations[14],self.rotations[28])

    def key(self,row):
        if all(Fraction(a).denominator==1 for a in row):
            r = tuple(map(int,row))
            if all(v%SCALE==0 for v in self.seed.multiply(r,self.pi3)):
                return self.geo.ext.packed(r)
        return row

    def coordinates(self,point):
        return point if isinstance(point,tuple) else self.geo.unpack(point)

    def shift(self,point,move):
        if isinstance(point,int) and isinstance(move,int):
            return point+move
        return self.key(add(self.coordinates(point),self.coordinates(move)))

    def projection(self,point):
        if isinstance(point,int):
            return self.projections[point]
        if any(Fraction(x).denominator%PRIME==0 for x in point):
            return None
        return tuple(arcs["evaluate"](point,r) for r in self.roots)

    def squared_kind(self,a,b):
        d = self.seed.difference(self.coordinates(a),self.coordinates(b))
        return self.norms.get(self.seed.squared_modulus(d),0)

    def near(self,a,b):
        if isinstance(a,int) and isinstance(b,int):
            return a-b in self.geo.unit
        return self.squared_kind(a,b)==1

    def matching(self,point,table,target):
        projected = self.projection(point)
        if projected is None:
            candidates = (x for x,_,_ in table)
        else:
            a,b = projected
            candidates = (x for x,c,d in table if (a-c)*(b-d)%PRIME == target*SCALE**2)
        return [x for x in candidates if self.squared_kind(point,x)==target]

    @cache
    def sole_old(self,point):
        if isinstance(point,int):
            row = self.geo.contacts.get(point,())
        elif point in self.exterior:
            return None
        else:
            row = [self.geo.old[p] for p in self.matching(point,self.projected_old,1)]
        return row[0] if len(row)==1 else None

    @cache
    def isolates(self,point):
        if isinstance(point,int):
            return tuple(sorted(point+d for d in self.geo.unit if point+d in self.geo.fourth))
        return tuple(self.matching(point,self.projected_fourth,1))

    def old_contacts(self,point):
        return self.exterior.get(point,()) if isinstance(point,tuple) else self.geo.contacts.get(point,())

    @cache
    def palette(self,point):
        if isinstance(point,int):
            return self.geo.palette(point)
        return self.geo.helper["three_points"].list_masks(self.exterior[point],self.geo.rows,self.geo.full)

    def offsets(self,d,kind):
        mult = self.seed.multiply
        if kind==1:
            return tuple(self.key(mult(d,self.rotations[k])) for k in (7,-7))
        if kind==3:
            direction = scale(Fraction(-1,3),mult(d,self.a))
            return self.key(mult(direction,self.rotations[14])),self.key(scale(-1,mult(direction,self.rotations[28])))
        half = scale(Fraction(1,2),d)
        return (self.key(half),*(self.key(self.seed.difference(half,mult(half,self.rotations[k])))
                                 for k in (7,14,-7,-14)))

    def local_directions(self,kind):
        if kind==4:
            return self.geo.two
        if kind==1:
            return self.geo.unit
        values = {self.geo.ext.packed(self.seed.multiply(self.a,self.geo.unpack(d))) for d in self.geo.unit}
        assert len(values)==294
        return values

    def pairs(self,kind):
        for step in sorted(d for d in self.local_directions(kind) if d>0):
            shifts = self.offsets(self.geo.unpack(step),kind)
            for p in self.geo.third:
                q = p+step
                if q in self.geo.third:
                    yield p,q,shifts
        for i,p in enumerate(self.third_out):
            others = self.matching(p,self.projected_third,kind)
            others.extend(q for q in self.third_out[i+1:] if self.squared_kind(p,q)==kind)
            for q in others:
                d = self.seed.difference(self.coordinates(q),p)
                yield p,q,self.offsets(d,kind)


def star_paths_support(components,old,full):
    for c in range(5):
        active = full & ~old[c]
        if not active:
            continue
        for path in components:
            if len(path)==1:
                active &= path[0].nonempty & ~path[0].singleton[c]
            else:
                colourable = [active & a if i!=c else 0 for i,a in enumerate(path[0].allowed)]
                for point in path[1:]:
                    colourable = [a & union(x for j,x in enumerate(colourable) if i!=j)
                                  if i!=c else 0 for i,a in enumerate(point.allowed)]
                active = union(colourable)
            if not active:
                break
        if active:
            return active
    return 0


class Audit:
    def __init__(self,positions,gap_limit):
        self.pos = positions
        self.gap_limit = gap_limit
        self.gaps = []
        self.count = Counter()
        self.complete = []

    def stop(self):
        return self.gap_limit and len(self.gaps)>=self.gap_limit

    def check(self,mode,center,components):
        p = self.pos
        old = p.sole_old(center)
        assert old is not None
        leaves = [x for part in components for x in part]
        assert len(leaves)==len(set(leaves))==4 and center not in leaves
        self.count[mode]+=1
        palettes = [[p.palette(x) for x in part] for part in components]
        if not star_paths_support(palettes,p.geo.rows[old],p.geo.full):
            assert all(p.near(center,x) for x in leaves)
            realized = {frozenset((a,b)) for a,b in combinations(leaves,2) if p.near(a,b)}
            assert realized == {frozenset((a,b)) for part in components for a,b in zip(part,part[1:])}
            self.gaps.append({"mode":mode,"scale":SCALE,"center":exact["q_out"](p.coordinates(center)),
                              "only_old_neighbor":old,"components":[[exact["q_out"](p.coordinates(x))
                                            for x in part] for part in components]})

    def paths(self):
        p = self.pos
        for a,b,offsets in p.pairs(4):
            center = p.shift(a,offsets[0])
            if p.sole_old(center) is None:
                continue
            for first,second in (offsets[1:3],offsets[3:]):
                x,y = p.shift(a,first),p.shift(a,second)
                if len(p.old_contacts(x))>=2 and len(p.old_contacts(y))>=2:
                    self.check("leaf_path",center,((a,x,y,b),))
                    if self.stop():
                        return

    def path_and_isolate(self):
        p = self.pos
        for a,b,offsets in p.pairs(3):
            r,s = (p.shift(a,t) for t in offsets)
            for center,middle in ((r,s),(s,r)):
                if p.sole_old(center) is None or len(p.old_contacts(middle))<2:
                    continue
                for x in p.isolates(center):
                    if x not in (a,b,middle) and not any(p.near(x,q) for q in (a,b,middle)):
                        self.check("path_and_isolate",center,((a,middle,b),(x,)))
                        if self.stop():
                            return

    def edge_groups(self):
        p = self.pos
        groups = defaultdict(list)
        for a,b,offsets in p.pairs(1):
            for move in offsets:
                center = p.shift(a,move)
                if p.sole_old(center) is not None:
                    groups[center].append((a,b))
        return groups

    def two_edges(self,groups):
        p = self.pos
        for center,edges in groups.items():
            for (a,b),(c,d) in combinations(edges,2):
                if len({a,b,c,d})==4 and not any(p.near(u,v) for u in (a,b) for v in (c,d)):
                    self.check("two_leaf_edges",center,((a,b),(c,d)))
                    if self.stop():
                        return

    def edge_and_isolates(self,groups):
        p = self.pos
        for center,edges in groups.items():
            isolates = p.isolates(center)
            for a,b in edges:
                possible = [x for x in isolates if x not in (a,b) and not p.near(x,a) and not p.near(x,b)]
                for x,y in combinations(possible,2):
                    if not p.near(x,y):
                        self.check("edge_and_two_isolates",center,((a,b),(x,),(y,)))
                        if self.stop():
                            return

    def run(self,modes):
        groups = None
        for mode in modes:
            print(f"Starting {mode}",flush=True)
            if mode=="leaf_path":
                self.paths()
            elif mode=="path_and_isolate":
                self.path_and_isolate()
            else:
                if groups is None:
                    groups = self.edge_groups()
                    print(f"{len(groups)} hubs admit a leaf edge.",flush=True)
                if mode=="two_leaf_edges":
                    self.two_edges(groups)
                else:
                    self.edge_and_isolates(groups)
            print(json.dumps({"mode":mode,"configurations":self.count[mode],"gaps":len(self.gaps)}),
                  flush=True)
            if self.stop():
                break
            self.complete.append(mode)
        return {"mode_counts":{m:self.count[m] for m in self.complete},"complete":self.complete,"gaps":self.gaps,
                "bank":len(self.pos.geo.bank)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("exterior",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--only",choices=MODES,action="append")
    parser.add_argument("--gap-limit",type=int,default=32)
    parser.add_argument("--expect-closed",action="store_true")
    args=parser.parse_args()
    assert args.gap_limit>=0
    frontier = run_path(str(args.source/"new-terminal-frontier.py"))
    geo = frontier["Geometry"](args.source,args.inputs,[])
    modes = list(dict.fromkeys(args.only)) if args.only else list(MODES)
    result = Audit(Positions(geo,args.exterior),args.gap_limit).run(modes)
    args.output.write_text(json.dumps(result,sort_keys=True)+"\n")
    if args.expect_closed:
        assert result["complete"]==modes and not result["gaps"]


if __name__=="__main__":
    main()
