"""Check five-point extensions with an exterior point and two old contacts everywhere."""

import argparse
from collections import Counter, deque
from fractions import Fraction
from functools import cache
import gzip
from hashlib import sha256
from itertools import combinations
import json
from math import comb, lcm
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
arcs = run_path(str(HERE / "verify-exterior-contact-arcs.py"))
exact = run_path(str(HERE / "finish-unit-circle-cover.py"))
four = run_path(str(HERE / "verify-exterior-four-attachments.py"))
SCALE = 343
PRIME = arcs["PRIME"]
EXTERIOR_SHA = "052a5648b7633291ccb7b4ffcab6b5c9c18d5a1e98a559d0d034a0e4789a2c99"


class Pool:
    def __init__(self,geo,archive):
        self.geo = geo
        self.local = sorted(p for p,y in geo.contacts.items() if len(y)>=2)
        self.local_index = {p:i for i,p in enumerate(self.local)}
        self.inside = len(self.local)
        assert self.inside==31677
        raw = archive.read_bytes()
        assert sha256(raw).hexdigest()==EXTERIOR_SHA
        data = json.loads(gzip.decompress(raw))
        outer = []
        for row in data["outside_M3_in_K"]:
            assert row["scale"]==SCALE
            x = tuple(Fraction(*v) for v in row["scaled_cyclotomic_coordinates"])
            contacts = tuple(row["old_unit_neighbours"])
            outer.append((x,contacts))
        assert Counter(len(row) for _,row in outer)=={2:6368,3:14}
        assert len({x for x,_ in outer})==6382
        self.coordinates = [geo.unpack(p) for p in self.local]+[x for x,_ in outer]
        self.contacts = [geo.contacts[p] for p in self.local]+[row for _,row in outer]
        self.require = [max(0,5-len(row)) for row in self.contacts]
        self.adjacent = [set() for _ in self.coordinates]
        self.outer = set(range(self.inside,len(self.coordinates)))

    def export(self,path):
        unit = (SCALE**2,)+self.geo.seed.ZERO[1:]
        residues,roots,_,_ = arcs["modular_inputs"]([],{unit})
        assert residues=={SCALE**2}
        with path.open("w") as out:
            print(self.inside,len(self.outer),SCALE**2,file=out)
            for row in self.coordinates:
                if any(Fraction(x).denominator%PRIME==0 for x in row):
                    print(-1,-1,file=out)
                else:
                    print(*(arcs["evaluate"](row,r) for r in roots),file=out)

    def read_edges(self,path):
        seed = self.geo.seed
        nums = []
        for row in self.coordinates:
            d = lcm(*(Fraction(x).denominator for x in row))
            nums.append((d,tuple(int(x*d) for x in row)))
        counted = Counter()
        prior = (-1,-1)
        for line in path.read_text().splitlines():
            a,b = map(int,line.split())
            assert (a,b)>prior and a in self.outer and 0<=b<a
            prior = a,b
            da,p = nums[a]
            db,q = nums[b]
            den = lcm(da,db)
            difference = tuple(x*(den//da)-y*(den//db) for x,y in zip(p,q))
            norm = ((SCALE*den)**2,)+seed.ZERO[1:]
            counted["modular_candidates"]+=1
            if seed.squared_modulus(difference)==norm:
                counted["external" if b in self.outer else "mixed"]+=1
                self.adjacent[a].add(b)
                self.adjacent[b].add(a)
        assert (counted["external"],counted["mixed"])==(6893,538)
        return dict(counted)

    def peel(self):
        alive = set(self.outer)
        degrees = {i:len(self.adjacent[i]) for i in alive}
        todo = deque(sorted(i for i,d in degrees.items() if d<self.require[i]))
        while todo:
            v = todo.popleft()
            if v not in alive:
                continue
            alive.remove(v)
            for q in self.adjacent[v] & alive:
                degrees[q]-=1
                if degrees[q]==self.require[q]-1:
                    todo.append(q)
        self.active = alive
        self.removed = self.outer-alive
        return alive

    @cache
    def neighbors(self,i):
        if i in self.outer:
            return self.adjacent[i] - self.removed
        p = self.local[i]
        inside = {self.local_index[p+d] for d in self.geo.unit if p+d in self.local_index}
        return inside | (self.adjacent[i]&self.active)

    @cache
    def palette(self,i):
        return self.geo.helper["three_points"].list_masks(self.contacts[i],self.geo.rows,self.geo.full)


class Search:
    def __init__(self,pool,gap_limit):
        self.pool = pool
        self.gap_limit = gap_limit
        self.count = Counter()
        self.gaps = []

    def stop(self):
        return self.gap_limit and len(self.gaps)>=self.gap_limit

    def check(self,chosen):
        p = self.pool
        sites = sorted(chosen)
        n = sum(x in p.outer for x in sites)
        links = [(a,b) for a,b in combinations(range(5),2) if sites[a] in p.neighbors(sites[b])]
        self.count[f"eligible_with_{n}_exterior"]+=1
        if not four["support"]([p.palette(i) for i in sites],links,p.geo.full):
            self.gaps.append({"scale":SCALE,"points":[exact["q_out"](p.coordinates[i]) for i in sites],
                              "contacts":[p.contacts[i] for i in sites],"links":links})

    def root(self,root):
        p = self.pool
        seen = set()

        def visit(chosen):
            if chosen in seen or self.stop():
                return
            seen.add(chosen)
            left = 5-len(chosen)
            self.count[f"size_{len(chosen)}"]+=1
            deficits = [(u,p.require[u]-len(p.neighbors(u)&chosen)) for u in sorted(chosen)]
            deficits = [(u,k) for u,k in deficits if k>0]
            if not deficits:
                assert not left, "smaller exterior configuration meets all degree bounds"
                self.check(chosen)
                return
            if any(k>left for _,k in deficits):
                return
            forced = None
            for u,k in deficits:
                if k==left:
                    forced = p.neighbors(u) if forced is None else forced & p.neighbors(u)
            first = None
            for u,k in deficits:
                possible = p.neighbors(u) - chosen
                if forced is not None:
                    possible &= forced
                options = sorted(i for i in possible if i not in p.outer or i>=root)
                if len(options)<k:
                    return
                key = (comb(len(options),k),-k,u)
                if first is None or key<first[0]:
                    first=key,k,options
            for extra in combinations(first[2],first[1]):
                visit(chosen.union(extra))
                if self.stop():
                    break

        visit(frozenset((root,)))

    def run(self):
        for root in sorted(self.pool.active):
            self.root(root)
            if self.stop():
                break
        return {"counts":dict(self.count),"complete":not self.stop(),"gaps":self.gaps}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("exterior",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    modes=parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--export",type=Path)
    modes.add_argument("--edges",type=Path)
    parser.add_argument("--output",type=Path)
    parser.add_argument("--gap-limit",type=int,default=32)
    parser.add_argument("--expect-closed",action="store_true")
    args=parser.parse_args()
    assert args.gap_limit>=0
    f = run_path(str(args.source/"new-terminal-frontier.py"))
    pool = Pool(f["Geometry"](args.source,args.inputs,[]),args.exterior)
    if args.export:
        pool.export(args.export)
        return
    assert args.output
    edges = pool.read_edges(args.edges)
    kept = pool.peel()
    core = Counter(len(pool.contacts[i]) for i in kept)
    print(json.dumps({"edges":edges,"exterior_core":dict(core)},sort_keys=True),flush=True)
    result = {"edges":edges,"exterior_core":dict(core),**Search(pool,args.gap_limit).run()}
    args.output.write_text(json.dumps(result,sort_keys=True)+"\n")
    print(json.dumps({**result,"gaps":len(result["gaps"])},sort_keys=True),flush=True)
    if args.expect_closed:
        assert result["complete"] and not result["gaps"]


if __name__=="__main__":
    main()
