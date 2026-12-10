"""Replay isolated and single-edge triples with at least one new terminal."""

import argparse
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from runpy import run_path
from time import perf_counter


HERE = Path(__file__).resolve().parent
frontier = run_path(str(HERE / "new-terminal-frontier.py"))
Geometry, Report, Covers = (frontier[key] for key in ("Geometry","Report","Covers"))
indices = frontier["indices"]
one_relation, two_relations = frontier["one_relation"], frontier["two_relations"]
edge_support = frontier["edge_support"]
projection = frontier["edge_end_projection"]
SCOPES = ("old-independent", "new-independent", "old-isolated", "old-attached", "new-attached")
MODES = ("equal","different")
EMPTY = ()
EDGE = ((0,1),)
LAST_EDGE = ((1,2),)


class Isolates:
    def __init__(self, geo):
        self.geo = geo
        self.sites = tuple(sorted(geo.fifth))
        self.rank = {x: i for i,x in enumerate(self.sites)}
        self.live = tuple(geo.palette(x).nonempty for x in self.sites)
        self.index = Covers([geo.full ^ mask for mask in self.live], len(geo.bank))
        self.allowed = lru_cache(maxsize=16384)(self.allowed)

    def allowed(self, x):
        forbidden = 0
        j = self.rank.get(x)
        if j is not None:
            forbidden |= 1 << j
        for d in self.geo.unit:
            j = self.rank.get(x+d)
            if j is not None:
                forbidden |= 1 << j
        return self.index.world ^ forbidden


def relation_sets(ends, geo):
    for x, targets in sorted(ends.items()):
        colours = geo.palette(x).allowed
        for v in targets:
            yield x, v, one_relation(colours, geo.rows[v])


def old_independent(geo, ends, isolates, report):
    n = len(geo.points)
    for x,v,masks in relation_sets(ends, geo):
        report.tested["old-independent-terminal-pairs"] += 1
        allowed = isolates.allowed(x)
        for i,required in enumerate(masks):
            for j,k in isolates.index.pairs(required, allowed):
                y,z = isolates.sites[j],isolates.sites[k]
                if z-y not in geo.unit:
                    opposite = masks[1-i] & isolates.live[j] & isolates.live[k]
                    report.gap("old-independent", (x,y,z), EMPTY, (v,n), MODES[i], opposite)


def new_independent(geo, isolates, report):
    n = len(geo.points)
    directions = sorted(d for d in geo.two if d > 0)
    for x in sorted(geo.third):
        x_colours = geo.palette(x).allowed
        for step in directions:
            z = x+step
            if z not in geo.third:
                continue
            report.tested["new-independent-terminal-pairs"] += 1
            masks = two_relations(x_colours, geo.palette(z))
            for i,required in enumerate(masks):
                covered = isolates.index.covers(required)
                if covered:
                    covered &= isolates.allowed(x) & isolates.allowed(z)
                    for j in indices(covered):
                        y = isolates.sites[j]
                        opposite = masks[1-i] & isolates.live[j]
                        report.gap("new-independent", (x,y,z), EMPTY, (n,n+2), MODES[i], opposite)


def old_isolated(geo, ends, report):
    n = len(geo.points)
    edges = tuple(geo.edges(geo.fourth))
    assert len(edges) == 18432
    live = tuple(edge_support(geo.palette(y), geo.palette(z)) for y,z in edges)
    cover = Covers([geo.full ^ mask for mask in live], len(geo.bank))
    for x,v,masks in relation_sets(ends, geo):
        report.tested["old-isolated-terminal-pairs"] += 1
        for i,required in enumerate(masks):
            for k in indices(cover.covers(required)):
                y,z = edges[k]
                if x != y and x != z and y-x not in geo.unit and z-x not in geo.unit:
                    opposite = masks[1-i] & live[k]
                    report.gap("old-isolated", (x,y,z), LAST_EDGE, (v,n), MODES[i], opposite)


def incident_edges(geo, valid_leaves):
    attached = defaultdict(list)
    for y in sorted(geo.fourth):
        for step in geo.unit:
            x = y+step
            if x in valid_leaves:
                attached[x].append(y)
    return attached


def old_attached(geo, ends, near, isolates, report):
    n = len(geo.points)
    for x,others in sorted(near.items()):
        if x not in ends:
            continue
        palette = geo.palette(x)
        for y in others:
            offered = projection(palette, geo.palette(y))
            for v in ends[x]:
                report.tested["old-attached-terminal-edge-choices"] += 1
                masks = one_relation(offered, geo.rows[v])
                for i,required in enumerate(masks):
                    covered = isolates.index.covers(required)
                    if covered:
                        covered &= isolates.allowed(x) & isolates.allowed(y)
                        for k in indices(covered):
                            z = isolates.sites[k]
                            opposite = masks[1-i] & isolates.live[k]
                            report.gap("old-attached", (x,y,z), EDGE, (v,n), MODES[i], opposite)


def new_attached(geo, near, report):
    n = len(geo.points)

    @lru_cache(maxsize=32768)
    def permitted(x, y):
        return projection(geo.palette(x), geo.palette(y))

    directions = sorted(geo.two)
    for z in sorted(geo.third):
        available = geo.palette(z)
        for step in directions:
            x = z+step
            for y in near.get(x, ()):
                if y != z and y-z not in geo.unit:
                    result = two_relations(permitted(x,y), available)
                    report.check("new-attached", (x,y,z), EDGE, (n,n+2), result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--more", type=Path, action="append", default=[])
    parser.add_argument("--case", action="append", choices=SCOPES)
    parser.add_argument("--limit", type=int, default=500)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--expect-closed", action="store_true")
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("the candidate limit must be nonnegative")
    start = perf_counter()
    needed = set(args.case or SCOPES)
    geo = Geometry(args.source, args.inputs, args.more)
    report = Report(geo, args.limit)
    if needed & {"old-independent","new-independent","old-attached"}:
        isolates = Isolates(geo)
    if needed & {"old-independent","old-isolated","old-attached"}:
        ends = geo.old_terminals(1 if "old-attached" in needed else 3)
        if needed & {"old-independent","old-isolated"}:
            isolated_ends = {x: v for x,v in ends.items() if x in geo.third}
    if needed & {"old-attached","new-attached"}:
        near = incident_edges(geo, geo.contacts if "new-attached" in needed else ends)
    for scope in SCOPES:
        if scope not in needed:
            continue
        print(f"Checking {scope}.", flush=True)
        if scope == "old-independent":
            old_independent(geo, isolated_ends, isolates, report)
        elif scope == "new-independent":
            new_independent(geo, isolates, report)
        elif scope == "old-isolated":
            old_isolated(geo, isolated_ends, report)
        elif scope == "old-attached":
            old_attached(geo, ends, near, isolates, report)
        else:
            new_attached(geo, near, report)
        print(f"{scope} checked in {perf_counter()-start:.2f}s.", flush=True)
    report.finish(args.output, args.expect_closed, perf_counter()-start)


if __name__ == "__main__":
    main()
