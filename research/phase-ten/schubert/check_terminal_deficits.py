"""Exact Bernstein signs for fixed terminal deficits at positive column density."""

import argparse
import json
from fractions import Fraction as Q
from math import comb


def numerators(deficit, x, tau):
    # A pair represents f + i*r*sqrt(1-r*r)*g, with x=r*r.
    def add(a, b):
        return a[0] + b[0], a[1] + b[1]

    def scale(c, a):
        return c * a[0], c * a[1]

    def multiply(a, b):
        return (a[0] * b[0] - x * (1 - x) * a[1] * b[1],
                a[0] * b[1] + a[1] * b[0])

    unit, ra, a_squared = (Q(1), Q(0)), (x, Q(1)), (2 * x - 1, Q(2))
    q, e, y = 1 - tau, (1 + tau) / 2, (x - 1) / 4
    one = add(unit, scale(-q, ra))
    twelve = add(one, scale(-q * y, a_squared))
    raw_two = add(add(unit, scale(tau, ra)), scale(-q * (x + y), a_squared))
    masks = [unit, one, add(one, scale(q, raw_two)), twelve]
    endpoint = unit
    previous, current = unit, ra
    for j in range(1, deficit + 1):
        endpoint = add(endpoint, scale(tau, current))
        next_value = add(scale(2 * j + 3, multiply(ra, current)),
                         scale(-j, multiply(a_squared, previous)))
        previous, current = current, scale(Q(1, j + 3), next_value)
    rotated = multiply((x * tau**2 - (1 - x) * e**2, 2 * tau * e), endpoint)
    return [multiply(rotated, mask)[1] for mask in masks]


def bernstein_from_equispaced(values):
    degree = len(values) - 1
    newton, differences = [], values
    while differences:
        newton.append(differences[0])
        differences = [b - a for a, b in zip(differences, differences[1:])]
    powers = [Q(0)] * (degree + 1)
    basis = [Q(1)]
    for k, coefficient in enumerate(newton):
        for i, b in enumerate(basis):
            powers[i] += coefficient * b
        if k < degree:
            updated = [Q(0)] * (len(basis) + 1)
            for i, b in enumerate(basis):
                updated[i] -= b * Q(k, k + 1)
                updated[i + 1] += b * Q(degree, k + 1)
            basis = updated
    return [sum(powers[k] * Q(comb(i, k), comb(degree, k)) for k in range(i + 1))
            for i in range(degree + 1)]


def bisect_curve(coefficients):
    left, right, row = [], [], coefficients
    while row:
        left.append(row[0])
        right.append(row[-1])
        row = [(a + b) / 2 for a, b in zip(row, row[1:])]
    return left, list(reversed(right))


def certify(matrix, tau_starts_at_zero, level, limit, counts):
    corners = [matrix[0][-1], matrix[-1][-1]]
    if not tau_starts_at_zero:
        corners += [matrix[0][0], matrix[-1][0]]
    if min(corners) > 0 and all(min(row) >= 0 for row in matrix):
        counts[0] += 1
        counts[1] = max(counts[1], level)
        return True
    if min(corners) < 0 or level == limit:
        return False
    if level % 2 == 0:
        columns = [bisect_curve(list(column)) for column in zip(*matrix)]
        halves = [list(zip(*(entry[i] for entry in columns))) for i in (0, 1)]
        flags = [tau_starts_at_zero] * 2
    else:
        rows = [bisect_curve(row) for row in matrix]
        halves = [[entry[i] for entry in rows] for i in (0, 1)]
        flags = [tau_starts_at_zero, False]
    return all(certify(half, flag, level + 1, limit, counts)
               for half, flag in zip(halves, flags))


def check(deficit, max_depth):
    dx, dt = deficit + 2, 5
    samples = [[numerators(deficit, Q(i, dx), Q(j, dt)) for j in range(dt + 1)]
               for i in range(dx + 1)]
    results = []
    for group, name in enumerate(('empty', 'one', 'two', 'twelve')):
        rows = [bernstein_from_equispaced([value[group] for value in row]) for row in samples]
        columns = [bernstein_from_equispaced(list(col)) for col in zip(*rows)]
        matrix = list(zip(*columns))
        for x, tau in ((Q(3, 11), Q(4, 9)), (Q(7, 13), Q(8, 19))):
            value = sum(matrix[i][j] * comb(dx, i) * x**i * (1 - x)**(dx - i)
                        * comb(dt, j) * tau**j * (1 - tau)**(dt - j)
                        for i in range(dx + 1) for j in range(dt + 1))
            assert value == numerators(deficit, x, tau)[group]
        counts = [0, 0]
        proved = certify(matrix, True, 0, max_depth, counts)
        results.append({'mask': name, 'proved': proved, 'patches': counts[0],
                        'depth': counts[1], 'raw_minimum': str(min(map(min, matrix)))})
    return {'deficit': deficit, 'degrees': [dx, dt], 'results': results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--deficits', type=int, nargs='+', default=[1])
    parser.add_argument('--max-depth', type=int, default=8)
    args = parser.parse_args()
    if not all(0 <= h <= 32 for h in args.deficits) or not 0 <= args.max_depth <= 14:
        parser.error('choose terminal deficits 0..32 and maximum depth 0..14')
    records = [check(h, args.max_depth) for h in args.deficits]
    print(json.dumps(records, indent=2))
    return 0 if all(g['proved'] for record in records for g in record['results']) else 1


if __name__ == '__main__':
    raise SystemExit(main())
