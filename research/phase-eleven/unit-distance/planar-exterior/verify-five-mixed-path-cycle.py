"""Audit the path and cycle cases among connected five-point attachments with a three-contact site."""

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path
from time import monotonic


MODES = ("path", "cycle")


class Search:
    def __init__(self,geo,args):
        self.geo = geo
        self.frontier = run_path(str(args.source/"new-terminal-frontier.py"))
        library = args.source/"planar-exterior"/"verify-five-two-old-connected.py"
        self.witness = run_path(str(library))["witness"]
        self.graph = {x:set() for x in geo.third}
        for x,y in geo.edges(geo.third):
            self.graph[x].add(y)
            self.graph[y].add(x)
        self.sites = sorted(self.graph)
        self.low = geo.third-geo.fourth
        self.palettes = {x:geo.palette(x) for x in self.sites}
        self.deadline = monotonic()+args.seconds
        self.limit = args.gap_limit
        self.counts = Counter()
        self.gaps = []
        self.stop = None

    def stopped(self):
        if self.limit and len(self.gaps)>=self.limit:
            self.stop = "gap_limit"
        elif monotonic()>=self.deadline:
            self.stop = "time_limit"
        return self.stop is not None

    def gap(self,mode,sites,links):
        assert len(set(sites))==5 and set(sites)&self.low and not set(sites)<=self.low
        assert {pair for pair in combinations(range(5),2) if sites[pair[1]] in self.graph[sites[pair[0]]]}==set(links)
        assert all(len(self.geo.contacts[x])+sum(i in pair for pair in links)>=5 for i,x in enumerate(sites))
        self.gaps.append({"shape":mode,"scale":343,"new_points":[self.geo.unpack(x) for x in sites],
                          "old_neighbours":[self.geo.contacts[x] for x in sites],"new_edges":links})

    @lru_cache(maxsize=65536)
    def arm_support(self,middle,far):
        a,b = self.palettes[middle],self.palettes[far]
        return self.frontier["except_colour"](self.frontier["edge_end_projection"](a,b))

    def path(self):
        fourth_near = {x:row&self.geo.fourth for x,row in self.graph.items()}
        for center in self.sites:
            if self.stopped():
                return
            near = self.graph[center]
            c = self.palettes[center].allowed
            arms = [(x,z,tuple(a&b for a,b in zip(c,self.arm_support(x,z))))
                    for x in sorted(near) for z in sorted(fourth_near[x]-near-{center})]
            cap = center in self.low
            for (a,b,u),(d,e,v) in combinations(arms,2):
                if a==d or b==e or not (cap or a in self.low or d in self.low):
                    continue
                self.counts["path_arm_pairs"] += 1
                if any(x&y for x,y in zip(u,v)):
                    continue
                if d in self.graph[a] or e in self.graph[a] or d in self.graph[b] or e in self.graph[b]:
                    continue
                self.gap("path",(b,a,center,d,e),[(0,1),(1,2),(2,3),(3,4)])
                if self.stopped():
                    return

    def cycle(self):
        for center in self.sites:
            if self.stopped():
                return
            near = self.graph[center]
            arms = defaultdict(list)
            for a in sorted(x for x in near if x>center):
                for b in self.graph[a]-near-{center}:
                    if b>center:
                        arms[b].append(a)
            tips = set(arms)
            for b in sorted(tips):
                for e in sorted(self.graph[b]&tips):
                    if e<=b:
                        continue
                    for a in arms[b]:
                        if e in self.graph[a]:
                            continue
                        for d in arms[e]:
                            if d==a or d in self.graph[a] or d in self.graph[b]:
                                continue
                            sites = (b,a,center,d,e)
                            subset = set(sites)
                            if not subset&self.low or subset<=self.low:
                                continue
                            self.counts["chordless_cycles"] += 1
                            links = ((0,1),(0,4),(1,2),(2,3),(3,4))
                            if not self.witness([self.palettes[x] for x in sites],links,self.geo.full):
                                self.gap("cycle",sites,links)
                                if self.stopped():
                                    return

    def run(self,modes):
        complete = []
        for mode in modes:
            getattr(self,mode)()
            print(json.dumps({"mode":mode,"bank":len(self.geo.bank),"gaps_so_far":len(self.gaps),
                              "counts":dict(self.counts),"stop":self.stop},sort_keys=True),flush=True)
            if self.stopped():
                break
            complete.append(mode)
        return {"complete":complete,"counts":dict(self.counts),"gaps":self.gaps,"status":self.stop or "complete"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--mode",choices=MODES,action="append")
    parser.add_argument("--seconds",type=float,default=120)
    parser.add_argument("--gap-limit",type=int,default=32)
    parser.add_argument("--expect-closed",action="store_true")
    args = parser.parse_args()
    assert args.seconds>0 and args.gap_limit>=0
    frontier = run_path(str(args.source/"new-terminal-frontier.py"))
    geo = frontier["Geometry"](args.source,args.inputs,[])
    modes = list(dict.fromkeys(args.mode or MODES))
    result = Search(geo,args).run(modes)
    args.output.write_text(json.dumps(result,sort_keys=True)+"\n")
    if args.expect_closed:
        assert result["complete"]==modes and not result["gaps"]


if __name__=="__main__":
    main()
