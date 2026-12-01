"""Exact largest-node check in the finite gap cube adjoining the infinite cones."""

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from math import comb, lcm
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from check_dyck_gap_cone import D, MASKS, finite_count_check, fixed_mask_counts, require_worker


def anchor_value(n, d, counts):
    lam = n * (n + 3)
    h, den = d.numerator, d.denominator
    base = 4 * (lam * den - h)
    value = 0
    power = 1
    for coeff in counts:
        value = base * value + coeff * power
        power *= -h
    return value


def rank_multipliers(n):
    counts = [comb(2*p, p) // (p + 1) * comb(n, 2*p) for p in range(n//2 + 1)]
    low, high = Fraction(13), Fraction(15)
    if not anchor_value(n, low, counts) > 0 > anchor_value(n, high, counts):
        raise ArithmeticError(('anchor endpoints', n))
    for _ in range(16):
        mid = (low + high) / 2
        value = anchor_value(n, mid, counts)
        if value > 0:
            low = mid
        elif value < 0:
            high = mid
        else:
            low = high = mid
            break
    lam = n * (n + 3)
    zlow, zhigh = low / (4 * (lam - low)), high / (4 * (lam - high))
    den = lcm(zlow.denominator, zhigh.denominator)
    scale = 60000 * den ** (D - 1)
    weights = [0, 59999 * den ** (D - 1)]
    for p in range(2, D + 1):
        endpoint = zhigh if p % 2 == 0 else zlow
        weights.append(60000 * (-int(endpoint * den)) ** (p-1) * den ** (D-p))
    return scale, weights


def cube_values(table, side, s, zstart, zend):
    first = defaultdict(int)
    for (i, j, k), coef in table.items():
        for x in range(max(0, i - 3 + s), side):
            first[x, j, k] += coef * comb(x + 3 - s, i)
    second = defaultdict(int)
    for (x, j, k), coef in first.items():
        for y in range(j, side):
            second[x, y, k] += coef * comb(y, j)
    width = zend - zstart + 1
    result = [0] * (side * side * width)
    for (x, y, k), coef in second.items():
        offset = (x * side + y) * width - zstart
        for z in range(max(zstart, k - 1), zend + 1):
            result[offset + z] += coef * comb(z + 1, k)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-gap', type=int, default=31)
    parser.add_argument('--z-start', type=int, default=0)
    parser.add_argument('--z-end', type=int)
    parser.add_argument('--mask', choices=[*MASKS, 'all'], default='all')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    require_worker()
    cap = args.max_gap
    zend = cap if args.z_end is None else args.z_end
    if not 0 <= args.z_start <= zend <= cap:
        parser.error('require 0 <= z-start <= z-end <= max-gap')
    side, width = cap + 1, zend - args.z_start + 1
    multipliers = {n: rank_multipliers(n) for n in range(20, 5 + 2 * cap + zend)}
    ranks = [4 + x + y + z for x in range(side) for y in range(side)
             for z in range(args.z_start, zend + 1)]
    reports = []
    for name in (MASKS if args.mask == 'all' else [args.mask]):
        data = [(mask, fixed_mask_counts(mask)) for mask in MASKS[name]]
        finite_count_check(data)
        lower, leading = [0] * len(ranks), [0] * len(ranks)
        for p in range(1, D + 1):
            for mask, tables in data:
                values = cube_values(tables[p], side, max(mask, default=0), args.z_start, zend)
                for i, (n, count) in enumerate(zip(ranks, values)):
                    if n < 20:
                        continue
                    scale, weights = multipliers[n]
                    lower[i] += weights[p] * count
                    if p == 1:
                        leading[i] += scale * count
        present = absent = 0
        worst = None
        for i, n in enumerate(ranks):
            if n < 20:
                continue
            x, rem = divmod(i, side * width)
            y, _ = divmod(rem, width)
            h, k = 3 + x, 3 + x + y
            if not leading[i]:
                if name != 'twelve' or (h,k) != (3,3):
                    raise ArithmeticError(('unexpected absent group', n, h, k, name))
                absent += 1
                continue
            if lower[i] <= 0:
                raise ArithmeticError(('inconclusive lower estimate', n, h, k, name))
            present += 1
            if worst is None or lower[i] * worst[1] < leading[i] * worst[0]:
                worst = (lower[i], leading[i], n, h, k)
        reports.append(dict(mask=name, present=present, absent=absent,
                            minimum_ratio=None if worst is None else str(Fraction(worst[0], worst[1])),
                            minimum_row=None if worst is None else list(worst[2:])))
    out = dict(max_gap=cap, z_range=[args.z_start,zend], minimum_rank=20, depth=D,
               bisections=16, results=reports)
    raw = json.dumps(out, indent=2) + '\n'
    if args.output:
        args.output.write_text(raw)
    else:
        print(raw, end='')


if __name__ == '__main__':
    main()
