"""Fixed-degree exact Newton/Bernstein tests for arbitrary double heights at the largest node."""

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from math import comb, factorial, isqrt, lcm
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'phase-nine'))
from compute_guard import require_worker


D = 8
MASKS = {'empty': [()], 'one': [(1,)], 'two': [(1,), (2,)], 'twelve': [(1, 2)]}


def step(states, band, fixed_mark=False, depth=D):
    result = defaultdict(int)
    for (up, down, cuts), count in states.items():
        for du, dd in ((0, 0), (1, 0), (0, 1)):
            u, v = up + du, down + dd
            if u > depth or v > u or (fixed_mark and u == v):
                continue
            if band == 'short' or du + dd:
                result[u, v, cuts] += count
            if u > v and ((cuts == 0 and band == 'first') or
                          (cuts == 1 and band in ('first', 'second'))):
                result[u, v, cuts + 1] += count
    return result


def occupied_levels(states, band, depth):
    length = 0
    while states:
        yield length, states
        states = step(states, band, depth=depth)
        length += 1


def fixed_mask_counts(mask, depth=D):
    tables = [defaultdict(int) for _ in range(depth + 1)]
    states = {(0, 0, 0): 1}
    for time in range(1, max(mask, default=0) + 1):
        states = step(states, 'short', time in mask, depth)
    for i, first in occupied_levels(states, 'first', depth):
        for j, second in occupied_levels(first, 'second', depth):
            for (up, down, cuts), count in second.items():
                if cuts != 2:
                    continue
                for p in range(max(1, up), depth + 1):
                    k = 2 * p - up - down
                    add_up = p - up
                    # Reverse the final k moves. The ballot path runs from zero to up-down.
                    ballot = comb(k, add_up) - (comb(k, add_up - 1) if add_up else 0)
                    tables[p][i, j, k] += count * ballot
    return tables


def shift_table(table, offsets):
    current = table
    for axis, offset in enumerate(offsets):
        new = defaultdict(int)
        for degrees, value in current.items():
            d = degrees[axis]
            for consumed in range(min(d, offset) + 1):
                entry = list(degrees)
                entry[axis] -= consumed
                new[tuple(entry)] += comb(offset, consumed) * value
        current = new
    return current


def finite_count_check(mask_tables):
    depth = len(mask_tables[0][1]) - 1
    for n, h, k in ((8, 3, 3), (9, 4, 7)):
        direct = [0] * (depth + 1)
        formula = [0] * (depth + 1)
        for mask, tables in mask_tables:
            s = max(mask, default=0)
            for j in range(s + 1, h + 1):
                for last in range(j + 1, k + 1):
                    marks = {*mask, j, last}
                    states = {(0, 0): 1}
                    for time in range(1, n + 1):
                        new = defaultdict(int)
                        for (height, pairs), count in states.items():
                            for move in (-1, 0, 1):
                                end = height + move
                                if end < 0 or (time in marks and end == 0):
                                    continue
                                new[end, pairs + (move == 1)] += count
                        states = new
                    for p in range(1, depth + 1):
                        direct[p] += states.get((0, p), 0)
            for p in range(1, depth + 1):
                formula[p] += sum(val * comb(h-s, i) * comb(k-h, j) * comb(n-k, last)
                                  for (i,j,last),val in tables[p].items())
        if direct != formula:
            raise ArithmeticError(('Dyck counts disagree', n, h, k, direct, formula))


def multiply_rank(table, floor):
    result = defaultdict(int)
    for key, coeff in table.items():
        result[key] += (floor + sum(key)) * coeff
        for axis, degree in enumerate(key):
            dest = key[:axis] + (degree + 1,) + key[axis+1:]
            result[dest] += (degree + 1) * coeff
    return result


def spectral_bound(floor, endpoint, positive, depth=D):
    # At d=endpoint the odd truncation lies below A_n/r^n and the even one above it.
    order = depth - (depth % 2 == 0) if positive else depth + (depth % 2)
    sign = 1 if positive else -1
    h, den = endpoint.numerator, endpoint.denominator
    values = []
    for n in range(floor, floor + 2 * order + 1):
        base = 4 * (den * n * (n + 3) - h)
        value = sum((-h) ** p * comb(2*p, p) // (p + 1) * comb(n, 2*p) * base ** (order-p)
                    for p in range(order + 1))
        values.append(sign * value)
    coefficients = []
    while values:
        coefficients.append(values[0])
        values = [b-a for a, b in zip(values, values[1:])]
    return coefficients[0] > 0 and min(coefficients) >= 0


def bernstein_matrix(lower, upper, depth=D):
    den = lcm(lower.denominator, upper.denominator)
    lo, hi = int(lower * den), int(upper * den)
    degree = depth - 1
    return [[den ** (degree-l) * sum(comb(l,a) * lo ** (l-a) * hi ** a * comb(degree-l, b-a)
                                      for a in range(max(0,b-degree+l), min(l,b)+1))
             for l in range(degree + 1)] for b in range(degree + 1)]


