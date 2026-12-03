"""All ranks and all first heights for one fixed second height.

The finite part checks exact rational enclosures on all positive Jacobi
roots. The infinite part checks Newton coefficients of the cleared mixed
prefixes, using strictly positive Bernstein subdivisions in the squared node.
"""

import argparse
import json
from math import prod
from pathlib import Path
import sys

NINE = Path(__file__).resolve().parents[2] / "phase-nine"
sys.path.insert(0, str(NINE))
if __name__ == "__main__":
    from compute_guard import require_worker
    require_worker()
sys.path.insert(0, str(NINE / "schubert"))

from flint import fmpq, fmpq_poly
from check_finite import HALF_WIDTH, SCALE, candidate, jacobi
from check_height_range import positive


def require(value, message):
    if not value:
        raise ArithmeticError(message)


def cleared_row(n, second):
    x = fmpq_poly([0, 1])
    one = fmpq_poly([1])
    zero = fmpq_poly([])
    y = (x*x - 1) / 4
    b = x*x + y
    alpha = fmpq(2*n + 1, n - 1)
    forward = [one, x]
    reverse = [zero, one]
    for j in range(1, second):
        forward.append(((2*j+3)*x*forward[-1] - j*forward[-2]) / (j+3))
        reverse.append(((2*(n-j)+3)*x*reverse[-1] - (n-j+3)*reverse[-2]) / (n-j))
    den = prod(n-j for j in range(1, second))
    first_allowed = (1, 2, 3, 3)
    drifts = (zero, one, alpha*b, 1+alpha*y)
    masks = [forward, [zero, zero], [zero, zero, zero], [zero, zero, zero]]
    for j in range(2, second+1):
        d1 = forward[j] - x*forward[j-1]
        masks[1].append(d1)
        if j >= 3:
            masks[2].append(forward[j] - b*forward[j-2])
            masks[3].append(d1 - y*forward[j-2])
    totals = [fmpq_poly([]) for _ in range(4)]
    counts = [0] * 4
    rows = {}
    for j in range(1, second+1):
        for idx, mask in enumerate(masks):
            number = second-j
            if j < first_allowed[idx] or number == 0:
                continue
            numerator = number * mask[j] * reverse[j]
            for k in range(j+1, second+1):
                numerator += (mask[k]-mask[j]*forward[k-j]) * reverse[k]
            require(numerator[0] == 0, ("removable quotient", n, second, j, idx))
            totals[idx] += number*drifts[idx] + numerator.right_shift(1)
            counts[idx] += number
        if j < 3:
            continue
        grouped = (totals[0], totals[1], totals[1]+totals[2], totals[3])
        present = (counts[0], counts[1], counts[1]+counts[2], counts[3])
        for group, (value, count) in enumerate(zip(grouped, present)):
            if not count:
                require(not value, ("absent group", second, j, group))
                continue
            polynomial = value * den
            require(all(polynomial[i] == 0 for i in range(1, len(polynomial), 2)),
                    ("node parity", n, second, j, group))
            rows[j, group] = fmpq_poly(polynomial.coeffs()[::2])
    return rows


def horner_range(poly, left, right):
    lo = hi = fmpq(0)
    for coefficient in reversed(poly.coeffs()):
        lo = coefficient + lo * (right if lo < 0 else left)
        hi = coefficient + hi * (left if hi < 0 else right)
    return lo, hi


def centered_range(poly, left, right):
    """Bound poly(midpoint + radius*t) by its constant term and absolute tail."""
    linear = fmpq_poly([(right+left)/2, (right-left)/2])
    shifted = fmpq_poly([])
    for coefficient in reversed(poly.coeffs()):
        shifted = shifted*linear + coefficient
    tail = sum(abs(a) for a in shifted.coeffs()[1:])
    return shifted[0]-tail, shifted[0]+tail


def exact_jacobi_sign(n, numerator, denominator):
    """Sign of A_n(p/q), clearing q^j*(j+2)!/2 in degree j."""
    previous, current = 1, 3*numerator
    denominator_squared = denominator*denominator
    for j in range(1, n):
        previous, current = current, ((2*j+3)*numerator*current
                                      - j*(j+2)*denominator_squared*previous)
    return (current > 0) - (current < 0)


