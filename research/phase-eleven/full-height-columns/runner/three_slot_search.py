"""Search a third removal around an exposed pair with three free replacement phases."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(research / "phase-eleven/quartic-colouring/runner"))

from multitrack import cut_search, exposed_intervals, residual_for
from verify_cover import gaps, load_tracks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("pair", type=int, nargs=2)
    parser.add_argument("--speed-cap", type=int, default=280)
    parser.add_argument("--cases", type=int, default=None)
    parser.add_argument("--rounds", type=int, default=10)
    args = parser.parse_args()
    roster = load_tracks(args.input)
    n = len(roster)
    target = Fraction(1, n+1)
    radius = target - Fraction(1, 10**9)
    speeds = {v for v, _ in roster}
    if len(set(args.pair)) != 2 or not set(args.pair) <= speeds:
        parser.error("pair must consist of two distinct speeds from the input")
    index = exposed_intervals(roster, radius, 3)
    cases = []
    for v in speeds - set(args.pair):
        removed = tuple(sorted((*args.pair, v)))
        residual = residual_for(index, removed)
        cases.append((sum(b-a for a, b in residual), removed, residual))
    statuses = {}
    completed = 0
    for length, removed, residual in sorted(cases)[:args.cases]:
        survivors = [(v, p) for v, p in roster if v not in removed]
        used = {v for v, _ in survivors}
        eligible = [v for v in range(1, args.speed_cap+1) if v not in used]
        if length > 6*radius:
            replacement, status, rounds, points = None, "measure-obstruction", 0, 0
        else:
            replacement, status, rounds, points = cut_search(
                residual, radius, eligible, 3, args.rounds
            )
        completed += 1
        result = {"n": n, "removed": list(removed), "status": status, "rounds": rounds,
                  "point_count": points, "positive_residual_intervals": len(residual)}
        if replacement is not None:
            used.update(v for v, _ in replacement)
            extra = [(v, Fraction(0)) for v in eligible if v not in used]
            tracks = survivors + [*replacement, *extra[:3-len(replacement)]]
            if len(tracks) != n or gaps(tracks, radius):
                raise ArithmeticError("independent rational merge failed")
            result.update(radius=str(radius), runners=[[v, str(p)] for v, p in tracks])
            args.output.write_text(json.dumps(result, indent=2) + "\n")
            print(json.dumps(result), flush=True)
            return
        statuses[status] = statuses.get(status, 0) + 1
        print(json.dumps(result), flush=True)
    print(json.dumps({"n": n, "radius": str(radius), "speed_cap": args.speed_cap,
                      "completed_cases": completed, "statuses": statuses}), flush=True)


if __name__ == "__main__":
    main()
