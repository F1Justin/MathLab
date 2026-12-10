#!/usr/bin/env python3
"""Exact certificate for the finite-height Erdős–Selfridge LCM bound."""

from collections import defaultdict
from fractions import Fraction
from math import prod


LCM_THRESHOLD = 168_131_152_814_625
LOSS_BOUND = Fraction(997, 1_000)
DENSITY_BOUND = Fraction(1, 23_300)

# Entries represent caps on the conditional density relative to the uniform law.
COMMON_CAPS = (1976, 1316, 1401, 1572, 1857, 1889, 1728, 2091, 2231, 2067, 2846, 2412)
ALTERNATE_CAPS = (1976, 1316, 1750, 1572, 1857, 1889, 1728, 2091, 2231)

# In these cases choose c_i = 1 / (1 - t_i * sigma_i).
BREAKPOINTS = {
    75_369_137_468_625: (1, 1, 2, 4, 5, 8, 9, 12),
    86_964_389_386_875: (1, 1, 2, 4, 6, 8, 9, 12),
    100_878_691_688_775: (1, 1, 2, 4, 6, 8, 8, 12, 16),
    106_992_551_791_125: (1, 1, 2, 4, 6, 8, 8, 12, 16),
    121_750_145_141_625: (1, 1, 2, 4, 6, 8, 9, 12),
    137_561_852_302_875: (1, 1, 2, 4, 6, 8, 8, 12, 16),
    143_886_535_167_375: (1, 1, 2, 4, 6, 8, 9, 12),
    156_535_900_896_375: (1, 1, 2, 4, 6, 8, 9, 12),
}


def odd_primes_for_limit(limit):
    primes = []
    primorial = 1
    candidate = 3
    while primorial <= limit:
        if all(candidate % p for p in primes if p * p <= candidate):
            primorial *= candidate
            if primorial > limit:
                break
            primes.append(candidate)
        candidate += 2
    return tuple(primes)


def maximal_profiles(primes, limit):
    def visit(i, value, heights):
        if i == len(primes):
            if 3 * value > limit:
                yield value, heights
            return

        prime = primes[i]
        height = 1
        while value <= limit:
            yield from visit(i + 1, value, (*heights, height))
            value *= prime
            height += 1

    yield from visit(0, prod(primes), ())


def cap_schedules(value, primes, heights):
    rank = len(primes)
    if value in BREAKPOINTS:
        breakpoints = BREAKPOINTS[value]
        if len(breakpoints) != rank:
            raise ValueError(f"Wrong number of breakpoints for {value}")
        schedule = []
        for p, a, t in zip(primes, heights, breakpoints):
            power = p**a
            geometric = (power - 1) // (p - 1)
            schedule.append(Fraction(power, power - t * geometric))
        yield tuple(schedule)
        return

    yield tuple(Fraction(n, 1_000) for n in COMMON_CAPS[:rank])
    if rank <= len(ALTERNATE_CAPS):
        yield tuple(Fraction(n, 1_000) for n in ALTERNATE_CAPS[:rank])


def comparison_loss(primes, heights, caps):
    """Evaluate the convex comparison using integer masses at a shared scale."""
    if len(primes) != len(heights) or len(primes) != len(caps):
        raise ValueError("Prime, height, and cap counts must agree")

    masses = {1: 1}
    denominator = 1
    total = 0
    for i, (p, a, cap) in enumerate(zip(primes, heights, caps)):
        if not 1 <= cap <= p or a < 1:
            raise ValueError(f"Invalid cap or height at prime {p}")

        numerator, cap_denominator = cap.as_integer_ratio()
        power = p**a
        scale = cap_denominator * power
        geometric = (power - 1) // (p - 1)
        intercept = scale - numerator * power
        slope = numerator * geometric
        stage = sum(mass * max(0, intercept + slope * divisors) for divisors, mass in masses.items())
        total = scale * total + stage
        denominator *= scale

        if i + 1 == len(primes):
            break

        # These are the numerators of P(T=e) on denominator scale.
        weights = [scale - numerator * p**(a - 1)]
        weights.extend(numerator * (p - 1) * p**(a - e - 1) for e in range(1, a))
        weights.append(numerator)
        next_masses = defaultdict(int)
        for divisors, mass in masses.items():
            for e, weight in enumerate(weights):
                if weight:
                    next_masses[divisors * (e + 1)] += mass * weight
        masses = next_masses

    return Fraction(total, denominator)


def main():
    limit = LCM_THRESHOLD - 1
    available_primes = odd_primes_for_limit(limit)
    checked = 0
    seen_breakpoints = set()
    worst_loss = Fraction(0)
    worst_density = Fraction(1)
    for rank in range(1, len(available_primes) + 1):
        primes = available_primes[:rank]
        count = 0
        for value, heights in maximal_profiles(primes, limit):
            bounds = []
            for caps in cap_schedules(value, primes, heights):
                loss = comparison_loss(primes, heights, caps)
                density = (1 - loss) / prod(caps)
                if loss <= LOSS_BOUND and density >= DENSITY_BOUND:
                    bounds.append((density, loss))
            if not bounds:
                raise RuntimeError(f"Certificate failed for {value} and profile {heights}")
            density, loss = max(bounds)
            count += 1
            worst_loss = max(worst_loss, loss)
            worst_density = min(worst_density, density)
            if value in BREAKPOINTS:
                seen_breakpoints.add(value)
        checked += count
        print(f"rank {rank:2}: {count:4} profiles")

    if seen_breakpoints != BREAKPOINTS.keys():
        raise RuntimeError("Some exceptional schedules were never used")
    print(f"{checked} maximal profiles with comparison loss <= {LOSS_BOUND} < 1")
    print(f"Largest verified loss: {worst_loss}")
    print(f"Smallest verified density bound: {worst_density}")
    print(f"If LCM < {LCM_THRESHOLD}, the uncovered density is >= {DENSITY_BOUND}")


if __name__ == "__main__":
    main()
