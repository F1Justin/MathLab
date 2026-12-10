"""Test independently retimed even tracks against three unrestricted odd helpers."""

import argparse
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "phase-eleven/three-columns-and-moment-mesh/runner"))
from three_odd import compatible_cells, extension, residual, solve_cells, supercore, support_index


def odd_rosters(spans, radius, caps):
    intervals = sorted(((a+i)/2, (b+i)/2) for a, b in spans for i in (0, 1) if a < b)
    times = sorted({(x+i)/2 for a, b in spans for x in (a, b) for i in (0, 1)})
    unit, cells, _ = compatible_cells(times, list(range(1, caps[2]+1, 2)), radius, *caps[:2])
    rosters = {}
    for options in cells:
        speeds = tuple(sorted(cell.speed for cell in options))
        if speeds not in rosters:
            phases = solve_cells(options, unit, times, intervals, radius)
            if phases is not None:
                rosters[speeds] = sorted(phases)
    return [[[v, str(p % 1)] for v, p in rosters[speeds]] for speeds in sorted(rosters)]


def test_box(n, width, at, work_cap, enumerate_rosters=False):
    radius = Fraction(1, n+1)
    assert 0 <= width <= radius/2
    center = at*radius
    extra_offset = radius/2-width
    ordinary = [(v//2, p) for v, p in supercore(n, "truncated", radius)
                if v not in {8, 32, 96}]
    count = len(ordinary)
    indexed = ordinary + [(n+1, center-extra_offset), (n+1, center+extra_offset)]
    unit, index = support_index(indexed, radius+width, 2, n+1)
    totals = Counter()
    max_caps = (0, 0, 0)
    unresolved = []

    def visit(removed, first, remaining):
        nonlocal max_caps
        spans = [(Fraction(a, unit), Fraction(b, unit)) for a, b in residual(index, removed)]
        helpers, caps, checked = extension(spans, radius, work_cap)
        totals['visited'] += 1
        totals['exact_phase_cells'] += checked
        if caps is not None:
            max_caps = tuple(map(max, zip(max_caps, caps)))
        if helpers is None and caps is not None:
            totals['excluded'] += comb(count-first, remaining)
        elif remaining:
            for i in range(first, count-remaining+1):
                visit(removed | (1 << i), i+1, remaining-1)
        else:
            totals['relaxed' if helpers else 'caps_unproved'] += 1
            speeds = [2*v for i, (v, _) in enumerate(ordinary) if removed & (1 << i)]
            entry = {'removed': speeds, 'caps': caps,
                     'example_helpers': [[v, str(p % 1)] for v, p in helpers or []]}
            if enumerate_rosters and helpers is not None and caps and all(caps):
                entry['odd_rosters'] = odd_rosters(spans, radius, caps)
                assert entry['odd_rosters']
            unresolved.append(entry)

    visit(0, 0, 2)
    assert totals['excluded'] + len(unresolved) == comb(count, 2)
    return {'n': n, 'width': str(width), 'extra_center': str(center),
            'max_caps': max_caps, **totals, 'unresolved': unresolved}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int, choices=[58, 60])
    parser.add_argument('width', type=Fraction)
    parser.add_argument('--phase-index', type=int, action='append')
    parser.add_argument('--work-cap', type=int, default=4000)
    parser.add_argument('--enumerate-rosters', action='store_true')
    args = parser.parse_args()
    for at in args.phase_index if args.phase_index is not None else range(args.n+1):
        assert 0 <= at <= args.n
        print(json.dumps(test_box(args.n, args.width, at, args.work_cap, args.enumerate_rosters)), flush=True)


if __name__ == '__main__':
    main()
