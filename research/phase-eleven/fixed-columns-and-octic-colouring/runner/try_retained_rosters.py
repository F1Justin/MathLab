"""Solve the original phase constraints on the odd rosters found by the relaxation."""

import argparse
from fractions import Fraction
from pathlib import Path
from math import lcm
import json
import sys

research = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(research / 'phase-eleven/row-cones-and-runner-thresholds/runner'))
from phase_sat import Cover, gaps
from retime_three_odd import supercore


def priority(row, item):
    n = row['n']
    r = Fraction(1, n+1)
    ordinary = [(v, p) for v, p in supercore(n, 'truncated', r)
                if v not in {8, 32, 96, *item['removed']}]
    odd = [(v, Fraction(p)) for v, p in item['example_helpers']]
    extra = (2*(n+1), Fraction(row['extra_center']))
    missed = gaps(ordinary+[extra]+odd, r)
    return sum(b-a for a, b in missed)


def try_case(row, item, seconds, free_extra, receipt):
    n = row['n']
    target = Fraction(1, n+1)
    ordinary = [(v, p) for v, p in supercore(n, 'truncated', target)
                if v not in {8, 32, 96, *item['removed']}]
    odd = sorted(v for v, _ in item['example_helpers'])
    extra = (2*(n+1), Fraction(row['extra_center']))
    tracks = ordinary+[extra]+[(v, Fraction(0)) for v in odd]
    extra_width = Fraction(1, 2) if free_extra else target/2
    widths = [Fraction(row['width'])]*len(ordinary) + [extra_width] + [Fraction(1, 2)]*len(odd)
    assert len(tracks) == len({v for v, _ in tracks}) == n
    phase_lcm = lcm(*(p.denominator for _, p in tracks), *(w.denominator for w in widths))
    speed_lcm = lcm(*(v for v, _ in tracks))
    max_slope = 2*sum(speed_lcm//v for v, _ in tracks)
    radius = target-Fraction(1, target.denominator*phase_lcm*max_slope)
    solver = Cover([[candidate] for candidate in tracks], radius, Fraction(0), 0, 0, 0, widths)
    status, rounds, solution = solver.solve(seconds, 640, 320)
    result = {'event': 'case', 'n': n, 'width': row['width'], 'extra_center': row['extra_center'],
              'removed': item['removed'], 'odd_speeds': odd, 'extra_width': str(extra_width),
              'tested_radius': str(radius),
              'status': status, 'rounds': rounds, 'rule_count': len(solver.checks)}
    if solution:
        assert not gaps(solution, radius)
        result['runners'] = [[v, str(p)] for v, p in solution]
    if receipt is not None and status == 'UNSAT':
        record = {'schema': 1, 'radius': str(radius), 'width': '0', 'grid': 0,
                  'minimum_changes': 0, 'maximum_changes': 0, 'time_scale': solver.period,
                  'menus': [[[v, str(p)]] for v, p in tracks],
                  'option_widths': list(map(str, widths)), 'checks': solver.checks,
                  'status': status, 'case': result}
        receipt.write_text(json.dumps(record, separators=(',', ':'))+'\n')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('cover', type=Path)
    parser.add_argument('--seconds', type=float, default=12)
    parser.add_argument('--cases', type=int, default=16)
    parser.add_argument('--free-extra', action='store_true')
    parser.add_argument('--receipts-dir', type=Path)
    args = parser.parse_args()
    cases = []
    for line in args.input.read_text().splitlines():
        if line.startswith('{'):
            row = json.loads(line)
            for item in row['unresolved']:
                if item['example_helpers']:
                    cases.extend((row, {**item, 'example_helpers': phases})
                                 for phases in item.get('odd_rosters', [item['example_helpers']]))
    # Try each distinct roster first in the box with its smallest measured uncovered length.
    cases.sort(key=lambda case: priority(*case))
    seen = set()
    for row, item in cases:
        center = None if args.free_extra else row['extra_center']
        key = (row['n'], row['width'], tuple(item['removed']), center,
               tuple(sorted(v for v, _ in item['example_helpers'])))
        if key in seen:
            continue
        if len(seen) == args.cases:
            break
        seen.add(key)
        receipt = None if args.receipts_dir is None else args.receipts_dir/f"{row['n']}-{len(seen)}.json"
        result = try_case(row, item, args.seconds, args.free_extra, receipt)
        print(json.dumps(result), flush=True)
        if 'runners' in result:
            args.cover.write_text(json.dumps(result, indent=2)+'\n')
            break


if __name__ == '__main__':
    main()
