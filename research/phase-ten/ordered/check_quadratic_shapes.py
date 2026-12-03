"""Prove positivity of the finite quadratic Gamma discriminants on a shape interval."""

import argparse
import json
from math import comb, factorial
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'phase-nine'))
from compute_guard import require_worker


def product(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def partition_counts(threshold):
    rows = [{(0, 0): 1}]
    for n in range(1, 3 * threshold):
        row = {}
        for size in range(1, n + 1):
            multiplicity = comb(n - 1, size - 1)
            for (blocks, large), count in rows[n - size].items():
                key = (blocks + 1, large + (size >= threshold))
                row[key] = row.get(key, 0) + multiplicity * count
        rows.append(row)
    return rows


def discriminant(row, n, offset):
    # An ordered choice of block activity is not counted here. An unordered
    # partition with b blocks has weight product(1+i*(offset+u), i=0,...,b-1).
    weights = [[1]]
    for blocks in range(n):
        weights.append(product(weights[-1], [1 + blocks * offset, blocks]))
    coefficients = [[0] * (n + 1) for _ in range(3)]
    for (blocks, large), count in row.items():
        for i, number in enumerate(weights[blocks]):
            coefficients[large][i] += count * number
    a, b, c = coefficients
    result = [x - 4 * y for x, y in zip(product(b, b), product(a, c))]
    while result and result[-1] == 0:
        result.pop()
    if not result:
        raise ArithmeticError('identically zero discriminant')
    return result


def certify_bernstein(coefficients, depth=0):
    if min(coefficients) > 0:
        return 1, depth
    if min(coefficients[0], coefficients[-1]) <= 0 or depth >= 20:
        raise ArithmeticError(('undecided Bernstein interval', depth))
    degree = len(coefficients) - 1
    left, right = [], []
    work = coefficients
    for i in range(degree + 1):
        scale = 1 << (degree - i)
        left.append(work[0] * scale)
        right.append(work[-1] * scale)
        work = [a + b for a, b in zip(work, work[1:])]
    n_left, d_left = certify_bernstein(left, depth + 1)
    n_right, d_right = certify_bernstein(right[::-1], depth + 1)
    return n_left + n_right, max(d_left, d_right)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offset', choices=[0, 1], type=int, default=1,
                        help='lower endpoint of reciprocal shape')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    require_worker()
    results = []
    for j in range(2, 10):
        rows = partition_counts(j)
        for n in range(2 * j, 3 * j):
            polynomial = discriminant(rows[n], n, args.offset)
            degree = len(polynomial) - 1
            bernstein = [v * factorial(i) * factorial(degree - i)
                         for i, v in enumerate(polynomial)]
            leaves, depth = certify_bernstein(bernstein)
            results.append(dict(n=n, j=j, degree=degree, leaves=leaves, depth=depth))
    report = dict(reciprocal_shape_from=args.offset, rows=len(results),
                  maximum_subdivision_depth=max(x['depth'] for x in results),
                  maximum_discriminant_degree=max(x['degree'] for x in results),
                  results=results)
    serialized = json.dumps(report, indent=2) + '\n'
    if args.output:
        args.output.write_text(serialized)
    else:
        print(serialized, end='')


if __name__ == '__main__':
    main()