def pi_bounds(index):
    def atan_bounds(q):
        target = Fraction(1, 10000 * index * index)
        partial = Fraction(0)
        k = 0
        while True:
            increment = Fraction((-1)**k, (2*k+1) * q**(2*k+1))
            after = partial + increment
            if abs(increment) < target:
                return min(partial, after), max(partial, after)
            partial = after
            k += 1
    a,b = atan_bounds(5)
    c,d = atan_bounds(239)
    return 16*a - 4*d, 16*b - 4*c


def relative_tail(bound, depth):
    first = depth + 1
    ratio = Fraction(2*(2*first+1), (first+2)*(2*first)*(2*first-1)) * bound
    if ratio >= 1:
        return None
    term = Fraction(comb(2*first, first)//(first+1), factorial(2*first-2)) * bound**(first-1)
    return term / (1-ratio)


def rank_elevate(low, threshold):
    if threshold <= 0 or not low:
        return 0
    limit = min(threshold, max(map(sum, low))+1)
    scale = 1
    for degree in range(limit):
        scale *= threshold - degree
    values = {key: [scale * val for val in col] for key,col in low.items()}
    levels = defaultdict(list)
    for key in values:
        levels[sum(key)].append(key)
    for degree in range(limit):
        for key in levels[degree]:
            col = values[key]
            for b, coeff in enumerate(col):
                if coeff >= 0:
                    continue
                share, remainder = divmod(coeff, threshold - degree)
                if remainder:
                    raise ArithmeticError(('rank-elevation denominator', key, b))
                col[b] = 0
                for axis, entry in enumerate(key):
                    dest = key[:axis] + (entry+1,) + key[axis+1:]
                    if dest not in values:
                        values[dest] = [0] * len(col)
                        levels[degree+1].append(dest)
                    values[dest][b] += (entry+1)*share
    return sum(min(col) < 0 for col in values.values())


def sign_cone(mask_tables, floors, matrix, orientation=1, actual_floor=20):
    # H=3+x, K=H+y, n=K+1+z. Translate x,y,z by nonnegative floors.
    n0 = 4 + sum(floors)
    depth = len(matrix)
    counts = [defaultdict(int) for _ in range(depth + 1)]
    for mask, tables in mask_tables:
        offsets = (3 + floors[0] - max(mask, default=0), *floors[1:-1], 1 + floors[-1])
        for p in range(1, depth + 1):
            for key, val in shift_table(tables[p], offsets).items():
                counts[p][key] += val
    coefficients = []
    for l in range(depth):
        term = defaultdict(int)
        for p in range(1, l + 2):
            weight = orientation * 60000 - int(p == 1)
            multiplier = weight * 4 ** (depth-p) * comb(depth-p, l-p+1)
            for key, val in counts[p].items():
                term[key] += val * multiplier
        for _ in range(depth-1-l):
            term = multiply_rank(multiply_rank(term, n0), n0 + 3)
        coefficients.append(term)
    keys = set().union(*(v.keys() for v in coefficients))
    failing, examples, least = 0, [], None
    supports = set()
    threshold = max(0, actual_floor - n0)
    low, high_failing = {}, 0
    for key in sorted(keys):
        column = [((-1)**l)*v.get(key, 0) for l, v in enumerate(coefficients)]
        values = [sum(a*b for a,b in zip(line,column)) for line in matrix]
        if threshold > 0 and sum(key) <= threshold:
            low[key] = values
        if min(values) < 0:
            failing += 1
            if threshold == 0 or sum(key) > threshold:
                high_failing += 1
            scale = abs(column[0]*matrix[0][0])
            ratio = min(Fraction(v, scale * comb(depth-1, i)) for i,v in enumerate(values)) if scale else None
            if len(examples) < 4:
                examples.append(dict(newton=key, negative_bernstein=[i for i,v in enumerate(values) if v < 0]))
            if ratio is not None and (least is None or ratio < least[0]):
                least = (ratio, key)
        if min(values) > 0:
            supports.add(key)
    after_elevation = high_failing + (rank_elevate(low, threshold) if failing and threshold else 0)
    origin = (0,) * len(floors)
    return dict(floors=floors, rank_floor=n0, coefficients=len(keys), failing=failing,
                rank_elevation_threshold=threshold, failing_after_rank_elevation=after_elevation,
                strict_origin=origin in supports, strict_x=((1,) + origin[1:]) in supports,
                strict_y=((0,1) + origin[2:]) in supports, examples=examples,
                worst_ratio=None if least is None else float(least[0]),
                worst_newton=None if least is None else least[1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mask', choices=[*MASKS, 'all'], default='all')
    parser.add_argument('--axis', choices=['x','y','z','all'], default='all')
    parser.add_argument('--large-gap', type=int, default=32)
    parser.add_argument('--node', type=int, default=1)
    parser.add_argument('--rank-floor', type=int, default=20)
    parser.add_argument('--depth', type=int, help='override the certified tail cutoff')
    parser.add_argument('--spectral-only', action='store_true', help='check the two anchor signs and stop')
    parser.add_argument('--d-lower', type=Fraction, default=Fraction(14))
    parser.add_argument('--d-upper', type=Fraction, default=Fraction(15))
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    require_worker()
    if args.node < 1 or args.large_gap < 0 or args.rank_floor < 1 or not 0 < args.d_lower < args.d_upper:
        parser.error('need positive index and spectral endpoints, a nonnegative gap, and a positive rank floor')
    orientation = (-1)**(args.node-1)
    floor = max(20, args.rank_floor, 4 + args.large_gap)
    if args.node <= 2:
        low_allowed, high_allowed = (0,15) if args.node == 1 else (30,60)
        if not low_allowed < args.d_lower < args.d_upper <= high_allowed:
            parser.error(f'need {low_allowed} < lower < upper <= {high_allowed}')
        bound = Fraction(high_allowed, 4)
    else:
        neighbor_windows = {3: (Fraction(197,4),154), 4:(104,219), 5:(178,283)}
        if args.node in neighbor_windows:
            # Independently certified for every n>=20 in finite-edge-brackets.md.
            earlier, later = neighbor_windows[args.node]
        else:
            # The disjoint d brackets apply to indices i-1 through i+1.
            floor = max(floor, 1 + isqrt(16*(args.node+1)**3-1))
            pi_lo, pi_hi = pi_bounds(args.node)
            earlier = (pi_hi * (args.node - Fraction(1, 2)))**2
            later = (pi_lo * (args.node + Fraction(3, 4)))**2
        if not earlier < args.d_lower < args.d_upper < later:
            parser.error('proposed spectral interval overlaps the guaranteed neighboring-node intervals')
        # The minimum of 1+3/n-d/n^2 on [floor,infinity) is at one of its ends.
        denominator = min(Fraction(1), 1+Fraction(3,floor)-args.d_upper/floor**2)
        if denominator <= 0:
            parser.error('spectral bound is outside the rank domain')
        bound = args.d_upper / (4*denominator)
    depth = args.depth if args.depth is not None else {1:8,2:13}.get(args.node, 1)
    if depth < 1:
        parser.error('depth must be positive')
    while True:
        tail_bound = relative_tail(bound, depth)
        if tail_bound is not None and tail_bound < Fraction(1, 60000):
            break
        if args.depth is not None:
            parser.error('requested cutoff has insufficient certified tail precision')
        depth += 1
    bracket = [spectral_bound(floor, args.d_lower, orientation == 1, depth),
               spectral_bound(floor, args.d_upper, orientation == -1, depth)]
    out = dict(depth=depth, node=args.node, rank_floor=floor, bound_n_squared_z=str(bound),
               relative_tail_upper=str(tail_bound), large_gap=args.large_gap,
               d_interval=[str(args.d_lower), str(args.d_upper)], jacobi_interval_tests=bracket)
    if args.spectral_only:
        raw = json.dumps(out, indent=2) + '\n'
        if args.output:
            args.output.write_text(raw)
        else:
            print(raw, end='')
        return
    matrix = bernstein_matrix(args.d_lower, args.d_upper, depth)
    reports = []
    for name in (MASKS if args.mask == 'all' else [args.mask]):
        data = [(mask, fixed_mask_counts(mask, depth)) for mask in MASKS[name]]
        finite_count_check(data)
        for axis in ('xyz' if args.axis == 'all' else args.axis):
            floors = tuple(args.large_gap if axis == v else 0 for v in 'xyz')
            result = sign_cone(data, floors, matrix, orientation, floor)
            result['mask'] = name
            result['axis'] = axis
            # At H=K=3 the {1,2} mixed group is absent. Positive first x,y
            # differences establish strictness for every other pair in that cone.
            strict = result['strict_origin'] or (name == 'twelve' and (axis == 'z' or args.large_gap == 0) and
                                                  result['strict_x'] and result['strict_y'])
            # A nonnegative lower truncation suffices on every present mask since
            # its first Dyck count is positive and the tail bound is strict.
            result['strict_unshifted_support'] = strict
            result['proved_at_actual_nodes'] = all(bracket) and result['failing_after_rank_elevation'] == 0
            result['actual_rank_floor'] = floor
            reports.append(result)
    out.update(direct_count_controls=[[8,3,3],[9,4,7]], results=reports)
    raw = json.dumps(out, indent=2) + '\n'
    if args.output:
        args.output.write_text(raw)
    else:
        print(raw, end='')


if __name__ == '__main__':
    main()
