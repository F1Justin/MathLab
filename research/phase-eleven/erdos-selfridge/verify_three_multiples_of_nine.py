#!/usr/bin/env python3
"""Exact localization of the three cofactors in the n_9=3 case."""

from fractions import Fraction
from math import prod


# Table 2 in arXiv:2611.15110v1, restricted to primes at most 1794.
THRESHOLDS = (
    (5, 5, 1), (7, 11, 2), (13, 19, 4), (23, 23, 6), (29, 31, 8),
    (37, 37, 9), (41, 43, 12), (47, 61, 16), (67, 67, 18),
    (71, 83, 24), (89, 113, 32), (127, 127, 40), (131, 157, 48),
    (163, 223, 64), (227, 233, 72), (239, 239, 80), (241, 293, 96),
    (307, 307, 120), (311, 419, 128), (421, 449, 144), (457, 457, 160),
    (461, 577, 192), (587, 587, 216), (593, 787, 256), (797, 859, 288),
    (863, 863, 320), (877, 1103, 384), (1109, 1117, 432), (1123, 1123, 480),
    (1129, 1493, 512), (1499, 1637, 576), (1657, 1667, 640), (1669, 2131, 768),
)


def prime_powers(n):
    candidate = 5
    while candidate * candidate <= n:
        exponent = 0
        while n % candidate == 0:
            n //= candidate
            exponent += 1
        if exponent:
            yield candidate, exponent
        candidate += 2
    if n > 1:
        yield n, 1


def cap(prime):
    threshold = next(a for lo, hi, a in THRESHOLDS if lo <= prime <= hi)
    return Fraction(prime - 1, prime - 1 - threshold)


def main():
    reserve = 2 * (1 - Fraction("0.999442814397167382"))
    assert Fraction(32, 5 * 7 * 11 * 13 * 17) < reserve
    largest_prime = 2 // reserve
    largest_cofactor = 16 // reserve
    assert largest_prime == 1794 and largest_cofactor == 14357

    counts = [0] * 5
    last = 0
    joint_counts = [0] * 6
    joint_last = 0
    for value in range(5, largest_cofactor + 1, 2):
        if value % 3 == 0:
            continue
        factors = tuple(prime_powers(value))
        divisor_count = prod(e + 1 for _, e in factors)
        if any(p > largest_prime for p, _ in factors) or divisor_count < 3:
            continue
        weight = prod(cap(p) for p, _ in factors) / value
        if weight >= reserve:
            counts[len(factors)] += 1
            last = value
            if value % 5 and divisor_count <= 5:
                joint_counts[divisor_count] += 1
                joint_last = value

    assert counts == [0, 12, 293, 42, 0]
    assert last == 2639
    assert joint_counts == [0, 0, 0, 8, 189, 0]
    assert joint_last == 2219
    print(f"{sum(counts)} possible cofactor LCMs; counts by prime support: {counts[1:]}")
    print(f"Cofactor LCM <= {last}. All three multiples of 9 are <= {9 * last}.")
    print(f"With exactly nine multiples of 5: {sum(joint_counts)} LCMs <= {joint_last}; "
          f"the three multiples of 9 are <= {9 * joint_last}.")


if __name__ == "__main__":
    main()
