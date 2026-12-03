#!/usr/bin/env python3
"""Independent exact small-instance audit of the gamma partition recurrence.

Three separately implemented descriptions are compared coefficient by
coefficient over Fraction:
  (1) enumerate set partitions and weight by (alpha)_b / alpha**b;
  (2) expand sum_b (alpha)_b B_j(z,t)**b / (alpha**b b!);
  (3) use the claimed first-order coefficient recurrence.
No code from the contour certificate is imported. This is a definition and
recurrence audit, not the large-row non-real-rootedness certificate.
"""
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import argparse
import json


def set_partitions(n):
    """Each partition occurs once, blocks ordered by their least label."""
    if n == 0:
        yield ()
        return
    for previous in set_partitions(n-1):
        for i in range(len(previous)):
            yield previous[:i] + (previous[i] + (n,),) + previous[i+1:]
        yield previous + ((n,),)


def activity_moments(alpha, maximum):
    values = [Q(1)]
    for b in range(maximum):
        values.append(values[-1] * (alpha+b)/alpha)
    return values


def enumerate_row(partitions, n, j, alpha):
    moments = activity_moments(alpha, n)
    coefficients = [Q(0)]*(n//j+1)
    for blocks in partitions:
        k = sum(len(block) >= j for block in blocks)
        coefficients[k] += moments[len(blocks)]
    return coefficients


def expand_egf(maximum, j, alpha):
    # B has coefficient 1/r! at z**r t**[r>=j].
    bseries = {(r, int(r >= j)): Q(1, factorial(r))
               for r in range(1, maximum+1)}
    power = {(0, 0): Q(1)}
    moments = activity_moments(alpha, maximum)
    series = {}
    for blocks in range(maximum+1):
        weight = moments[blocks]/factorial(blocks)
        for key, value in power.items():
            series[key] = series.get(key, Q(0)) + weight*value
        next_power = {}
        for (n, k), value in power.items():
            for (r, shift), factor in bseries.items():
                if n+r <= maximum:
                    key = (n+r, k+shift)
                    next_power[key] = next_power.get(key, Q(0)) + value*factor
        power = next_power
    return [[factorial(n)*series.get((n, k), Q(0))
             for k in range(n//j+1)] for n in range(maximum+1)]


def recurrence_rows(maximum, j, alpha):
    rows = [[Q(1)]]
    for n in range(1, maximum+1):
        row = [Q(0)]*(n//j+1)
        for r in range(1, n+1):
            factor = Q(comb(n-1, r-1)) + Q(comb(n-1, r))/alpha
            for k, value in enumerate(rows[n-r]):
                row[k+int(r >= j)] += factor*value
        rows.append(row)
    return rows


def main():
    if not __debug__:
        raise SystemExit('Run without -O; exact equality assertions are required.')
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    maximum = 8
    alphas = [Q(1), Q(2), Q(3, 2)]
    partitions = [list(set_partitions(n)) for n in range(maximum+1)]
    # Independent known small Bell numbers also audit enumeration cardinality.
    counts = [len(p) for p in partitions]
    assert counts == [1, 1, 2, 5, 15, 52, 203, 877, 4140]
    rows_checked = coefficients_checked = 0
    for j in range(1, 5):
        for alpha in alphas:
            generated = recurrence_rows(maximum, j, alpha)
            expanded = expand_egf(maximum, j, alpha)
            for n in range(maximum+1):
                enumerated = enumerate_row(partitions[n], n, j, alpha)
                assert generated[n] == expanded[n] == enumerated, (n, j, alpha)
                rows_checked += 1
                coefficients_checked += len(enumerated)
    # This row distinguishes ordering all blocks from ordering just large blocks.
    assert recurrence_rows(4, 2, Q(1))[4] == [Q(24), Q(45), Q(6)]
    result = {
        'status': 'passed',
        'arithmetic': 'exact fractions; Python standard library',
        'n_inclusive': [0, maximum],
        'thresholds': [1, 2, 3, 4],
        'alpha_values': ['1', '2', '3/2'],
        'three_way_row_equalities': rows_checked,
        'three_way_coefficient_equalities': coefficients_checked,
        'enumerated_partition_counts': counts,
        'ordered_row_n4_j2': [24, 45, 6],
        'scope': 'definition, EGF and recurrence agreement; not a root certificate',
    }
    text = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
