#!/usr/bin/env python3
"""Reduce the LCM range up to 10**15 to one possible integer."""

from fractions import Fraction

from verify_anchored_frontier import anchored_comparison
from verify_branch_geometry import (
    branch_caps,
    branch_comparison,
    breakpoint_caps,
    ordinary_schedules,
    surviving_trees,
)
from verify_divisibility import LIMIT
from verify_lcm import comparison_loss, maximal_profiles, odd_primes_for_limit


CANDIDATE = 504_393_458_443_875
CANDIDATE_HEIGHTS = (5, 3, 2, 2, 1, 1, 1, 1, 1)
CANDIDATE_SUPPORT = (3, 5, 7, 11, 13, 17, 19, 23, 29)
CANDIDATE_BREAKPOINTS = (1, 2, 4, 6, 8, 8, 12, 16)
FIVE_LEVEL = ((1377, 540, 180, 60, 20),)
SIX_LEVEL = (
    (4131, 1620, 540, 180, 60, 20),
    (4860, 1620, 540, 180, 60, 20),
    (3645, 1215, 540, 180, 60, 20),
    (8748, 2916, 972, 324, 120, 40),
    (11826, 4662, 1413, 666, 222, 74),
)

CASES = {
    (5, 3, 2, 1, 2, 1, 1, 1, 1): (FIVE_LEVEL, (1, 2, 4, 4, 8, 8, 12, 16)),
    (5, 3, 2, 1, 1, 2, 1, 1, 1): (FIVE_LEVEL, (1, 2, 4, 6, 8, 8, 12, 16)),
    (6, 3, 2, 2, 2, 1, 1, 1): (SIX_LEVEL, (1, 2, 4, 5, 8, 9, 12)),
    (6, 3, 3, 1, 1, 1, 1, 1, 1): (SIX_LEVEL, (1, 2, 4, 6, 8, 8, 12, 16)),
    (6, 4, 2, 1, 1, 1, 1, 1, 1): (SIX_LEVEL, (1, 2, 4, 6, 8, 8, 12, 16)),
}


def check_tree_family(primes, heights, schedules, breakpoints):
    later_primes = primes[1:]
    later_heights = heights[1:]
    caps = breakpoint_caps(later_primes, later_heights, breakpoints)
    worst = Fraction(0)
    tree_count = 0
    fixed_count = 0
    for tree in surviving_trees(heights[0]):
        tree_count += 1
        pieces = [branch_caps(tree, schedule) for schedule in schedules]
        for data in pieces:
            loss = branch_comparison(later_primes, later_heights, caps, data)
            if loss < 1:
                break
        else:
            fixed_count += 1
            for data in pieces:
                loss = anchored_comparison(later_primes, later_heights, caps, data)
                if loss < 1:
                    break
        if loss >= 1:
            raise RuntimeError(f"Branch certificate failed for {primes}, {heights}: {loss}")
        worst = max(worst, loss)
    return tree_count, fixed_count, worst


def main():
    available = odd_primes_for_limit(LIMIT)
    seen = set()
    count = 0
    saw_candidate = False
    for rank in range(3, len(available) + 1):
        primes = available[:rank]
        for value, profile in maximal_profiles(primes, LIMIT):
            if profile[0] < 5 or profile[1] < 3 or profile[2] < 2:
                continue
            count += 1
            if profile == CANDIDATE_HEIGHTS and primes == CANDIDATE_SUPPORT:
                if value != CANDIDATE:
                    raise RuntimeError("Candidate LCM does not match its profile")
                saw_candidate = True
            elif profile in CASES:
                trees, fixed, loss = check_tree_family(primes, profile, *CASES[profile])
                print(f"LCM {value}: {trees} trees, {fixed} fixed-branch checks, largest loss {loss}")
                seen.add(profile)
            elif not any(comparison_loss(primes, profile, caps) < 1 for caps in ordinary_schedules(primes, profile)):
                raise RuntimeError(f"Ordinary certificate failed for {value} and profile {profile}")

    if not saw_candidate or seen != CASES.keys():
        raise RuntimeError("Some candidate profiles were not encountered")

    lower_height = (5, 3, 2, 1, 1, 1, 1, 1, 1)
    if not any(comparison_loss(CANDIDATE_SUPPORT, lower_height, caps) < 1 for caps in ordinary_schedules(CANDIDATE_SUPPORT, lower_height)):
        raise RuntimeError("Ordinary certificate failed for the candidate's immediate predecessor")

    shifted = (*CANDIDATE_SUPPORT[:-1], 31)
    schedules = (*FIVE_LEVEL, (1322, 518, 157, 74, 37))
    trees, fixed, loss = check_tree_family(shifted, CANDIDATE_HEIGHTS, schedules, CANDIDATE_BREAKPOINTS)
    print(f"Support ending at 31: {trees} trees, {fixed} fixed-branch checks, largest loss {loss}")
    print(f"{count} maximal exponent vectors satisfying the divisibility condition")
    print(f"If an odd distinct covering has LCM <= {LIMIT}, its LCM equals {CANDIDATE}.")


if __name__ == "__main__":
    main()
