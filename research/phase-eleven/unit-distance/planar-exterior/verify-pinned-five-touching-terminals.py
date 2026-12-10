"""Check remaining attachments that touch the fixed triple."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import cache
import gzip
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
arcs = run_path(str(HERE/"verify-exterior-contact-arcs.py"))
exact = run_path(str(HERE/"finish-unit-circle-cover.py"))
old = run_path(str(HERE.parent/"verify-pinned-five-terminal-colourings.py"))
EXTERIOR_SHA = "052a5648b7633291ccb7b4ffcab6b5c9c18d5a1e98a559d0d034a0e4789a2c99"
SCALE = 343
PRIME = arcs["PRIME"]
TERMINALS = (980,1006)


def base_models(geo,shortlist,more):
    a,b = TERMINALS
    assert tuple(shortlist["terminal_ids"])==TERMINALS and shortlist["scale"]==SCALE
    fixed = tuple(geo.ext.packed(tuple(row)) for row in shortlist["fixed"])
    assert len(fixed)==len(set(fixed))==3 and set(fixed)<=geo.fifth
    assert all(x-y not in geo.unit for x,y in combinations(fixed,2))
    assert geo.ext.packed(geo.points[a])-geo.ext.packed(geo.points[b]) in geo.two

    def admissible(row):
        return row[a]==row[b] and all(old["usable"](geo,row,x) for x in fixed)

    base, = (row for row in geo.bank if admissible(row))
    edge_set = geo.seed.edge_set(geo.points,3,2)
    words = set()
    for row in set([base,*more]):
        geo.seed.check_colours(row,len(geo.points),edge_set)
        assert admissible(row)
        words.add(old["normalized"](row))
    assert len(words)>=115
    masks = [[0]*5 for _ in geo.points]
    for i,row in enumerate(sorted(words)):
        for v,c in enumerate(row):
            masks[v][c] |= 1<<i
    return fixed,masks,len(words)


class Positions:
    def __init__(self,geo,fixed,archive):
        self.geo = geo
        self.fixed = fixed
        self.unit = (SCALE**2,)+geo.seed.ZERO[1:]
        self.pi3 = geo.seed.power_of_pi(3)
        _,self.roots,_,_ = arcs["modular_inputs"]([],{self.unit})
        self.entries = {}
        local = geo.fourth | {x+d for x in fixed for d in geo.unit if x+d in geo.contacts}
        for x in sorted(local-set(fixed)):
            self.insert(x,geo.contacts[x])
        raw = archive.read_bytes()
        assert sha256(raw).hexdigest()==EXTERIOR_SHA
        rows = json.loads(gzip.decompress(raw))["outside_M3_in_K"]
        assert len(rows)==6382
        for row in rows:
            assert row["scale"]==SCALE
            point = tuple(Fraction(*a) for a in row["scaled_cyclotomic_coordinates"])
            self.insert(point,tuple(row["old_unit_neighbours"]))
        matches = exact["possible_centers"](old=[geo.unpack(x) for x in fixed],
                                           helper=geo.helper,u=0,v=1,common=[2])
        for row in sorted(matches):
            x = self.key(row)
            if x in self.entries or self.flags(x)!=7:
                continue
            contacts = tuple(exact["contacts"](row,geo.points,geo.seed.squared_modulus))
            self.insert(x,contacts)

    def insert(self,point,contacts):
        flags = self.flags(point)
        if len(contacts)+flags.bit_count()>=4:
            self.entries[point] = contacts,flags

    def key(self,row):
        if all(Fraction(x).denominator==1 for x in row):
            values = tuple(map(int,row))
            if all(x%SCALE==0 for x in self.geo.seed.multiply(self.pi3,values)):
                return self.geo.ext.packed(values)
        return row

    def point(self,x):
        return self.geo.unpack(x) if isinstance(x,int) else x

    @cache
    def projection(self,x):
        row = self.point(x)
        if any(Fraction(a).denominator%PRIME==0 for a in row):
            return None
        return tuple(arcs["evaluate"](row,r) for r in self.roots)

    def near(self,x,y):
        if isinstance(x,int) and isinstance(y,int):
            return x-y in self.geo.unit
        f,g = self.projection(x),self.projection(y)
        if f is not None and g is not None and (f[0]-g[0])*(f[1]-g[1])%PRIME!=SCALE**2:
            return False
        return self.geo.seed.squared_modulus(self.geo.seed.difference(self.point(x),self.point(y)))==self.unit

    def flags(self,x):
        return sum(1<<i for i,p in enumerate(self.fixed) if self.near(x,p))

    def degree(self,x):
        old_neighbors,flags = self.entries[x]
        return len(old_neighbors)+flags.bit_count()

    def adjacent(self):
        local = sorted(x for x in self.entries if isinstance(x,int))
        exterior = sorted(x for x in self.entries if isinstance(x,tuple))
        for x in local:
            for d in self.geo.unit:
                if d>0 and x+d in self.entries:
                    yield x,x+d
        for x in exterior:
            for y in local:
                if self.near(x,y):
                    yield x,y
        for x,y in combinations(exterior,2):
            if self.near(x,y):
                yield x,y


class Audit:
    def __init__(self,positions,masks,size,frontier,limit):
        self.p = positions
        self.f = frontier
        self.limit = limit
        self.masks = masks
        self.full = (1<<size)-1
        self.fixed = [self.make(positions.geo.contacts[x]) for x in positions.fixed]
        assert all(row.nonempty==self.full for row in self.fixed)
        self.count = Counter()
        self.gaps = []

    def stop(self):
        return self.limit and len(self.gaps)>=self.limit

    def make(self,old_neighbors):
        return self.p.geo.helper["three_points"].list_masks(old_neighbors,self.masks,self.full)

    @cache
    def palette(self,x):
        return self.make(self.p.entries[x][0])

    @cache
    def single(self,x):
        flags = self.p.entries[x][1]
        return self.f["union"](bits & ~self.f["union"](p.singleton[c] for i,p in
                               enumerate(self.fixed) if flags&(1<<i))
                               for c,bits in enumerate(self.palette(x).allowed))

    def pair(self,x,y,joined):
        fx,fy = self.p.entries[x][1],self.p.entries[y][1]
        if not joined and not fx&fy:
            return self.single(x)&self.single(y)
        for c,a in enumerate(self.palette(x).allowed):
            for d,b in enumerate(self.palette(y).allowed):
                if joined and c==d:
                    continue
                active = a & b
                if not active:
                    continue
                for i,p in enumerate(self.fixed):
                    at_x,at_y = fx&(1<<i),fy&(1<<i)
                    if at_x and at_y and c!=d:
                        active &= ~p.confined[self.f["PAIRS"][min(c,d),max(c,d)]]
                    elif at_x or at_y:
                        active &= ~p.singleton[c if at_x else d]
                if active:
                    return active
        return 0

    def gap(self,label,points):
        self.gaps.append({"shape":label,"scale":SCALE,"points":[exact["q_out"](self.p.point(x))
                                                     for x in points],
                          "old_neighbors":[self.p.entries[x][0] for x in points],
                          "fixed_masks":[self.p.entries[x][1] for x in points]})

    def run(self):
        high = [x for x in self.p.entries if self.p.degree(x)>=5]
        for x in high:
            if self.p.entries[x][1]:
                self.count["single"]+=1
                if not self.single(x):
                    self.gap("single",(x,))
                    if self.stop():
                        return
        for x,y in self.p.adjacent():
            if not (self.p.entries[x][1]|self.p.entries[y][1]):
                continue
            self.count["adjacent_pair"]+=1
            if not self.pair(x,y,True):
                self.gap("adjacent_pair",(x,y))
                if self.stop():
                    return
        for i,x in enumerate(high):
            if not self.p.entries[x][1]:
                continue
            for j,y in enumerate(high):
                if i==j or (self.p.entries[y][1] and j<i) or self.p.near(x,y):
                    continue
                self.count["nonadjacent_pair"]+=1
                if not self.pair(x,y,False):
                    self.gap("nonadjacent_pair",(x,y))
                    if self.stop():
                        return


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("exterior",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--shortlist",type=Path,required=True)
    parser.add_argument("--models",type=Path,action="append",required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--gap-limit",type=int,default=32)
    parser.add_argument("--expect-closed",action="store_true")
    args = parser.parse_args()
    assert args.gap_limit>=0
    frontier = run_path(str(args.source/"new-terminal-frontier.py"))
    geo = frontier["Geometry"](args.source,args.inputs,[])
    rows = []
    for path in args.models:
        with gzip.open(path,"rt") as stream:
            rows.extend(json.load(stream))
    fixed,masks,size = base_models(geo,json.loads(args.shortlist.read_text()),rows)
    positions = Positions(geo,fixed,args.exterior)
    audit = Audit(positions,masks,size,frontier,args.gap_limit)
    audit.run()
    result = {"models":size,"slots":len(positions.entries),
              "exterior_slots":sum(isinstance(x,tuple) for x in positions.entries),
              "counts":dict(audit.count),"complete":not audit.stop(),"gaps":audit.gaps}
    args.output.write_text(json.dumps(result,sort_keys=True)+"\n")
    print(json.dumps({**result,"gaps":len(audit.gaps)},sort_keys=True),flush=True)
    if args.expect_closed:
        assert result["complete"] and not audit.gaps


if __name__=="__main__":
    main()
