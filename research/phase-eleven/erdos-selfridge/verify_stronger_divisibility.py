#!/usr/bin/env python3
"""Upgrade the bounded LCM divisibility condition with fixed branch assignments."""

from fractions import Fraction

from verify_anchored_frontier import anchored_comparison, check_anchors
from verify_branch_geometry import (
    branch_caps,
    branch_comparison,
    breakpoint_caps,
    ordinary_schedules,
    surviving_trees,
)
from verify_divisibility import LIMIT, maximal_profiles
from verify_lcm import comparison_loss, odd_primes_for_limit


CASES = {
    (4, 4, 2, 1, 2, 1, 1, 1, 1): (((405, 135, 60, 20),), (1, 2, 4, 4, 8, 8, 12, 16)),
    (4, 4, 2, 2, 1, 1, 1, 1, 1): (((405, 135, 60, 20),), (1, 2, 4, 6, 8, 8, 12, 16)),
    (6, 2, 2, 1, 1, 1, 1, 1, 1, 1): (
        (
            (4131, 1620, 540, 180, 60, 20),
            (4860, 1620, 540, 180, 60, 20),
            (3645, 1215, 540, 180, 60, 20),
            (8748, 2916, 972, 324, 120, 40),
            (11826, 4662, 1413, 666, 222, 74),
        ),
        (1, 2, 4, 6, 8, 8, 12, 16, 16),
    ),
}


def check_branch_schedules(primes, heights):
    schedules, breakpoints = CASES[heights]
    earlier = primes[1:]
    rest = heights[1:]
    caps = breakpoint_caps(earlier, rest, breakpoints)
    worst = Fraction(0)
    fixed_branch_checks = 0
    trees = surviving_trees(heights[0])
    for tree in trees:
        branches = [branch_caps(tree, schedule) for schedule in schedules]
        loss = min(branch_comparison(earlier, rest, caps, law) for law in branches)
        if loss >= 1:
            fixed_branch_checks += 1
            loss = min(anchored_comparison(earlier, rest, caps, law) for law in branches)
        if loss >= 1:
            raise RuntimeError(f"Certificate failed for {heights}: {loss}")
        worst = max(worst, loss)

    return len(trees), fixed_branch_checks, worst


def main():
    available = odd_primes_for_limit(LIMIT)
    checked_special = set()
    carried_case = (4, 3, 2, 1, 1, 1, 1, 1, 1, 1)
    for p, height, least_3_height in ((3, 4, 4), (5, 2, 5)):
        count = 0
        for rank in range(3, len(available) + 1):
            primes = available[:rank]
            for value, heights in maximal_profiles(primes, LIMIT, {p: height}):
                if heights[0] < least_3_height or heights[primes.index(p)] != height:
                    continue
                count += 1
                if heights == carried_case:
                    trees, loss = check_anchors(primes, heights)
                    print(f"LCM {value}: {trees} previously certified fixed-branch trees, largest loss {loss}")
                    checked_special.add(heights)
                elif heights in CASES:
                    trees, fixed_branch_checks, loss = check_branch_schedules(primes, heights)
                    print(f"LCM {value}: {trees} tree shapes, {fixed_branch_checks} fixed-branch checks, largest loss {loss}")
                    checked_special.add(heights)
                elif not any(comparison_loss(primes, heights, caps) < 1 for caps in ordinary_schedules(primes, heights)):
                    raise RuntimeError(f"Ordinary certificate failed for {value} and profile {heights}")
        print(f"v_{p} = {height}: {count} maximal profiles")

    if checked_special != CASES.keys() | {carried_case}:
        raise RuntimeError("Some special profiles were never checked")
    print(f"Any odd distinct covering with LCM <= {LIMIT} has LCM divisible by 1488375.")


if __name__ == "__main__":
    main()
