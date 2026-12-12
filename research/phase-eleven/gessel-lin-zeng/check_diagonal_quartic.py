#!/usr/bin/env python3
"""Exact integer checks for the fourth retained column and its induction base."""

from argparse import ArgumentParser
from math import comb

from check_diagonal_turan import levels, remove_endpoint
from verify import add, insertion, scale, sturm_counts, trim, variations

try:
    from gmpy2 import mpz
except ImportError:
    mpz = int


def product(*polynomials):
    result = [1]
    for polynomial in polynomials:
        result = [mpz(c) for c in result]
        p = [mpz(c) for c in polynomial]
        out = [mpz(0)] * (len(result) + len(p) - 1)
        for i, x in enumerate(result):
            for j, y in enumerate(p):
                out[i + j] += x * y
        result = out
    return trim(result)


def linear(*pairs):
    result = []
    for factor, p in pairs:
        result = add(result, scale(p, factor))
    return trim(result)


def shifted(p):
    """Coefficients of p(1+x), with the original length."""
    q = list(p)
    for k in range(len(q) - 1, 0, -1):
        for j in range(k - 1, len(q) - 1):
            q[j] += q[j + 1]
    return q


def balanced_scale(p, mid):
    """A power of two near the change of dominant coefficient at mid."""
    weights = [int(abs(c).bit_length()) if c else -10**9 for c in p]
    def left_heavier(power):
        return max(weights[i] + i * power for i in range(mid)) > max(
            weights[i] + i * power for i in range(mid, len(p)))
    lo, hi = -256, 256
    while hi - lo > 1:
        m = (lo + hi) // 2
        if left_heavier(m):
            lo = m
        else:
            hi = m
    return min(hi, max(lo, 0))


def positive_axis(p, stats, depth=0, prune=True):
    """Descartes subdivision certifying p(x)>0 for x>0."""
    stats[0] += 1
    stats[1] = max(depth, stats[1])
    negative = [i for i, c in enumerate(p) if c < 0]
    if not negative:
        return any(p)
    if p[0] <= 0 or p[-1] <= 0 or depth > 48:
        return False
    if prune:
        # Only nonnegative terms are dropped. Divide by a positive monomial.
        left = max(0, negative[0] - 14)
        right = min(len(p), negative[-1] + 15)
        if (left or right < len(p)) and positive_axis(
                p[left:right], stats, depth, False):
            return True
    mid = negative[len(negative) // 2]
    power = balanced_scale(p, mid)
    offset = min(0, power * (len(p) - 1))
    q = [c << (power * i - offset) for i, c in enumerate(p)]
    right = shifted(q)
    if right[0] <= 0:
        return False
    left = shifted(q[::-1])
    return (positive_axis(left, stats, depth + 1)
            and positive_axis(right, stats, depth + 1))


def certify_positive(p, label):
    p = trim([mpz(c) for c in p])
    stats = [0, 0]
    if not p or p[0] <= 0 or len(p) % 2 == 0 or p[-1] <= 0:
        raise ArithmeticError(f"{label}: endpoint sign")
    # q<0, q>1, and 0<q<1 via the inverse variable 1/q-1.
    outside = [(-c if i % 2 else c) for i, c in enumerate(p)]
    right = shifted(p)
    inside = shifted(p[::-1])
    for region, coefficients in [('negative', outside), ('right', right), ('inside', inside)]:
        if coefficients[0] <= 0 or not positive_axis(coefficients, stats):
            raise ArithmeticError(f"{label}: positivity failed in {region}, {stats}")
    print(f"{label}, degree={len(p)-1}, subproblems={stats[0]}, depth={stats[1]}",
          flush=True)


def base(n):
    for index, _, row in levels(n):
        if index == n:
            a, y, z, w, h = (remove_endpoint(p) for p in row[:5])
    lower = linear((1, product(y, y)), (-2, product(a, z)), (-99, product(a, a)))
    certify_positive(lower, "Rhat - 100")
    # Heat-shifted cubic, Rhat - 32 and Shat.
    b = scale(y, 3)
    c = linear((6, z), (93, a))
    d = linear((6, w), (93, y), (12, a))
    delta3 = linear((1, product(b, b, c, c)),
                    (-4, product(a, c, c, c)),
                    (-4, product(b, b, b, d)),
                    (-27, product(a, a, d, d)),
                    (18, product(a, b, c, d)))
    certify_positive(delta3, "heated cubic discriminant")
    # Corrected quartic. For a x^4 + b x^3 + c x^2 + d x + e,
    # the discriminant is (4 I^3 - J^2)/27.
    b = scale(y, 4)
    c = linear((12, z), (-6, a))
    d = linear((24, w), (-12, y), (48, a))
    e = linear((24, h), (-12, z), (48, y), (-171, a))
    initial = [e[0], d[0], c[0], b[0], a[0]]
    if sturm_counts(initial) != (4, 0, 0):
        raise ArithmeticError("The corrected quartic at zero must have four negative roots")
    i = linear((12, product(a, e)), (-3, product(b, d)), (1, product(c, c)))
    j = linear((72, product(a, c, e)), (9, product(b, c, d)),
               (-27, product(a, d, d)), (-27, product(b, b, e)), (-2, product(c, c, c)))
    delta4 = linear((4, product(i, i, i)), (-1, product(j, j)))
    certify_positive(delta4, "27 times corrected quartic discriminant")


def count_at_grid(coefficients, density):
    """Exact signs at positive dyadic arguments of A(-x), in increasing order."""
    n = len(coefficients) - 1
    signed = [mpz(-c if i % 2 else c) for i, c in enumerate(coefficients)]
    signs = [signed[0]]
    for power in range(-2 * n, 2 * n + 1):
        samples = 1
        while samples * (36 + power * power) < density * n:
            samples *= 2
        shift = samples.bit_length() - 1 - power
        for numerator in range(samples, 2 * samples):
            value = signed[-1]
            if shift >= 0:
                for i in range(1, n + 1):
                    value = value * numerator + (signed[n - i] << (i * shift))
            else:
                for i in range(1, n + 1):
                    value = ((value * numerator) << -shift) + signed[n - i]
            signs.append(1 if value > 0 else -1 if value < 0 else 0)
    signs.append(signed[-1])
    return variations(signs)


def early(maximum):
    previous = [[1]]
    for k in range(1, maximum + 1):
        current = []
        for m in range(min(k, 4) + 1):
            length = 2 * k + m
            remove = previous[m] if m < len(previous) else []
            retain = insertion(length - 3, previous[m - 1]) if m else []
            current.append(insertion(length - 2, add(remove, retain)))
        previous = current
        if k >= 4:
            if len(current[4]) != k + 4 or min(current[4]) <= 0:
                raise ArithmeticError(f"Incorrect degree or signs at k={k}")
            for density in (8, 24, 80):
                if count_at_grid(current[4], density) == k + 3:
                    break
            else:
                raise ArithmeticError(f"Grid did not separate all roots at k={k}")
    print(f"4 <= k <= {maximum}: all A_(k,k-4) have k+3 simple negative roots",
          flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--time", type=int, default=160)
    parser.add_argument("--only", choices=("early", "base"))
    args = parser.parse_args()
    if args.time < 8:
        parser.error("--time must be at least 8")
    if args.only != "base":
        early(args.time - 3)
    if args.only != "early":
        base(args.time)