def isolated_brackets(n):
    previous = SCALE
    for k in range(1, n//2+1):
        center = candidate(n,k)
        left, right = center-HALF_WIDTH, center+HALF_WIDTH
        require(0 < left < right < previous, ("root brackets", n, k))
        orientation = (-1)**(k-1)
        require(orientation*jacobi(n,left)[-1] < -4*n
                and orientation*jacobi(n,right)[-1] > 4*n, ("Jacobi endpoints", n, k))
        previous = left
        yield k, left, right, orientation


def resolve_node(poly, n, left, right, orientation):
    denominator = SCALE
    x_left, x_right = fmpq(left, denominator)**2, fmpq(right, denominator)**2
    lower, upper = horner_range(poly, x_left, x_right)
    if lower > 0 or upper < 0:
        return lower, upper, "Horner", 0
    for steps in range(97):
        lower, upper = centered_range(poly, x_left, x_right)
        if lower > 0 or upper < 0:
            return lower, upper, "centered Taylor", steps
        if steps == 96:
            break
        middle = left + right
        denominator *= 2
        sign = orientation * exact_jacobi_sign(n, middle, denominator)
        if sign == 0:
            value = poly(fmpq(middle, denominator)**2)
            return value, value, "exact rational root", steps+1
        if sign < 0:
            left, right = middle, 2*right
        else:
            left, right = 2*left, middle
        x_left, x_right = fmpq(left, denominator)**2, fmpq(right, denominator)**2
    raise ArithmeticError(("undecided after exact Jacobi bisections", n, steps))


def diagnose_node(second, n, index, height, group):
    brackets = list(isolated_brackets(n))
    _, left, right, orientation = brackets[index-1]
    row = cleared_row(n, second)
    require((height, group) in row, ("absent group", second, height, group))
    poly = row[height, group]
    lower, upper, method, steps = resolve_node(poly, n, left, right, orientation)
    sign = 1 if lower > 0 else -1 if upper < 0 else 0
    record = dict(second_height=second, rank=n, root_from_largest=index,
                  first_height=height, group=group, sign=sign, method=method,
                  exact_jacobi_bisections=steps)
    if sign:
        margin = (lower if sign > 0 else -upper)/prod(n-j for j in range(1, second))
        exponent, unit = 0, fmpq(1)
        while unit > margin:
            exponent, unit = exponent-1, unit/2
        while 2*unit <= margin:
            exponent, unit = exponent+1, 2*unit
        record["absolute_quotient_lower_bound_power_of_two"] = exponent
    return record


def certify(second, rank_floor):
    samples = [cleared_row(rank_floor+i, second) for i in range(second)]
    checks = leaves = depth = 0
    for key in samples[0]:
        values = [sample[key] for sample in samples]
        while values:
            p = values[0]
            require(bool(p), ("zero Newton polynomial", second, key, len(values)))
            try:
                count, levels = positive(p.numer())
            except ArithmeticError as exc:
                raise ArithmeticError(("rank Newton sign", second, key, len(values))) from exc
            checks += 1
            leaves += count
            depth = max(depth, levels)
            values = [b-a for a,b in zip(values, values[1:])]
    signs = nodes = centered = max_bisections = 0
    for n in range(second+1, rank_floor):
        row = cleared_row(n, second)
        for k, left, right, orientation in isolated_brackets(n):
            nodes += 1
            for key, poly in row.items():
                lower, upper, method, steps = resolve_node(poly, n, left, right, orientation)
                require(lower > 0, ("certified nonpositive node", n,k,second,key,method,steps))
                centered += method != "Horner"
                max_bisections = max(max_bisections, steps)
                signs += 1
    return dict(second_height=second, first_heights=[3,second],
                low_rank_range=[second+1,rank_floor-1], positive_low_nodes=nodes,
                low_node_signs=signs, all_integer_ranks_from=rank_floor,
                newton_polynomials=checks, bernstein_leaves=leaves,
                maximum_subdivision_depth=depth, centered_signs=centered,
                maximum_exact_jacobi_bisections=max_bisections)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--second", type=int, required=True)
    job = parser.add_mutually_exclusive_group(required=True)
    job.add_argument("--rank-floor", type=int)
    job.add_argument("--node", type=int, nargs=4, metavar=("RANK","INDEX","HEIGHT","GROUP"))
    args = parser.parse_args()
    if args.node:
        n, k, h, g = args.node
        if not (3 <= h <= args.second < n and 1 <= k <= n//2 and 0 <= g <= 3):
            parser.error("require 3 <= HEIGHT <= second < RANK, 1 <= INDEX <= RANK//2, 0 <= GROUP <= 3")
        result = diagnose_node(args.second, n, k, h, g)
    else:
        if not 3 <= args.second < args.rank_floor:
            parser.error("require 3 <= second < rank-floor")
        result = certify(args.second, args.rank_floor)
    print(json.dumps(result, sort_keys=True), flush=True)
