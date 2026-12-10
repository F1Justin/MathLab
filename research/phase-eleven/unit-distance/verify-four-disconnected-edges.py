"""Cover the four disconnected attachment shapes that contain unit edges."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path
from time import monotonic


HERE = Path(__file__).resolve().parent
f = run_path(str(HERE / "new-terminal-frontier.py"))
indices,union = f["indices"],f["union"]
MODES = ("two_edges","path_and_isolate","triangle_and_isolate","edge_and_two_isolates")


def path_models(middle,left,right):
    return left.nonempty & right.nonempty & union(
        a & ~b & ~c for a,b,c in zip(middle.allowed,left.singleton,right.singleton))


def triangle_models(a,b,c):
    conflict = union((x&y)|(x&z)|(y&z) for x,y,z in zip(a.singleton,b.singleton,c.singleton))
    conflict |= union(x&y&z for x,y,z in zip(a.confined,b.confined,c.confined))
    return a.nonempty & b.nonempty & c.nonempty & ~conflict


class Checks:
    def __init__(self,geo,seconds,limit):
        self.geo = geo
        self.limit = limit
        self.graph = {x:set() for x in geo.third}
        for x,y in geo.edges(geo.third):
            self.graph[x].add(y)
            self.graph[y].add(x)
        self.sites = sorted(geo.fifth)
        self.site_ids = {x:i for i,x in enumerate(self.sites)}
        self.closed = {x:union(1<<self.site_ids[y] for y in neighbours|{x} if y in geo.fifth)
                       for x,neighbours in self.graph.items()}
        self.palettes = {x:geo.palette(x) for x in self.graph}
        self.isolates = f["Covers"]([geo.full ^ self.palettes[x].nonempty for x in self.sites],
                                    len(geo.bank))
        self.edges = [(x,y) for x in sorted(geo.fourth)
                      for y in sorted(self.graph[x] & geo.fourth) if x<y]
        assert len(self.edges)==18432 and len(self.sites)==2744
        self.edge_support = [f["edge_support"](self.palettes[x],self.palettes[y]) for x,y in self.edges]
        assert all(self.edge_support)
        self.edge_covers = f["Covers"]([geo.full^mask for mask in self.edge_support],len(geo.bank))
        self.count = Counter()
        self.gap_count = Counter()
        self.gaps = []
        self.deadline = monotonic()+seconds
        self.stop_reason = None

    def stopped(self):
        if self.limit and len(self.gaps)>=self.limit:
            self.stop_reason = "gap_limit"
        elif monotonic()>=self.deadline:
            self.stop_reason = "time_limit"
        return self.stop_reason is not None

    def gap(self,mode,points,links):
        assert len(set(points))==4
        actual = [(i,j) for i,j in combinations(range(4),2) if points[j] in self.graph[points[i]]]
        assert actual==links
        self.gap_count[mode]+=1
        self.gaps.append({"shape":mode,"scale":343,"sites":[self.geo.unpack(x) for x in points],
                          "old_unit_neighbours":[self.geo.contacts[x] for x in points],"new_edges":links})

    def two_edges(self):
        mode = "two_edges"
        for i,((a,b),required) in enumerate(zip(self.edges,self.edge_support)):
            if self.stopped():
                return
            self.count[mode]+=1
            # Keep each unordered pair once.
            choices = self.edge_covers.covers(required) & ~((1<<(i+1))-1)
            forbidden = self.graph[a] | self.graph[b]
            for j in indices(choices):
                c,d = self.edges[j]
                # The original edge puts a and b themselves in the union.
                if c in forbidden or d in forbidden:
                    continue
                self.gap(mode,(a,b,c,d),[(0,1),(2,3)])
                if self.stopped():
                    return

    def edge_and_two_isolates(self):
        mode = "edge_and_two_isolates"
        for (a,b),required in zip(self.edges,self.edge_support):
            if self.stopped():
                return
            self.count[mode]+=1
            eligible = self.isolates.world & ~(self.closed[a]|self.closed[b])
            for i,j in self.isolates.pairs(required,eligible):
                c,d = self.sites[i],self.sites[j]
                if d not in self.graph[c]:
                    self.gap(mode,(a,b,c,d),[(0,1)])
                    if self.stopped():
                        return

    def triples(self,mode):
        triangle = mode=="triangle_and_isolate"
        for x in sorted(self.graph):
            if self.stopped():
                return
            row = sorted(self.graph[x] if triangle else self.graph[x] & self.geo.fourth)
            for y,z in combinations(row,2):
                if triangle:
                    if x>y or z not in self.graph[y]:
                        continue
                    required = triangle_models(self.palettes[x],self.palettes[y],self.palettes[z])
                    links = [(0,1),(0,2),(1,2)]
                else:
                    if z in self.graph[y]:
                        continue
                    required = path_models(self.palettes[x],self.palettes[y],self.palettes[z])
                    links = [(0,1),(0,2)]
                self.count[mode]+=1
                assert required
                choices = self.isolates.covers(required) & ~(self.closed[x]|self.closed[y]|self.closed[z])
                for i in indices(choices):
                    self.gap(mode,(x,y,z,self.sites[i]),links)
                    if self.stopped():
                        return

    def run(self,modes):
        complete = []
        for mode in modes:
            if mode=="two_edges":
                self.two_edges()
                expected = 18432
            elif mode=="edge_and_two_isolates":
                self.edge_and_two_isolates()
                expected = 18432
            else:
                self.triples(mode)
                expected = 8460 if mode=="triangle_and_isolate" else 186587
            print(json.dumps({"shape":mode,"source_components":self.count[mode],
                              "gaps":self.gap_count[mode],"stop":self.stop_reason},sort_keys=True),flush=True)
            if self.stop_reason:
                break
            assert self.count[mode]==expected
            complete.append(mode)
        return complete


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--seconds",type=float,default=100)
    parser.add_argument("--gap-limit",type=int,default=32)
    parser.add_argument("--only",choices=MODES,action="append")
    parser.add_argument("--expect-closed",action="store_true")
    args = parser.parse_args()
    assert args.seconds>0 and args.gap_limit>=0
    modes = list(dict.fromkeys(args.only)) if args.only else list(MODES)
    geo = f["Geometry"](args.source,args.inputs,[])
    checks = Checks(geo,args.seconds,args.gap_limit)
    complete = checks.run(modes)
    result = {"complete":complete,"count":dict(checks.count),"status":checks.stop_reason or "complete",
              "bank":len(geo.bank),"gap_count":dict(checks.gap_count),"gaps":checks.gaps}
    args.output.write_text(json.dumps(result,sort_keys=True)+"\n")
    print(json.dumps({**result,"gaps":len(checks.gaps)},sort_keys=True),flush=True)
    if args.expect_closed:
        assert complete==modes and not checks.gaps


if __name__ == "__main__":
    main()
