"""Search phase boxes and joint speed substitutions with integer difference logic."""

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
import json
from math import ceil, floor, lcm
from pathlib import Path
import sys
from time import monotonic

import z3

research = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(research / "phase-eleven/runner"))
sys.path.insert(0, str(research / "phase-eleven/wide-board-interlacing/runner"))
from change_speed import phase_regions, suggest
from verify_cover import gaps, load_tracks


@dataclass(frozen=True)
class Arc:
    option: int
    left: int
    right: int


def at_most(solver, choices, limit, label):
    if limit >= len(choices):
        return
    if limit < 0:
        solver.add(z3.BoolVal(False))
        return
    if limit == 0:
        solver.add(*(z3.Not(choice) for choice in choices))
        return
    previous = [z3.BoolVal(True)] + [z3.BoolVal(False)] * (limit+1)
    for i, choice in enumerate(choices):
        current = [z3.BoolVal(True)]
        for count in range(1, limit+2):
            entry = z3.Bool(f"{label}_{i}_{count}")
            solver.add(entry == z3.Or(previous[count],
                                     z3.And(choice, previous[count-1])))
            current.append(entry)
        previous = current
    solver.add(z3.Not(previous[-1]))


class Cover:
    def __init__(self, menus, radius, width, max_changes, min_changes, grid,
                 option_widths=None):
        self.menus = menus
        self.tracks = [track for menu in menus for track in menu]
        if option_widths is None:
            option_widths = [width] * len(self.tracks)
        assert len(option_widths) == len(self.tracks)
        self.period = grid or lcm(radius.denominator, width.denominator,
                                 *(w.denominator for w in option_widths),
                                 *(p.denominator for _, p in self.tracks)) * lcm(
            *(v for v, _ in self.tracks)
        )
        self.arcs = []
        self.bounds = []
        self.bins = defaultdict(list)
        self.bucket = max(1, self.period // 4096)
        self.enabled = [z3.Bool(f"selected_{i}") for i in range(len(self.tracks))]
        self.delay = [z3.Int(f"delay_{i}") for i in range(len(self.tracks))]
        self.solver = z3.SolverFor("QF_IDL")
        self.solver.set(random_seed=7)
        self.points_added = set()
        self.ends_added = set()
        self.checks = []
        index = 0
        changed = []
        for menu in menus:
            group = self.enabled[index:index+len(menu)]
            self.solver.add(z3.Or(*group))
            for a, b in combinations(group, 2):
                self.solver.add(z3.Or(z3.Not(a), z3.Not(b)))
            if len(group) > 1:
                changed.append(z3.Not(group[0]))
            index += len(menu)
        if min_changes == 1:
            self.solver.add(z3.Or(*changed))
        elif min_changes:
            at_most(self.solver, [z3.Not(c) for c in changed],
                    len(changed)-min_changes, "unchanged")
        at_most(self.solver, changed, max_changes, "changed")
        duplicate_speeds = defaultdict(list)
        for i, ((speed, phase), width) in enumerate(zip(self.tracks,option_widths)):
            duplicate_speeds[speed].append(self.enabled[i])
            delta = floor(width * self.period / speed)
            self.bounds.append(delta)
            self.solver.add(self.delay[i] >= -delta, self.delay[i] <= delta)
            for k in range(ceil(phase-radius-width), floor(phase+speed+radius+width)+1):
                left = ceil((k - phase - radius) * self.period / speed)
                right = floor((k - phase + radius) * self.period / speed)
                if left > right or right+delta < 0 or left-delta > self.period:
                    continue
                arc = Arc(i, left, right)
                self.arcs.append(arc)
                for bucket in self.buckets(left-delta, right+delta):
                    self.bins[bucket].append(arc)
        for group in duplicate_speeds.values():
            for a, b in combinations(group, 2):
                self.solver.add(z3.Or(z3.Not(a), z3.Not(b)))

    def buckets(self, lo, hi):
        return range(max(0, lo)//self.bucket, min(hi, self.period)//self.bucket+1)

    def covering(self, lo, hi):
        return sorted({arc for bucket in self.buckets(lo, hi) for arc in self.bins[bucket]},
                      key=lambda a: (a.option, a.left, a.right))

    def point(self, twice_point):
        if twice_point in self.points_added:
            return
        lo, hi = twice_point//2, (twice_point+1)//2
        choices = []
        for arc in self.covering(lo, hi):
            bound = self.bounds[arc.option]
            first, last = lo-arc.left, hi-arc.right
            if max(-bound, last) > min(bound, first):
                continue
            choices.append(z3.And(self.enabled[arc.option],
                                  self.delay[arc.option] >= last,
                                  self.delay[arc.option] <= first))
        self.solver.add(z3.Or(*choices))
        self.points_added.add(twice_point)
        self.checks.append(["point", twice_point])

    def continuation(self, arc):
        if arc in self.ends_added:
            return
        i, end = arc.option, arc.right
        bound = self.bounds[i]
        earliest = max(0, end-bound)
        latest = min(self.period-1, end+bound)
        choices = []
        for successor in self.covering(earliest, latest):
            j = successor.option
            if i == j or successor.left-self.bounds[j] > latest:
                continue
            if successor.right+self.bounds[j] <= earliest:
                continue
            first, last = end-successor.left, end-successor.right+1
            choices.append(z3.And(self.enabled[j],
                                  self.delay[j]-self.delay[i] <= first,
                                  self.delay[j]-self.delay[i] >= last))
        self.solver.add(z3.Implies(z3.And(self.enabled[i], end+self.delay[i] >= 0,
                                         end+self.delay[i] < self.period),
                                   z3.Or(*choices)))
        self.ends_added.add(arc)
        self.checks.append(["continue", i, arc.left, arc.right])

    def audit(self, enabled, delays):
        intervals = sorted(
            (arc.left+delays[arc.option], arc.right+delays[arc.option], index)
            for index, arc in enumerate(self.arcs) if enabled[arc.option]
        )
        end, last = 0, None
        holes = []
        for lo, hi, index in intervals:
            if hi < 0:
                continue
            if lo > end:
                holes.append((end, min(lo, self.period), last))
            if lo >= self.period:
                return holes
            if hi >= end:
                end, last = hi, self.arcs[index]
            if end >= self.period:
                return holes
        holes.append((end, self.period, last))
        return holes

    def solve(self, seconds, initial_points, round_limit):
        for k in range(initial_points+1):
            self.point(2*self.period*k//initial_points)
        stop = monotonic()+seconds
        best = None
        for round_number in range(round_limit):
            milliseconds = int(1000*(stop-monotonic()))
            if milliseconds <= 0:
                break
            self.solver.set(timeout=milliseconds)
            result = self.solver.check()
            if result != z3.sat:
                status = "UNSAT" if result == z3.unsat else "UNKNOWN"
                reason = "" if result == z3.unsat else self.solver.reason_unknown()
                print(status, f"round={round_number}", reason, flush=True)
                return status, round_number, None
            model = self.solver.model()
            selected = [z3.is_true(model.eval(v, model_completion=True)) for v in self.enabled]
            offsets = [model.eval(v, model_completion=True).as_long() for v in self.delay]
            holes = self.audit(selected, offsets)
            score = (max((b-a for a,b,_ in holes), default=0), len(holes))
            if best is None or score < best or round_number % 30 == 0:
                print("MODEL", round_number, float(Fraction(score[0], self.period)),
                      score[1], len(self.ends_added), flush=True)
            best = score if best is None else min(score, best)
            if not holes:
                tracks = [(v, (p-Fraction(v*delay,self.period)) % 1)
                          for (v,p), delay, keep in zip(self.tracks, offsets, selected) if keep]
                return "SAT", round_number, tracks
            for a,b,owner in sorted(holes,key=lambda gap: gap[0]-gap[1])[:40]:
                self.point(a+b)
                if owner is not None:
                    self.continuation(owner)
        print("INCOMPLETE", len(self.points_added), len(self.ends_added), flush=True)
        return "INCOMPLETE", None, None

    def replay_checks(self, checks):
        arcs = set(self.arcs)
        for name, *data in checks:
            if name == "point":
                twice_point, = data
                assert 0 <= twice_point <= 2*self.period
                self.point(twice_point)
            elif name == "continue":
                arc = Arc(*data)
                assert arc in arcs
                self.continuation(arc)
            else:
                raise ValueError(f"Unknown check {name}")

    def write_smt2(self, path):
        path.write_text("(set-logic QF_IDL)\n"+self.solver.to_smt2())


def make_menus(base, alternates, radius, width, suggestions):
    normalized = [(v,p % 1) for v,p in base]
    menus = {v: [(v,p)] for v,p in normalized}
    if suggestions:
        for ratio in (Fraction(1,10), Fraction(3,10)):
            picks, _, _ = suggest(normalized, radius, radius*ratio,
                                  2*max(menus), suggestions)
            for _,old,speed,phase,_ in picks:
                item = (speed,phase)
                if item not in menus[old]:
                    menus[old].append(item)
    for alternate in alternates:
        alternative = {v:p % 1 for v,p in load_tracks(alternate)}
        new = set(alternative) - set(menus)
        for dropped in sorted(set(menus) - set(alternative)):
            for v in sorted(new):
                item = (v,alternative[v])
                if item not in menus[dropped]:
                    menus[dropped].append(item)
        for v in sorted(set(menus) & set(alternative)):
            p, q = menus[v][0][1], alternative[v]
            difference = (p-q) % 1
            if min(difference,1-difference) > width and (v,q) not in menus[v]:
                menus[v].append((v,q))
    return list(menus.values())


def surgery_menus(base, radius, width):
    """All unrestricted replacements for each slot with a bounded speed."""
    menus, widths, caps, unbounded = [], [], {}, []
    for i, (removed, phase) in enumerate(base):
        remaining = base[:i]+base[i+1:]
        used = {v for v,_ in remaining}
        holes = sorted(gaps(remaining, radius+width), key=lambda gap: gap[0]-gap[1])
        menu = [(removed, phase % 1)]
        menus.append(menu)
        widths.append(width)
        if not holes:
            unbounded.append(removed)
            continue
        cap = floor(2*radius/(holes[0][1]-holes[0][0]))
        caps[removed] = cap
        for speed in range(1, cap+1):
            if speed in used:
                continue
            for left,right in phase_regions(holes,speed,radius):
                menu.append((speed, (left+right)/2 % 1))
                widths.append((right-left)/2)
    return menus, widths, caps, unbounded


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seed", type=Path)
    parser.add_argument("output", type=Path, nargs="?")
    parser.add_argument("--alternate", action="append", default=[], type=Path)
    parser.add_argument("--width", type=Fraction, default=Fraction(1,2))
    parser.add_argument("--margin", type=Fraction, default=Fraction(1,10**10))
    parser.add_argument("--suggest", type=int, default=0)
    parser.add_argument("--max-changes", type=int, default=0)
    parser.add_argument("--min-changes", type=int, default=0)
    parser.add_argument("--grid", type=int, default=0)
    parser.add_argument("--seconds", type=float, default=40)
    parser.add_argument("--points", type=int, default=512)
    parser.add_argument("--rounds", type=int, default=500)
    parser.add_argument("--receipt", type=Path)
    parser.add_argument("--smt2", type=Path)
    parser.add_argument("--replay", action="store_true")
    parser.add_argument("--one-track-surgery", action="store_true",
                        help="include all speeds and phases in each bounded replacement slot")
    args = parser.parse_args()
    if args.replay:
        receipt = json.loads(args.seed.read_text())
        assert receipt["schema"] == 1
        menus = [[(v,Fraction(p)) for v,p in menu] for menu in receipt["menus"]]
        widths = receipt.get("option_widths")
        search = Cover(menus, Fraction(receipt["radius"]), Fraction(receipt["width"]),
                       receipt["maximum_changes"], receipt["minimum_changes"], receipt["grid"],
                       None if widths is None else list(map(Fraction,widths)))
        assert search.period == receipt["time_scale"]
        search.replay_checks(receipt["checks"])
        assert len(search.checks) == len(receipt["checks"])
        if args.smt2:
            search.write_smt2(args.smt2)
        search.solver.set(timeout=int(1000*args.seconds))
        result = str(search.solver.check()).upper()
        print("REPLAY", args.seed.name, result, len(search.checks), flush=True)
        if receipt["status"] == "UNSAT" and result != "UNSAT":
            raise SystemExit(1)
        return
    if args.output is None:
        parser.error("A path to save a covering configuration is required in search mode.")
    base = load_tracks(args.seed)
    threshold = Fraction(1,len(base)+1)
    radius = threshold-args.margin
    assert 0 < radius <= threshold and args.width >= 0 and args.points > 0
    assert 0 <= args.min_changes <= args.max_changes
    width = args.width*radius
    widths = None
    scope = {}
    if args.one_track_surgery:
        if args.alternate or args.suggest or args.grid or radius+width >= Fraction(1,2):
            parser.error("Surgery mode uses one unrestricted replacement and exact survivor boxes.")
        args.max_changes = args.min_changes = 1
        menus, widths, caps, unbounded = surgery_menus(base,radius,width)
        scope = {"surgery_caps": caps, "surgery_unbounded_slots": unbounded}
        print("SURGERY", len(caps), "bounded slots, largest cap", max(caps.values(),default=0),
              "unbounded slots", unbounded, flush=True)
    else:
        menus = make_menus(base, args.alternate, radius, width, args.suggest)
    search = Cover(menus, radius, width, args.max_changes, args.min_changes, args.grid, widths)
    print("SEARCH", args.seed.name, str(radius), str(args.width), args.max_changes,
          args.min_changes, len(search.tracks), len(search.arcs),
          "grid" if args.grid else "exact boxes", flush=True)
    status, rounds, solution = search.solve(args.seconds, args.points, args.rounds)
    if args.receipt:
        receipt = {"schema": 1, "source": args.seed.name, "radius": str(radius),
                   "width": str(width), "minimum_changes": args.min_changes,
                   "maximum_changes": args.max_changes, "grid": args.grid,
                   "time_scale": search.period, "status": status, "round": rounds,
                   "menus": [[(v,str(p)) for v,p in menu] for menu in menus],
                   "checks": search.checks, "z3_version": z3.get_version_string(), **scope}
        if widths is not None:
            receipt["option_widths"] = list(map(str,widths))
        args.receipt.write_text(json.dumps(receipt, separators=(",", ":"))+"\n")
    if args.smt2:
        search.write_smt2(args.smt2)
    if solution is None:
        return
    assert len(solution)==len(base)==len({v for v,_ in solution})
    assert not gaps(solution,radius)
    args.output.write_text("".join(f"{v} {p}\n" for v,p in solution))
    print("STRICT_COVER" if radius < threshold else "THRESHOLD_COVER",
          args.output, radius, flush=True)


if __name__ == "__main__":
    main()
