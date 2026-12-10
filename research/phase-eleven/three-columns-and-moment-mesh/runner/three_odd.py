"""Decide strict extensions of an even core by three odd runners."""

import argparse
from collections import Counter
from fractions import Fraction
import json
from math import ceil, comb, floor, lcm
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[3]
for phase in ("phase-eleven/full-height-columns", "phase-eleven/angular-localization"):
    sys.path.insert(0, str(research / phase / "runner"))

from folded_odd_pair import phase_and_parity, residual, supercore, support_index
from three_open_helpers import compatible_cells, exposures, gaps, solve_cells


def some_pair_covers(probes, radius, middle):
    """Test the two-copy requirement at finitely many folded points."""
    unit = lcm((2*radius).denominator, *(x.denominator for x in probes))
    required = [(int(x*unit), int(x*unit)) for x in probes]
    width = int(2*radius*unit)
    parities = set()
    for speed in range(1, middle+1, 2):
        result = phase_and_parity(required, speed, width, unit)
        if result is None:
            continue
        parity = result[0]
        if parity in parities:
            return True
        parities.add(parity)
    return False


def speed_caps(folded, radius, work_cap):
    positive = [(a, b) for a, b in folded if a < b]
    if not positive:
        return None
    longest = max(b-a for a, b in positive)
    first = floor(6*radius / ((1-6*radius)*longest))
    middle = floor(8*radius / ((1-8*radius)*longest))
    if middle < 3 or first < 1:
        return (0, 0, 0)
    if middle >= work_cap:
        return None
    first = min(first, middle-1)
    delta = min(longest/8, Fraction(1, 64*middle))
    while (fast := ceil(2*radius/delta)-1) <= work_cap:
        probes = sorted({x for a, b in positive if b-a >= 2*delta
                         for x in (a+delta, (a+b)/2, b-delta)})
        assert probes
        if not some_pair_covers(probes, radius+middle*delta, middle):
            return first, middle, fast
        delta /= 2
    return None


def extension(folded, radius, work_cap):
    if not folded:
        return [(1, Fraction(0)), (3, Fraction(0)), (5, Fraction(0))], (0, 0, 0), 0
    caps = speed_caps(folded, radius, work_cap)
    if caps is None or not all(caps):
        return None, caps, 0
    intervals = sorted(((a+i)/2, (b+i)/2) for a, b in folded for i in (0, 1) if a < b)
    times = sorted({(x+i)/2 for a, b in folded for x in (a, b) for i in (0, 1)})
    speeds = list(range(1, caps[2]+1, 2))
    unit, candidates, _ = compatible_cells(times, speeds, radius, *caps[:2])
    checked = 0
    for cells in candidates:
        checked += 1
        helpers = solve_cells(cells, unit, times, intervals, radius)
        if helpers is not None:
            return helpers, caps, checked
    return None, caps, checked


def search(n, multiple_phase, halfwidth, output, work_cap):
    radius = Fraction(1, n+1)
    known = {8, 32, 96}
    parent = [(v, p) for v, p in supercore(n, "truncated", radius) if v not in known]
    deletable = len(parent)
    parent.append((2*(n+1), multiple_phase))
    depth = len(parent)-(n-3)
    assert depth == 2 and len(set(v for v, _ in parent)) == len(parent)
    indexed = parent
    if halfwidth:
        extra, phase = parent[-1]
        indexed = parent[:-1] + [(extra, phase-halfwidth), (extra, phase+halfwidth)]
    unit, index = support_index([(v//2, p) for v, p in indexed], radius, depth, n+1)
    totals = Counter()
    max_caps = [0, 0, 0]
    print(json.dumps({"event": "start", "n": n, "extra_phase": str(multiple_phase),
                      "halfwidth": str(halfwidth), "eligible_rosters": comb(deletable, depth),
                      "work_cap": work_cap}), flush=True)

    def visit(mask, start, remaining):
        spans = [(Fraction(a, unit), Fraction(b, unit)) for a, b in residual(index, mask)]
        helpers, caps, checked = extension(spans, radius, work_cap)
        totals["visited"] += 1
        totals["checked_phase_cells"] += checked
        if caps is None:
            totals["caps_unproved"] += 1
        else:
            max_caps[:] = [max(current, cap) for current, cap in zip(max_caps, caps)]
        if helpers is None and caps is not None:
            totals["excluded_rosters"] += comb(deletable-start, remaining)
            return False
        if remaining:
            return any(visit(mask | (1 << i), i+1, remaining-1)
                       for i in range(start, deletable-remaining+1))
        if helpers is None:
            totals["undecided_rosters"] += 1
            return False
        tracks = [(v, p) for i, (v, p) in enumerate(parent) if not mask & (1 << i)] + helpers
        intervals, points = exposures(tracks, radius)
        assert len(tracks) == len({v for v, _ in tracks}) == n
        if halfwidth and (intervals[()] or points[()]):
            totals["undecided_rosters"] += 1
            totals["relaxed_rosters"] += 1
            return False
        assert not intervals[()] and not points[()]
        margin = radius/2
        while gaps(tracks, radius-margin):
            margin /= 2
        result = {"n": n, "radius": str(radius-margin), "target": str(radius),
                  "extra_phase": str(multiple_phase), "removed": [v for i, (v, _) in enumerate(parent)
                                                                 if mask & (1 << i)],
                  "runners": [[v, str(p % 1)] for v, p in tracks]}
        output.write_text(json.dumps(result, indent=2)+"\n")
        print(json.dumps({"event": "strict-cover", **result}), flush=True)
        return True

    found = visit(0, 0, depth)
    if not found:
        assert totals["excluded_rosters"]+totals["undecided_rosters"] == comb(deletable, depth)
    print(json.dumps({"event": "end", "n": n, "extra_phase": str(multiple_phase),
                      "halfwidth": str(halfwidth), "found": found, "max_caps": max_caps,
                      **totals}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=(58, 60))
    parser.add_argument("output", type=Path)
    parser.add_argument("--extra-phase", type=Fraction, default=Fraction(0))
    parser.add_argument("--extra-halfwidth", type=Fraction, default=Fraction(0))
    parser.add_argument("--work-cap", type=int, default=3000)
    options = parser.parse_args()
    if not 0 <= options.extra_halfwidth < Fraction(1, options.n+1):
        parser.error("use a phase half-width below the target radius")
    search(options.n, options.extra_phase, options.extra_halfwidth, options.output, options.work_cap)


if __name__ == "__main__":
    main()
