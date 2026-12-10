"""Audit mixed three-contact and higher-contact five-point graphs with a new degree-three or degree-four vertex."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path
from time import monotonic


MODES = ("four-neighbours", "two-shared", "one-shared")


class Search:
    def __init__(self,geo,args):
        self.geo = geo
        self.frontier = run_path(str(args.source/"new-terminal-frontier.py"))
        library = args.source/"planar-exterior"/"verify-five-two-old-connected.py"
        self.witness = run_path(str(library))
        self.degree = {x:len(geo.contacts[x]) for x in geo.third}
        self.low = geo.third-geo.fourth
        self.hubs = sorted(self.low if args.center=="three" else geo.fourth)
        self.graph = {x:set() for x in geo.third}
        for x,y in geo.edges(geo.third):
            self.graph[x].add(y)
            self.graph[y].add(x)
        self.palettes = {x:geo.palette(x) for x in self.graph}
        self.deadline = monotonic()+args.seconds
        self.limit = args.gap_limit
        self.stop = None
        self.gaps = []
        self.counts = Counter()

    def stopped(self):
        if self.limit and len(self.gaps)>=self.limit:
            self.stop = "gap_limit"
        elif monotonic()>=self.deadline:
            self.stop = "time_limit"
        return self.stop is not None

    def mixed(self,sites):
        return self.low.intersection(sites) and not self.low.issuperset(sites)

    def designated(self,sites,degrees):
        if max(degrees)!=3:
            return False
        return sites[0]==min((x for x,d in zip(sites,degrees) if d==3),key=lambda x:(x not in self.low,x))

    def gap(self,mode,sites):
        assert len(set(sites))==5 and self.mixed(sites)
        links = [(a,b) for a,b in combinations(range(5),2) if sites[b] in self.graph[sites[a]]]
        degrees = tuple(sum(i in e for e in links) for i in range(5))
        assert all(self.degree[x]+d>=5 for x,d in zip(sites,degrees))
        if mode!="four-neighbours":
            assert self.designated(sites,degrees)
        self.gaps.append({"shape":mode,"scale":343,"new_points":[self.geo.unpack(x) for x in sites],
                          "old_neighbours":[self.geo.contacts[x] for x in sites],"new_edges":links})

    def check(self,mode,sites,links):
        palettes = [self.palettes[x] for x in sites]
        self.counts[(mode,len(links))] += 1
        if len(links)==4:
            avoiding = [self.frontier["other_colors"](p) for p in palettes[1:]]
            found = any(a&b&c&d&e for a,b,c,d,e in zip(palettes[0].allowed,*avoiding))
        else:
            found = self.witness["witness"](palettes,links,self.geo.full)
        if not found:
            self.gap(mode,sites)

    def possible_leaves(self,hub,threshold):
        near = self.graph[hub]
        return {x for x in near if self.degree[x]+len(self.graph[x]&near)>=threshold}

    def four_neighbours(self):
        for hub in self.hubs:
            if self.stopped():
                return
            for leaves in combinations(sorted(self.possible_leaves(hub,4)),4):
                sites = (hub,*leaves)
                if not self.mixed(sites):
                    continue
                leaf_edges = [(a,b) for a,b in combinations(range(4),2) if leaves[b] in self.graph[leaves[a]]]
                if any(self.degree[x]+sum(i in e for e in leaf_edges)<4 for i,x in enumerate(leaves)):
                    continue
                links = [(0,i) for i in range(1,5)]+[(a+1,b+1) for a,b in leaf_edges]
                self.check("four-neighbours",sites,links)
                if self.limit and len(self.gaps)>=self.limit:
                    return

    def two_shared(self):
        for hub in self.hubs:
            if self.stopped():
                return
            near = self.graph[hub]
            ordinary = self.possible_leaves(hub,4)
            for a,b in combinations(sorted(near),2):
                fifth = a+b-hub
                if fifth==hub or fifth in near or fifth not in self.graph:
                    continue
                assert fifth in self.graph[a] and fifth in self.graph[b]
                ab = b in self.graph[a]
                for c in ordinary-{a,b}:
                    ac,bc = c in self.graph[a],c in self.graph[b]
                    if self.degree[c]+ac+bc<4:
                        continue
                    sites = (hub,a,b,c,fifth)
                    if not self.mixed(sites) or not self.designated(sites,(3,2+ab+ac,2+ab+bc,1+ac+bc,2)):
                        continue
                    assert fifth not in self.graph[c]
                    links = [(0,1),(0,2),(0,3),(1,4),(2,4)]
                    links.extend((i,j) for yes,i,j in ((ab,1,2),(ac,1,3),(bc,2,3)) if yes)
                    self.check("two-shared",sites,links)
                    if self.limit and len(self.gaps)>=self.limit:
                        return

    def one_shared(self):
        for hub in self.hubs:
            if self.stopped():
                return
            near = self.graph[hub]
            ordinary = self.possible_leaves(hub,4)
            for a in sorted(near):
                fifth_sites = (self.graph[a]&self.geo.fourth)-near-{hub}
                if not fifth_sites:
                    continue
                for b,c in combinations(sorted(ordinary-{a}),2):
                    ab,ac,bc = b in self.graph[a],c in self.graph[a],c in self.graph[b]
                    if self.degree[b]+ab+bc<4 or self.degree[c]+ac+bc<4:
                        continue
                    quartet = (hub,a,b,c)
                    if not self.low.intersection(quartet):
                        continue
                    choices = fifth_sites-self.graph[b]-self.graph[c]
                    if not choices or not self.designated(quartet,(3,2+ab+ac,1+ab+bc,1+ac+bc)):
                        continue
                    support = self.witness["one_shared_support"](self.frontier,[self.palettes[x] for x in quartet],(ab,ac,bc))
                    self.counts[("one-shared",4+ab+ac+bc)] += len(choices)
                    for fifth in choices:
                        other = self.frontier["other_colors"](self.palettes[fifth])
                        if not any(a&b for a,b in zip(support,other)):
                            self.gap("one-shared",(*quartet,fifth))
                            if self.limit and len(self.gaps)>=self.limit:
                                return

    def run(self,modes):
        complete = []
        for mode in modes:
            getattr(self,mode.replace("-","_"))()
            print(json.dumps({"mode":mode,"tested":sum(n for (m,_),n in self.counts.items() if m==mode),
                              "gaps_so_far":len(self.gaps),"stop":self.stop}),flush=True)
            if self.stopped():
                break
            complete.append(mode)
        return {"complete":complete,"counts":[{"mode":mode,"new_edges":edges,"cases":n}
                                               for (mode,edges),n in sorted(self.counts.items())],
                "bank":len(self.geo.bank),"candidate_sites":len(self.graph),"hubs":len(self.hubs),
                "gaps":self.gaps,"status":self.stop or "complete"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--center",choices=("three","at-least-four"),default="three")
    parser.add_argument("--mode",choices=MODES,action="append")
    parser.add_argument("--seconds",type=float,default=120)
    parser.add_argument("--gap-limit",type=int,default=40)
    parser.add_argument("--expect-closed",action="store_true")
    args = parser.parse_args()
    assert args.seconds>0 and args.gap_limit>=0
    frontier = run_path(str(args.source/"new-terminal-frontier.py"))
    geo = frontier["Geometry"](args.source,args.inputs,[])
    modes = list(dict.fromkeys(args.mode or MODES))
    result = {"center":args.center,**Search(geo,args).run(modes)}
    args.output.write_text(json.dumps(result,sort_keys=True)+"\n")
    if args.expect_closed:
        assert result["complete"]==modes and not result["gaps"]


if __name__=="__main__":
    main()
