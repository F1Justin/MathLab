"""Decide strict threshold coverage after any two deletions and one addition."""

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import lcm
import json
from pathlib import Path

from multitrack import gaps, load_tracks, residual_for, subsets


def exposures(tracks, radius):
    zero, one = Fraction(0), Fraction(1)
    events = defaultdict(set)
    events[zero], events[one] = set(), set()
    zero_support = []
    for v, phase in tracks:
        phase %= 1
        if min(phase, 1-phase) < radius:
            zero_support.append(v)
        for k in range(v+2):
            a = max(zero, (k-phase-radius)/v)
            b = min(one, (k-phase+radius)/v)
            if a < b:
                events[a].add(v)
                events[b].add(v)
    intervals, points = defaultdict(list), defaultdict(list)
    if len(zero_support) <= 2:
        points[tuple(sorted(zero_support))].append(zero)
    active = set()
    previous = zero
    for moment in sorted(events):
        if previous < moment and len(active) <= 2:
            intervals[tuple(sorted(active))].append((previous, moment))
        ending_or_starting = events[moment]
        if zero < moment < one:
            strict_support = active - ending_or_starting
            if len(strict_support) <= 2:
                points[tuple(sorted(strict_support))].append(moment)
        active.symmetric_difference_update(ending_or_starting)
        previous = moment
    if active:
        raise ArithmeticError("unbalanced exposure sweep")
    return intervals, points


def phase_choice(required, speed, radius):
    lo = hi = None
    for a, b in required:
        width = 2*radius-speed*(b-a)
        if width <= 0:
            return None
        start = (-speed*a-radius) % 1
        if lo is None:
            lo, hi = start, start+width
            continue
        shifted = start + (lo-start).__floor__()
        if shifted+width <= lo:
            shifted += 1
        lo, hi = max(lo, shifted), min(hi, shifted+width)
        if lo >= hi:
            return None
    return (lo+hi)/2 % 1 if lo is not None else Fraction(0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    tracks = load_tracks(args.input)
    n = len(tracks)-1
    if n < 4:
        parser.error("at least five input tracks required")
    radius = Fraction(1, n+1)
    intervals, points = exposures(tracks, radius)
    known = {v for v, _ in tracks}
    checks = largest_cap = attempts = 0
    for removed in combinations(sorted(known), 2):
        used = known - set(removed)
        residual = residual_for(intervals, removed)
        isolated = sorted({t for key in subsets(removed) for t in points.get(key, ())
                           if not any(a <= t <= b for a, b in residual)})
        checks += 1
        if residual:
            required = sorted(residual, key=lambda interval: interval[0]-interval[1])
            a, b = required[0]
            cap = int(2*radius/(b-a))
            largest_cap = max(largest_cap, cap)
            candidate_speeds = range(1, cap+1)
            required.extend((t, t) for t in isolated)
        else:
            required = [(t, t) for t in isolated]
            period = lcm(*(t.denominator for t in isolated))
            candidate_speeds = [period * (max(used) // period + 1)]
        for speed in candidate_speeds:
            if speed in used:
                continue
            attempts += 1
            phase = phase_choice(required, speed, radius)
            if phase is None:
                continue
            output = sorted([(v, p) for v, p in tracks if v in used] + [(speed, phase)])
            margin = radius/2
            while gaps(output, radius-margin):
                margin /= 2
            payload = {"n": n, "radius": str(radius-margin), "removed": list(removed),
                       "replacement": speed, "runners": [[v, str(p)] for v, p in output]}
            args.output.write_text(json.dumps(payload, indent=2) + "\n")
            print(json.dumps({"found": True, "n": n, "radius": str(radius-margin),
                              "removed": removed, "replacement": speed, "cores": checks}), flush=True)
            return
        if checks % 500 == 0:
            print(json.dumps({"n": n, "cores": checks, "speed_cases": attempts,
                              "largest_cap": largest_cap}), flush=True)
    print(json.dumps({"found": False, "n": n, "radius": str(radius), "cores": checks,
                      "speed_cases": attempts, "largest_cap": largest_cap}), flush=True)


if __name__ == "__main__":
    main()
