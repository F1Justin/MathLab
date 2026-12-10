#!/usr/bin/env python3
"""Exact comparisons with no upper bound on most prime exponents."""

from collections import defaultdict
from fractions import Fraction
from math import isqrt


def odd_primes_through(limit):
    return tuple(
        p for p in range(3, limit + 1, 2)
        if all(p % d for d in range(3, isqrt(p) + 1, 2))
    )


def reciprocal_power_sum(p, height):
    if height is None:
        return Fraction(1, p - 1)
    power = p**height
    return Fraction(power - 1, power * (p - 1))


def comparison_loss(primes, heights, breakpoints):
    if len(primes) != len(heights) or len(primes) != len(breakpoints):
        raise ValueError("Each prime requires a height and a breakpoint")

    cutoff = max(primes)
    states = {1: Fraction(1)}
    mean = Fraction(1)
    total = Fraction(0)
    for p, height, breakpoint in zip(primes, heights, breakpoints):
        sigma = reciprocal_power_sum(p, height)
        cap = 1 / (1 - breakpoint * sigma)
        if not 1 <= cap <= p:
            raise ValueError(f"Invalid cap for prime {p}")

        # x_+ = x + (-x)_+. The second term vanishes for state >= p.
        linear_part = 1 - cap + cap * sigma * mean
        correction = sum(mass * max(0, cap - 1 - cap * sigma * u) for u, mass in states.items())
        total += linear_part + correction

        next_states = defaultdict(Fraction)
        for u, mass in states.items():
            last = cutoff // u - 1
            if height is not None:
                last = min(last, height)
            next_states[u] += mass * (1 - cap / p)
            for e in range(1, last + 1):
                probability = cap / p**e if e == height else cap * Fraction(p - 1, p**(e + 1))
                next_states[u * (e + 1)] += mass * probability
        states = next_states
        mean *= 1 + cap * sigma

    return total


def main():
    primes = odd_primes_through(227)
    no_three = tuple(p for p in primes if p != 3)
    no_five = tuple(p for p in primes if p != 5)
    no_seven = tuple(p for p in primes if p != 7)
    cases = (
        ("12 primes, positive 3-height at most 2", primes[:12], (2, *([None] * 11)),
         (1, 1, 2, 4, 4, 6, 8, 9, 12, 16, 18, 24), 997),
        ("12 primes, no 3", no_three[:12], (None,) * 12,
         (1, 2, 4, 4, 6, 8, 10, 12, 16, 18, 24, 24), 107),
        ("11 primes, with 3 and 5-height 1", primes[:11], (None, 1, *([None] * 9)),
         (1, 2, 2, 4, 4, 6, 8, 9, 16, 16, 20), 988),
        ("11 primes, no 5", no_five[:11], (None,) * 11,
         (1, 2, 4, 4, 6, 8, 10, 12, 16, 20, 24), 367),
        ("27 primes, 3-height at most 2 and 5-height 1", primes[:27], (2, 1, *([None] * 25)),
         (1, 1, 2, 3, 4, 6, 6, 8, 9, 12, 12, 16, 16, 18, 24, 24, 24, 32, 32,
          32, 36, 48, 48, 48, 48, 64, 64), 994),
        ("13 primes, 3-height and 5-height at most 2", primes[:13], (2, 2, *([None] * 11)),
         (1, 1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 24), 976),
        ("27 primes, no 3", no_three[:27], (None,) * 27,
         (1, 2, 3, 4, 6, 6, 8, 10, 12, 16, 16, 16, 18, 24, 24, 24, 32, 32, 32,
          36, 48, 48, 48, 64, 64, 64, 64), 162),
        ("27 primes, 3-height at most 2 and no 5", no_five[:27], (2, *([None] * 26)),
         (1, 2, 3, 4, 6, 6, 8, 12, 12, 12, 16, 16, 18, 24, 24, 24, 32, 32, 32,
          36, 48, 48, 48, 48, 64, 64, 64), 355),
        ("47 primes, no 7", no_seven[:47], (None,) * 47,
         (1, 1, 3, 4, 5, 6, 8, 8, 12, 12, 16, 16, 16, 20, 24, 24, 24, 32, 32,
          32, 32, 36, 48, 48, 48, 48, 48, 60, 64, 64, 72, 72, 80, 96, 96, 96,
          96, 96, 96, 96, 108, 112, 120, 128, 128, 128, 128), 999),
    )
    for label, ps, heights, breakpoints, ceiling in cases:
        loss = comparison_loss(ps, heights, breakpoints)
        assert loss < Fraction(ceiling, 1000) < 1
        print(f"{label}: loss < {ceiling}/1000")


if __name__ == "__main__":
    main()
