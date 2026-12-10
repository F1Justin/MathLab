#!/usr/bin/env python3
"""Certify the LCM bound with fixed 3-adic branch assignments."""

from collections import defaultdict
from fractions import Fraction
from math import gcd

from verify_branch_geometry import (
    GEOMETRY_CASES,
    branch_caps,
    breakpoint_caps,
    check_geometry,
    ordinary_schedules,
    surviving_trees,
)
from verify_lcm import comparison_loss, maximal_profiles, odd_primes_for_limit


LCM_THRESHOLD = 504_393_458_443_875
ANCHOR_CASES = {
    (5, 3, 2, 2, 2, 1, 1, 1): ((1377, 540, 180, 60, 20), (1, 2, 4, 6, 8, 9, 12)),
    (4, 3, 2, 1, 1, 1, 1, 1, 1, 1): ((405, 135, 60, 20), (1, 2, 4, 5, 8, 8, 12, 16, 16)),
}


def integer_intervals(branches):
    denominator = 1
    for caps in branches:
        for cap in caps:
            denominator *= cap.denominator // gcd(denominator, cap.denominator)

    intervals = []
    for caps in branches:
        numerators = [cap.numerator * (denominator // cap.denominator) for cap in caps]
        widths = [before - after for before, after in zip((numerators[0], *numerators), (*numerators, 0))]
        intervals.append(tuple((k, width) for k, width in enumerate(widths) if width))
    return denominator, tuple(intervals)


def branch_value(u, anchor, remaining, hinge, count_in_branch, intervals):
    total = 0
    for counts, weights in zip(count_in_branch, intervals):
        fixed_counts = counts[anchor]
        free_counts = counts[remaining]
        total += sum(weight * hinge[u + fixed_counts[k] + (u - 1) * free_counts[k]] for k, weight in weights)
    return total


def anchored_comparison(primes, heights, caps, branches):
    denominator, intervals = integer_intervals(branches)
    h = len(branches[0])
    patterns = range(1 << h)
    second = [tuple(bin(mask & ((1 << k) - 1)).count("1") for k in range(h + 1)) for mask in patterns]
    first = [tuple(k - count for k, count in enumerate(counts)) for counts in second]
    count_in_branch = (first, second)

    states = {1: 1}
    prefix_denominator = 1
    total = Fraction(0)
    for p, a, cap in zip(primes, heights, caps):
        n, d = cap.numerator, cap.denominator
        power = p**a
        stage_denominator = d * power
        intercept = stage_denominator - n * power
        slope = n * (power - 1) // (p - 1)
        weights = [stage_denominator - n * p**(a - 1)]
        weights.extend(n * (p - 1) * p**(a - j - 1) for j in range(1, a))
        weights.append(n)

        upper_by_anchor = [0] * len(patterns)
        next_states = defaultdict(int)
        for u, mass in states.items():
            hinge = [max(0, intercept + slope * j) for j in range((h + 1) * u + 1)]
            remaining_patterns = patterns if u > 1 else (0,)
            for anchor in patterns:
                upper_by_anchor[anchor] += mass * max(
                    branch_value(u, anchor, remaining, hinge, count_in_branch, intervals)
                    for remaining in remaining_patterns
                )
            for j, weight in enumerate(weights):
                if weight:
                    next_states[u * (j + 1)] += mass * weight

        prefix_denominator *= stage_denominator
        total += Fraction(max(upper_by_anchor), prefix_denominator * denominator)
        states = next_states
    return total


def check_anchors(primes, heights):
    capacity_schedule, breakpoints = ANCHOR_CASES[heights]
    caps = breakpoint_caps(primes[1:], heights[1:], breakpoints)
    trees = surviving_trees(heights[0])
    worst = max(
        anchored_comparison(primes[1:], heights[1:], caps, branch_caps(tree, capacity_schedule))
        for tree in trees
    )
    if worst >= 1:
        raise RuntimeError(f"Fixed-branch certificate failed for {heights}: {worst}")
    return len(trees), worst


def main():
    limit = LCM_THRESHOLD - 1
    available = odd_primes_for_limit(limit)
    special = set()
    checked = 0
    for rank in range(1, len(available) + 1):
        primes = available[:rank]
        count = 0
        for value, heights in maximal_profiles(primes, limit):
            count += 1
            if heights in ANCHOR_CASES:
                trees, loss = check_anchors(primes, heights)
                special.add(heights)
                print(f"LCM {value}: fixed branches, {trees} tree shapes, largest loss {loss}")
            elif heights in GEOMETRY_CASES:
                trees, loss = check_geometry(primes, heights)
                special.add(heights)
                print(f"LCM {value}: separate branches, {trees} tree shapes, largest loss {loss}")
            elif not any(comparison_loss(primes, heights, caps) < 1 for caps in ordinary_schedules(primes, heights)):
                raise RuntimeError(f"Ordinary certificate failed for {value} and profile {heights}")
        checked += count
        print(f"rank {rank:2}: {count:4} profiles")

    if special != ANCHOR_CASES.keys() | GEOMETRY_CASES.keys():
        raise RuntimeError("Some special profiles were never checked")
    print(f"{checked} maximal profiles checked")
    print(f"Self-contained: any odd distinct covering has LCM >= {LCM_THRESHOLD}.")


if __name__ == "__main__":
    main()
