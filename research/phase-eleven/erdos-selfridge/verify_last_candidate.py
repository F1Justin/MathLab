#!/usr/bin/env python3
"""Exclude the last candidate LCM by conditioning on its class modulo 15."""

from collections import defaultdict
from fractions import Fraction
from math import gcd

from verify_anchored_frontier import anchored_comparison, integer_intervals
from verify_branch_geometry import LEAF, REMOVED, branch_caps, breakpoint_caps, surviving_trees
from verify_single_candidate import CANDIDATE, CANDIDATE_BREAKPOINTS, CANDIDATE_HEIGHTS, CANDIDATE_SUPPORT


CAPACITIES = (
    (1377, 540, 180, 60, 20),
    (1322, 518, 157, 74, 37),
    (1313, 518, 157, 89, 37),
    (1190, 402, 154, 89, 37),
)
CONDITIONED_CAPS = (
    Fraction(49, 33),
    Fraction(121, 73),
    Fraction(13, 7),
    Fraction(1743, 1000),
    Fraction(1753, 1000),
    Fraction(2088, 1000),
    Fraction(29, 13),
)


def leaf_count(tree):
    if tree == REMOVED:
        return 0
    if tree == LEAF:
        return 1
    return sum(leaf_count(child) for child in tree)


def coupled_five(distributions):
    """Couple branch-dependent depth laws using the same uniform variable."""
    thresholds = tuple(tuple(density * 5**(3 - e) for e in range(1, 4)) for density in distributions)
    cutpoints = sorted({0, 1, *thresholds[0], *thresholds[1]})
    denominator = 1
    for point in cutpoints:
        denominator *= point.denominator // gcd(denominator, point.denominator)

    states = defaultdict(int)
    for left, right in zip(cutpoints, cutpoints[1:]):
        first, second = (1 + sum(right <= cut for cut in branch) for branch in thresholds)
        weight = (right - left) * denominator
        states[(first, second, min(first, second))] += weight.numerator
    return denominator, states


def branch_value(state, anchor, remaining, hinge, count_in_branch, intervals):
    first, second, common = state
    total = 0
    for u, counts, weights in zip((first, second), count_in_branch, intervals):
        fixed_counts = counts[anchor]
        free_counts = counts[remaining]
        total += sum(
            weight * hinge[u + k * (u - common) + fixed_counts[k] + (common - 1) * free_counts[k]]
            for k, weight in weights
        )
    return total


def conditioned_comparison(primes, heights, caps, branches, tagged_branch, fraction):
    base_density = Fraction(1, 94)
    density = [base_density, base_density]
    density[tagged_branch] = (1 - fraction) * base_density + fraction / 69
    total = 25 * (1 - fraction) * base_density * branches[tagged_branch][0]
    for k, (first, second) in enumerate(zip(*branches)):
        total += (6 if k == 0 else 31) * max(first * density[0], second * density[1])

    prefix_denominator, states = coupled_five(density)
    tree_denominator, intervals = integer_intervals(branches)
    depth = len(branches[0])
    patterns = range(1 << depth)
    second = [tuple(bin(mask & ((1 << k) - 1)).count("1") for k in range(depth + 1)) for mask in patterns]
    first = [tuple(k - count for k, count in enumerate(counts)) for counts in second]
    count_in_branch = (first, second)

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
        for state, mass in states.items():
            u0, u1, common = state
            hinge = [max(0, intercept + slope * j) for j in range((depth + 1) * max(u0, u1) + 1)]
            remaining_patterns = patterns if common > 1 else (0,)
            for anchor in patterns:
                upper_by_anchor[anchor] += mass * max(
                    branch_value(state, anchor, remaining, hinge, count_in_branch, intervals)
                    for remaining in remaining_patterns
                )
            for j, weight in enumerate(weights, 1):
                if weight:
                    next_states[(u0 * j, u1 * j, common * j)] += mass * weight

        prefix_denominator *= stage_denominator
        total += Fraction(max(upper_by_anchor), prefix_denominator * tree_denominator)
        states = next_states

    return total


def main():
    primes = CANDIDATE_SUPPORT[1:]
    heights = CANDIDATE_HEIGHTS[1:]
    ordinary_caps = breakpoint_caps(primes, heights, CANDIDATE_BREAKPOINTS)
    trials = (
        (CAPACITIES[0], ordinary_caps[1:], Fraction(0)),
        (CAPACITIES[0], ordinary_caps[1:], Fraction(2, 5)),
        (CAPACITIES[1], ordinary_caps[1:], Fraction(1, 5)),
        ((1241, 518, 157, 74, 37), CONDITIONED_CAPS, Fraction(3843, 10000)),
    )

    trees = surviving_trees(CANDIDATE_HEIGHTS[0])
    conditioned_count = 0
    worst = Fraction(0)
    for tree in trees:
        tree = tuple(sorted(tree, key=lambda child: (leaf_count(child), repr(child))))
        loss = min(anchored_comparison(primes, heights, ordinary_caps, branch_caps(tree, data)) for data in CAPACITIES)
        if loss >= 1:
            conditioned_count += 1
            branch_losses = []
            for branch in (0, 1):
                loss = min(
                    conditioned_comparison(primes[1:], heights[1:], caps, branch_caps(tree, data), branch, fraction)
                    for data, caps, fraction in trials
                )
                if loss >= 1:
                    raise RuntimeError(f"Conditioned branch {branch} failed: {loss}")
                branch_losses.append(loss)
            loss = max(branch_losses)
            print(f"Conditioned tree: branch losses {branch_losses[0]} and {branch_losses[1]}")
        worst = max(worst, loss)

    print(f"{len(trees)} trees, {conditioned_count} requiring conditioning on the modulus-15 class")
    print(f"Largest verified loss: {worst}")
    print(f"Odd distinct coverings with LCM = {CANDIDATE} are impossible.")


if __name__ == "__main__":
    main()
