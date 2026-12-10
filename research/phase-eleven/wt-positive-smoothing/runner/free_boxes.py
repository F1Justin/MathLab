"""Choose a speed roster and its continuous phases by exact circle coverage."""

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import json
from math import ceil, lcm
from pathlib import Path
import sys

import z3

research = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(research / directory) for directory in (
    "phase-eleven/row-cones-and-runner-thresholds/runner", "phase-eleven/gamma-phase-diagram/runner",
)]
from global_catalog import aligned, load_sources, new_speed_options, put, GRID
from phase_sat import Arc, Cover, at_most, gaps, load_tracks


class FreeCover(Cover):
    def __init__(self, tracks, n, radius, required):
        self.tracks = [(v, p) for v, p, _ in tracks]
        self.period = lcm(*(v for v, _, _ in tracks)) * lcm(
            radius.denominator, *(p.denominator for _, p, _ in tracks),
            *(w.denominator for _, _, w in tracks),
        )
        self.solver = z3.SolverFor("QF_IDL")
        self.solver.set(random_seed=7)
        self.enabled = [z3.Bool(f"selected_{i}") for i in range(len(tracks))]
        self.delay = [z3.Int(f"delay_{i}") for i in range(len(tracks))]
        self.bounds = []
        self.arcs = []
        self.bins = defaultdict(list)
        self.bucket = max(1, self.period // 4096)
        self.points_added = set()
        self.ends_added = set()
        self.checks = []
        groups = defaultdict(list)
        for i, (v, p, w) in enumerate(tracks):
            groups[v].append(self.enabled[i])
            delta = w * self.period / v
            assert delta.denominator == 1
            self.bounds.append(delta.numerator)
            self.solver.add(-delta.numerator <= self.delay[i], self.delay[i] <= delta.numerator)
            for lap in range(ceil(p-radius-w), int(p+v+radius+w)+1):
                left = (lap-p-radius)*self.period/v
                right = (lap-p+radius)*self.period/v
                assert left.denominator == right.denominator == 1
                arc = Arc(i, left.numerator, right.numerator)
                self.arcs.append(arc)
                for bucket in self.buckets(arc.left-delta.numerator, arc.right+delta.numerator):
                    self.bins[bucket].append(arc)

        optional = []
        assert set(required) <= groups.keys()
        for speed, group in groups.items():
            for a, b in combinations(group, 2):
                self.solver.add(z3.Or(z3.Not(a), z3.Not(b)))
            if speed in required:
                self.solver.add(z3.Or(*group))
            else:
                use = z3.Bool(f"uses_speed_{speed}")
                self.solver.add(use == z3.Or(*group))
                optional.append(use)
        at_most(self.solver, optional, n-len(required), "roster_budget")


def critical_radius(n, tracks):
    speeds = {v for v, _, _ in tracks}
    common_speed = lcm(*speeds)
    bound = 2 * sum(common_speed // v for v in speeds)
    denominator = lcm(*(p.denominator for _, p, _ in tracks),
                      *(w.denominator for _, _, w in tracks))
    return Fraction(1, n+1)-Fraction(1, (n+1)*denominator*bound)


def candidates(n, width, seed_count, additions):
    sources = load_sources(n)
    snapshots = research / f"phase-eleven/gamma-phase-diagram/verification/scout-{n}-scouts.json"
    near = [[(v, Fraction(p)) for v,p in row["runners"]]
            for row in json.loads(snapshots.read_text())]
    if n == 58:
        champion = research / "phase-eleven/wide-board-interlacing/verification/best-58-4583.txt"
        near.insert(0, load_tracks(champion))
    if n == 94:
        near.insert(0, load_tracks(research / "phase-eleven/verification/exact-polished-94.json"))
    r = Fraction(1, n+1)
    near = sorted((aligned(seed) for seed in near),
                  key=lambda seed: sum((b-a for a,b in gaps(seed, r)), Fraction(0)))
    chosen = near[:seed_count]
    if len(chosen) < seed_count:
        chosen.extend(sources[:seed_count-len(chosen)])
    probes = {}
    for seed in chosen:
        for a,b in sorted(gaps(seed, r), key=lambda h: h[0]-h[1])[:80]:
            probes[(a+b)/2] = b-a
    centers = defaultdict(set)

    def add(v, p):
        for other in centers[v]:
            d = (p-other+Fraction(1,2)) % 1 - Fraction(1,2)
            if abs(d) <= width/3:
                return
        centers[v].add(p)

    for seed in chosen:
        for v, p in seed:
            add(v, p)
    suggestions = defaultdict(set)
    for v, phases in centers.items():
        for p in phases:
            put(suggestions, v, p)
    new_speed_options(suggestions, probes, max(200, 2*max(centers)), r)
    alternatives = []
    for v in suggestions.keys()-centers.keys():
        opts = sorted((Fraction(p, GRID) for p in suggestions[v]),
                      key=lambda p: (-sum(float(w) for t,w in probes.items()
                                         if abs((v*t+p+Fraction(1,2)) % 1-Fraction(1,2)) < r), p))
        if opts:
            p = opts[0]
            score = sum(float(w) for t,w in probes.items()
                        if abs((v*t+p+Fraction(1,2)) % 1-Fraction(1,2)) < r)
            alternatives.append((score, v, opts[:5]))
    for _, v, opts in sorted(alternatives, reverse=True)[:additions]:
        for p in opts:
            add(v, p)
    return [(v, p, width) for v, phases in sorted(centers.items()) for p in sorted(phases)]


def write(path, value):
    path.write_text(json.dumps(value, separators=(",", ":")) + "\n")


def run(args):
    source = args.replay or args.input
    if source:
        case = json.loads(source.read_text())
        n, required = case["n"], case["required"]
        tracks = [(v, Fraction(p), Fraction(w)) for v,p,w in case["options"]]
    else:
        n, required = args.n, args.required
        tracks = candidates(n, args.width, args.seeds, args.additions)
        case = {"n": n, "required": required,
                "options": [(v, str(p), str(w)) for v,p,w in tracks]}
    radius = critical_radius(n, tracks)
    case["radius"] = str(radius)
    cover = FreeCover(tracks, n, radius, required)
    print(json.dumps({"n": n, "options": len(tracks), "arcs": len(cover.arcs),
                      "speeds": len({v for v,_,_ in tracks}), "required": required,
                      "radius": str(radius)}), flush=True)
    if args.replay:
        cover.replay_checks(case["checks"])
        if args.smt2:
            cover.write_smt2(args.smt2)
        cover.solver.set(timeout=1000*args.seconds)
        status = str(cover.solver.check()).upper()
        print(status, "replay", flush=True)
        assert status == case["status"]
        return
    case["status"], rounds, solution = cover.solve(args.seconds, args.initial_points, 1000)
    case["checks"] = cover.checks
    if args.smt2:
        cover.write_smt2(args.smt2)
    if solution is not None:
        used = {v for v,_ in solution}
        assert len(used) == len(solution) <= n and not gaps(solution, radius)
        for v in range(1, n+1):
            if len(solution) == n:
                break
            if v not in used:
                solution.append((v, Fraction(0)))
        case["runners"] = [(v, str(p)) for v,p in sorted(solution)]
    write(args.output, case)
    print(json.dumps({"n": n, "status": case["status"], "rounds": rounds,
                      "rules": len(cover.checks)}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("output", type=Path)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--input", type=Path)
    source.add_argument("--replay", type=Path)
    parser.add_argument("--smt2", type=Path)
    parser.add_argument("--width", type=Fraction, default=Fraction(1,175))
    parser.add_argument("--additions", type=int, default=8)
    parser.add_argument("--seeds", type=int, default=3)
    parser.add_argument("--required", type=int, nargs="*", default=[])
    parser.add_argument("--initial-points", type=int, default=800)
    parser.add_argument("--seconds", type=int, default=100)
    run(parser.parse_args())
