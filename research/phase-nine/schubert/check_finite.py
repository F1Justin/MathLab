"""Enclose every Jacobi node and check every decorated prefix using integers.

Floating point only nominates disjoint rational root brackets. The proof
checks endpoint signs, the exact node count, and interval inequalities for
every height. See finite-certificate.md for the fixed-point error bounds.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse
import json
import math

SCALE = 1 << 100
HALF_WIDTH = SCALE >> 48


def candidate(n, k):
    """k=1 is the largest positive zero. Return a 100-bit dyadic numerator."""
    angle = math.pi * (k + 0.25) / (n + 1.5)
    for _ in range(6):
        x, u = math.cos(angle), math.sin(angle)
        value, derivative = 1.0, 0.0
        for m in range(n):
            damped = m * derivative / (m + 3)
            value, derivative = x * value - u * damped, u * value + x * damped
        change = value / (n * derivative)
        angle += change
        if abs(change) < 1e-16:
            break
    return round(math.cos(angle) * SCALE)


def jacobi(n, x):
    """Integer centers of SCALE*A_0,...,SCALE*A_n. Errors are < 4j."""
    u = math.isqrt(SCALE**2 - x*x)
    values = [SCALE]
    value, derivative = SCALE, 0
    for m in range(n):
        damped = (m * derivative) // (m + 3)
        value, derivative = ((x * value - u * damped) // SCALE,
                             (u * value + x * damped) // SCALE)
        values.append(value)
    return values


def check_node(n, k, previous):
    x = candidate(n, k)
    left, right = x - HALF_WIDTH, x + HALF_WIDTH
    if not (0 < left < right < previous):
        raise ArithmeticError(("bracket ordering", n, k))
    sign = (-1) ** (k-1)
    if not (sign * jacobi(n, left)[-1] < -4*n and
            sign * jacobi(n, right)[-1] > 4*n):
        raise ArithmeticError(("root isolation", n, k))
    values = jacobi(n, x)
    min_u = math.isqrt(SCALE**2 - right**2)
    error = 4*n + (n*HALF_WIDTH*SCALE + min_u - 1) // min_u
    unit_error = error + 3*HALF_WIDTH + 5
    if unit_error * 100 >= SCALE:
        raise ArithmeticError("error estimate too coarse for product lemma")
    R = (x * values[n-1]) // SCALE
    if abs(R) <= unit_error:
        raise ArithmeticError(("zero denominator", n, k))
    sign = 1 if R > 0 else -1
    b = (5*x*x - SCALE**2) // (4*SCALE)
    y = (x*x - SCALE**2) // (4*SCALE)
    alpha_b = ((2*n+1)*b) // (n-1)
    alpha_y = ((2*n+1)*y) // (n-1)
    R_ab = (R * alpha_b) // SCALE
    R_ay = (R * alpha_y) // SCALE
    cut0 = cut1 = cut2 = cut12 = 0
    count = 0
    for j in range(1, n):
        end = values[n-j]
        cut0 += values[j] * end // SCALE
        if j >= 2:
            d1 = values[j] - x * values[j-1] // SCALE
            cut1 += d1 * end // SCALE
        if j < 3:
            continue
        d2 = values[j] - b * values[j-2] // SCALE
        d12 = d1 - y * values[j-2] // SCALE
        cut2 += d2 * end // SCALE
        cut12 += d12 * end // SCALE
        numerators = (cut0, (j-1)*R + cut1,
                      (j-1)*R + (j-2)*R_ab + cut1 + cut2,
                      (j-2)*(R + R_ay) + cut12)
        if min(sign * p for p in numerators) <= 100*j*unit_error:
            raise ArithmeticError(("prefix sign indeterminate", n, k, j))
        count += 4
    return left, count


def run(first, last):
    if first < 4 or last < first:
        raise ValueError("require 4 <= first <= last")
    count = nodes = 0
    for n in range(first, last+1):
        previous = SCALE
        for k in range(1, n//2+1):
            previous, added = check_node(n, k, previous)
            nodes += 1
            count += added
    return {"rank_range": [first, last], "height_range": "3 through n-1",
            "positive_nodes": nodes, "strict_prefix_signs": count,
            "dyadic_bits": 100, "bracket_half_width": "2^-48",
            "arithmetic": "integers after bracket nomination"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, default=4)
    parser.add_argument("--last", type=int, default=256)
    args = parser.parse_args()
    print(json.dumps(run(args.first, args.last), sort_keys=True))
