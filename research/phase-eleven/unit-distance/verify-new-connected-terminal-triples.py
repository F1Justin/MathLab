"""Replay one-new-terminal relations in all connected three-point extensions."""

import argparse
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from runpy import run_path
from time import perf_counter


HERE = Path(__file__).resolve().parent
frontier = run_path(str(HERE / "new-terminal-frontier.py"))
Geometry, Report = (frontier[key] for key in ("Geometry","Report"))
one_relation = frontier["one_relation"]
edge_end_projection = frontier["edge_end_projection"]
midpoint_projection = frontier["midpoint_projection"]
edge_avoiding, except_colour = frontier["edge_avoiding"], frontier["except_colour"]
CENTER_EDGES = ((0,1),(0,2))
LEAF_EDGES = ((0,1),(1,2))
TRIANGLE = ((0,1),(0,2),(1,2))
SCOPES = ("terminal-center", "terminal-leaf", "terminal-triangle")


def check(geo, report, scope, old_endpoints, triple, links, available):
    n = len(geo.points)
    for v in old_endpoints:
        result = one_relation(available, geo.rows[v])
        report.check(scope, triple, links, (v,n), result)


def terminal_center(geo, terminal, report):
    wings = defaultdict(list)
    for y in sorted(geo.fourth):
        for step in geo.unit:
            x = y+step
            if x in terminal:
                wings[x].append(y)
    for x, others in sorted(wings.items()):
        middle = geo.palette(x)
        for y,z in combinations(others,2):
            if z-y not in geo.unit:
                projected = midpoint_projection(geo.palette(y), geo.palette(z))
                available = tuple(a & b for a,b in zip(middle.allowed, projected))
                check(geo, report, "terminal-center", terminal[x], (x,y,z), CENTER_EDGES, available)


def terminal_leaf(geo, terminal, report):
    for y in sorted(geo.third):
        around = [y+step for step in geo.unit]
        options = [x for x in around if x in terminal and x in geo.contacts]
        if not options:
            continue
        middle = geo.palette(y)
        for z in around:
            if z not in geo.fourth:
                continue
            projected = except_colour(edge_end_projection(middle, geo.palette(z)))
            for x in options:
                if x != z and z-x not in geo.unit:
                    available = tuple(a & b for a,b in zip(geo.palette(x).allowed, projected))
                    check(geo, report, "terminal-leaf", terminal[x], (x,y,z), LEAF_EDGES, available)


def terminal_triangle(geo, terminal, report):
    turn = {}
    for step in geo.unit:
        row = geo.unpack(step)
        plus, minus = [geo.ext.packed(geo.seed.multiply(row, geo.seed.power(k))) for k in (7,-7)]
        assert plus != minus and all(q in geo.unit and q-step in geo.unit for q in (plus,minus))
        turn[step] = plus, minus
    for y,z in geo.edges(geo.third):
        positions = [y+step for step in turn[z-y] if y+step in terminal]
        if positions:
            allowed = edge_avoiding(geo.palette(y), geo.palette(z))
            for x in positions:
                available = tuple(a & b for a,b in zip(geo.palette(x).allowed, allowed))
                check(geo, report, "terminal-triangle", terminal[x], (x,y,z), TRIANGLE, available)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--more", type=Path, action="append", default=[])
    parser.add_argument("--case", choices=SCOPES, action="append")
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
    terminal = geo.old_terminals(1 if needed == {"terminal-leaf"} else 0)
    for scope, test in zip(SCOPES, (terminal_center,terminal_leaf,terminal_triangle)):
        if scope in needed:
            print(f"Checking {scope}.", flush=True)
            test(geo, terminal, report)
            print(f"{scope} checked in {perf_counter()-start:.2f}s.", flush=True)
    report.finish(args.output, args.expect_closed, perf_counter()-start)


if __name__ == "__main__":
    main()
