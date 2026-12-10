#!/usr/bin/env python3
"""Certify the small-prime divisibility condition for LCM up to 10**15."""

from fractions import Fraction
from math import prod

from verify_lcm import ALTERNATE_CAPS, COMMON_CAPS, comparison_loss


LIMIT = 10**15
LOSS_BOUND = Fraction(199, 200)
TEMPLATE_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)

COMMON_BY_PRIME = dict(zip(TEMPLATE_PRIMES, (*COMMON_CAPS, 2650)))
ALTERNATE_BY_PRIME = {**COMMON_BY_PRIME, **dict(zip(TEMPLATE_PRIMES, ALTERNATE_CAPS))}
BREAKPOINTS = {
    392_306_023_234_125: (1, 1, 2, 4, 6, 8, 8, 12, 16),
    728_568_328_863_375: (1, 1, 2, 4, 4, 8, 8, 12, 16),
    952_743_199_282_875: (1, 1, 2, 4, 6, 8, 8, 12, 16),
}


def allowed_primes(limit, omitted=None):
    known = []
    allowed = []
    primorial = 1
    candidate = 3
    while True:
        if all(candidate % p for p in known if p * p <= candidate):
            known.append(candidate)
            if candidate != omitted:
                primorial *= candidate
                if primorial > limit:
                    return tuple(allowed)
                allowed.append(candidate)
        candidate += 2


def maximal_profiles(primes, limit, height_caps):
    def visit(i, value, heights):
        if i == len(primes):
            if all(value * p > limit or a == height_caps.get(p) for p, a in zip(primes, heights)):
                yield value, heights
            return

        p = primes[i]
        height = 1
        height_cap = height_caps.get(p, limit)
        while value <= limit and height <= height_cap:
            yield from visit(i + 1, value, (*heights, height))
            value *= p
            height += 1

    yield from visit(0, prod(primes), ())


def verify_scope(omitted=None, capped=None):
    available = allowed_primes(LIMIT, omitted)
    height_caps = {capped[0]: capped[1]} if capped else {}
    count = 0
    worst = Fraction(0)
    for rank in range(1, len(available) + 1):
        primes = available[:rank]
        if capped and capped[0] not in primes:
            continue
        common = tuple(Fraction(COMMON_BY_PRIME[p], 1000) for p in primes)
        alternate = tuple(Fraction(ALTERNATE_BY_PRIME[p], 1000) for p in primes)
        for value, heights in maximal_profiles(primes, LIMIT, height_caps):
            loss = comparison_loss(primes, heights, common)
            if loss > LOSS_BOUND and common != alternate:
                loss = min(loss, comparison_loss(primes, heights, alternate))
            if loss > LOSS_BOUND and value in BREAKPOINTS:
                caps = []
                for p, a, t in zip(primes, heights, BREAKPOINTS[value]):
                    power = p**a
                    geometric = (power - 1) // (p - 1)
                    caps.append(Fraction(power, power - t * geometric))
                loss = min(loss, comparison_loss(primes, heights, caps))
            if loss > LOSS_BOUND:
                raise RuntimeError(f"Certificate failed for {value}, {heights}: {loss}")
            count += 1
            worst = max(worst, loss)
    return count, worst


def main():
    for prime, height in ((3, 3), (5, 1), (7, 1)):
        count, worst = verify_scope(omitted=prime)
        print(f"p={prime} absent: {count} maximal profiles, largest verified loss {worst}")
        count, worst = verify_scope(capped=(prime, height))
        print(f"1 <= v_{prime} <= {height}: {count} maximal profiles, largest verified loss {worst}")
    print(f"Every comparison loss is <= {LOSS_BOUND} < 1.")
    print(f"Any odd distinct covering with LCM <= {LIMIT} has LCM divisible by 99225.")


if __name__ == "__main__":
    main()
