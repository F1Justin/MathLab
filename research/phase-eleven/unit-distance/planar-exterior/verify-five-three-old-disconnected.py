"""Audit disconnected five-point attachments containing an old-degree-three vertex."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path
from time import monotonic


SHAPES = ("three-and-edge", "three-and-two-isolates", "four-and-isolate")


def advance(previous, allowed):
    a, b, c, d, e = previous
    return tuple(x & y for x, y in zip(allowed, (b|c|d|e, a|c|d|e, a|b|d|e, a|b|c|e, a|b|c|d)))


def path_or_cycle(palettes, cycle, union):
    if not cycle:
        active = palettes[0].allowed
        for row in palettes[1:]:
            active = advance(active, row.allowed)
        return union(active)
    support = 0
    for i, bits in enumerate(palettes[0].allowed):
        active = tuple(bits if c == i else 0 for c in range(5))
        for row in palettes[1:]:
            active = advance(active, row.allowed)
        support |= union(bits for c, bits in enumerate(active) if c != i)
    return support


class Audit:
    def __init__(self, geo, source, duration, limit):
        self.geo = geo
        self.frontier = run_path(str(source/"new-terminal-frontier.py"))
        self.library = run_path(str(source/"verify-four-disconnected-edges.py"))
        self.catalogue = self.library["Checks"](geo, duration, limit)
        self.source = source
        self.old_three = geo.third - geo.fourth
        self.deadline = monotonic() + duration
        self.limit = limit
        self.counts = Counter()
        self.gaps = []
        self.complete = []
        self.stop_reason = None

    def stopped(self):
        if self.limit and len(self.gaps) >= self.limit:
            self.stop_reason = "gap_limit"
        elif monotonic() >= self.deadline:
            self.stop_reason = "time_limit"
        return self.stop_reason is not None

    def gap(self, shape, points, links):
        c = self.catalogue
        assert len(set(points)) == 5 and set(points) & self.old_three
        actual = {pair for pair in combinations(range(5),2) if points[pair[1]] in c.graph[points[pair[0]]]}
        assert actual == set(links)
        assert all(len(self.geo.contacts[x])+sum(i in pair for pair in actual) >= 5
                   for i, x in enumerate(points))
        self.gaps.append({"shape": shape, "scale": 343, "new_points": [self.geo.unpack(x) for x in points],
                          "old_neighbours": [self.geo.contacts[x] for x in points], "new_edges": sorted(actual)})

    def triples(self):
        c = self.catalogue
        for x in sorted(c.graph):
            if self.stopped():
                return
            near = c.graph[x]
            a = c.palettes[x]
            for y, z in combinations(sorted(near),2):
                if z in c.graph[y]:
                    if x > y or not self.old_three.intersection((x,y,z)):
                        continue
                    support = self.library["triangle_models"](a,c.palettes[y],c.palettes[z])
                    yield (x,y,z),((0,1),(0,2),(1,2)),support
                elif x in self.old_three and y in self.geo.fourth and z in self.geo.fourth:
                    support = self.library["path_models"](a,c.palettes[y],c.palettes[z])
                    yield (x,y,z),((0,1),(0,2)),support

    def three_and_edge(self):
        mode = "three-and-edge"
        c = self.catalogue
        for triangle_or_path, links, support in self.triples():
            assert support
            self.counts[(mode,len(links))] += 1
            blocked = c.edge_covers.covers(support)
            if blocked:
                forbidden = set(triangle_or_path).union(*(c.graph[x] for x in triangle_or_path))
                for i in self.frontier["indices"](blocked):
                    p, q = c.edges[i]
                    if p not in forbidden and q not in forbidden:
                        self.gap(mode,(*triangle_or_path,p,q),(*links,(3,4)))
                        if self.stopped():
                            return

    def three_and_two_isolates(self):
        mode = "three-and-two-isolates"
        c = self.catalogue
        for triangle_or_path, links, support in self.triples():
            assert support
            self.counts[(mode,len(links))] += 1
            eligible = c.isolates.world & ~self.frontier["union"](c.closed[x] for x in triangle_or_path)
            for i, j in c.isolates.pairs(support, eligible):
                p,q = c.sites[i],c.sites[j]
                if q not in c.graph[p]:
                    self.gap(mode,(*triangle_or_path,p,q),links)
                    if self.stopped():
                        return

    def four_and_isolate(self):
        mode = "four-and-isolate"
        c = self.catalogue
        extensions = self.source/"planar-exterior"
        local = run_path(str(extensions/"verify-local-four-connected.py"))
        star_support = run_path(str(extensions/"verify-five-two-old-isolate.py"))["model_sets"]
        sites = sorted(c.graph)
        rank = {x:i for i,x in enumerate(sites)}
        near = [{rank[y] for y in c.graph[x]} for x in sites]
        old_degree = [len(self.geo.contacts[x]) for x in sites]
        shapes = (local["star_shapes"](near,old_degree),local["degree_two_shapes"](near,old_degree))
        for has_hub, families in zip((True,False),shapes):
            for number, ids in enumerate(families):
                if number%1024==0 and self.stopped():
                    return
                if all(old_degree[i]>3 for i in ids):
                    continue
                points = tuple(sites[i] for i in ids)
                links = [pair for pair in combinations(range(4),2) if ids[pair[1]] in near[ids[pair[0]]]]
                self.counts[(mode,len(links))] += 1
                palettes = [c.palettes[x] for x in points]
                if has_hub:
                    leaves = [(a-1,b-1) for a,b in links if a>0]
                    support = star_support(self.frontier,palettes[0],palettes[1:],leaves,self.geo.full)
                else:
                    support = path_or_cycle(palettes,len(links)==4,self.frontier["union"])
                assert support
                admissible = c.isolates.covers(support) & ~self.frontier["union"](c.closed[x] for x in points)
                for i in self.frontier["indices"](admissible):
                    self.gap(mode,(*points,c.sites[i]),links)
                    if self.stopped():
                        return

    def run(self, modes):
        for mode in modes:
            getattr(self,mode.replace("-","_"))()
            if self.stopped():
                break
            self.complete.append(mode)
            print(json.dumps({"mode": mode,"source_components": sum(n for (m,k),n in self.counts.items()
                                                                     if m==mode),"gaps":len(self.gaps)}),flush=True)
        counts = [{"mode":m,"component_edges":k,"cases":n}
                  for (m,k),n in sorted(self.counts.items())]
        return {"complete":self.complete,"bank":len(self.geo.bank),"old_three_sites":len(self.old_three),
                "counts":counts,"gaps":self.gaps,"status":self.stop_reason or "complete"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--seconds",type=float,default=110)
    parser.add_argument("--gap-limit",type=int,default=40)
    parser.add_argument("--only",choices=SHAPES,action="append")
    parser.add_argument("--expect-closed",action="store_true")
    args = parser.parse_args()
    assert args.seconds>0 and args.gap_limit>=0
    f = run_path(str(args.source/"new-terminal-frontier.py"))
    geo = f["Geometry"](args.source,args.inputs,[])
    modes = list(dict.fromkeys(args.only or SHAPES))
    result = Audit(geo,args.source,args.seconds,args.gap_limit).run(modes)
    args.output.write_text(json.dumps(result,sort_keys=True)+"\n")
    print(json.dumps({**result,"gaps":len(result["gaps"])},sort_keys=True),flush=True)
    if args.expect_closed:
        assert result["complete"]==modes and not result["gaps"]


if __name__=="__main__":
    main()
