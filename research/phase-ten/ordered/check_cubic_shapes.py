"""Integer discriminants for cubic Gamma rows throughout a real shape interval."""

import argparse
import json
from math import comb, factorial
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from check_quadratic_shapes import certify_bernstein, require_worker


def make_tables(rank, offset):
    from flint import fmpz_poly

    weights = [fmpz_poly([1])]
    for b in range(rank + 3):
        weights.append(weights[-1] * fmpz_poly([1 + b * offset, b]))
    binomials = [[comb(n, s) for s in range(n + 1)] for n in range(rank + 1)]
    stirling = [1]
    base = [[] for _ in range(4)]
    for n in range(rank + 1):
        for k in range(4):
            # The k distinguished large blocks absorb the first k weight factors.
            poly = fmpz_poly([])
            for b, count in enumerate(stirling):
                if count:
                    poly += weights[k + b] * count
            base[k].append(poly)
        stirling = [0] + [stirling[b - 1] + b * stirling[b]
                          for b in range(1, n + 1)] + [1]
    return binomials, base


def large_partitions(j, rank, binomials):
    counts = [[0] * (rank + 1) for _ in range(4)]
    counts[0][0] = 1
    for k in range(1, 4):
        for n in range(k * j, rank + 1):
            counts[k][n] = sum(binomials[n - 1][s - 1] * counts[k - 1][n - s]
                               for s in range(j, n - (k - 1) * j + 1))
    return counts


def certify_row(n, j, binomials, base, counts):
    from flint import fmpz_poly

    coefficients = [base[0][n]]
    for k in range(1, 4):
        value = fmpz_poly([])
        for m in range(n - k * j + 1):
            value += base[k][m] * (binomials[n][m] * counts[k][n - m])
        coefficients.append(value)
    a, b, c, d = coefficients
    bc, ad = b * c, a * d
    disc = bc ** 2 - 4 * a * c ** 3 - 4 * b ** 3 * d - 27 * ad ** 2 + 18 * ad * bc
    values = [int(v) for v in disc.coeffs()]
    if not values:
        raise ArithmeticError(('zero discriminant', n, j))
    degree = len(values) - 1
    if min(values) > 0:
        return degree, 1, 0
    bernstein = [v * factorial(i) * factorial(degree - i) for i, v in enumerate(values)]
    leaves, depth = certify_bernstein(bernstein)
    return degree, leaves, depth


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offset', type=int, choices=[0, 1], default=1)
    parser.add_argument('--start', type=int, default=2)
    parser.add_argument('--end', type=int, default=39)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    require_worker()
    if not 2 <= args.start <= args.end:
        parser.error('require 2 <= start <= end')
    binomials, base = make_tables(4 * args.end - 1, args.offset)
    rows = []
    for j in range(args.start, args.end + 1):
        counts = large_partitions(j, 4 * j - 1, binomials)
        for n in range(3 * j, 4 * j):
            degree, leaves, depth = certify_row(n, j, binomials, base, counts)
            rows.append(dict(n=n, j=j, degree=degree, leaves=leaves, depth=depth))
    report = dict(reciprocal_shape_from=args.offset, rows=len(rows),
                  maximum_subdivision_depth=max(r['depth'] for r in rows),
                  maximum_discriminant_degree=max(r['degree'] for r in rows), results=rows)
    output = json.dumps(report, indent=2) + '\n'
    if args.output:
        args.output.write_text(output)
    else:
        print(output, end='')


if __name__ == '__main__':
    main()
