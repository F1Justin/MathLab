#!/usr/bin/env python3
"""Exact branch-aware finite-height exclusions for the odd covering problem."""

from collections import defaultdict
from fractions import Fraction

from verify_lcm import (
    ALTERNATE_CAPS,
    COMMON_CAPS,
    comparison_loss,
    maximal_profiles,
    odd_primes_for_limit,
)


SELF_CONTAINED_BOUND = 226_107_412_405_875
BOUND_WITH_RANK_NINE = 473_824_157_932_125

# The breakpoint t_i gives c_i = 1 / (1 - t_i * sigma_i).
# Each tree capacity vector is relative: normalize the assigned root mass to 1.
GEOMETRY_CASES = {
    (4, 3, 2, 2, 1, 1, 1, 1, 1): (
        ((81, 36, 12, 4), (351, 117, 39, 20)),
        (1, 2, 4, 6, 8, 8, 12, 16),
    ),
    (5, 3, 3, 1, 1, 1, 1, 1, 1): (
        ((1053, 351, 117, 39, 20),),
        (1, 2, 4, 6, 8, 8, 12, 16),
    ),
}

REMOVED = "removed"
LEAF = "leaf"


def remove_one(tree, depth):
    if tree == REMOVED:
        return
    if depth == 0:
        yield REMOVED
        return

    for index, child in enumerate(tree):
        for changed in remove_one(child, depth - 1):
            children = (*tree[:index], changed, *tree[index + 1:])
            yield tuple(sorted(children, key=repr))


def surviving_trees(height):
    tree = LEAF
    for _ in range(height):
        tree = (tree, tree, tree)
    trees = {tree}
    for depth in range(1, height + 1):
        trees = {new for tree in trees for new in remove_one(tree, depth)}
    return trees


def branch_caps(tree, caps):
    def capacity(node, depth):
        if node == REMOVED:
            return 0, ()
        if node == LEAF:
            return caps[depth - 1], ()

        children = tuple(capacity(child, depth + 1) for child in node)
        subtotal = sum(c for c, _ in children)
        return (min(caps[depth - 1], subtotal) if depth else subtotal), children

    def visit(node, allocated, depth, maxima):
        _, children = node
        maxima[depth - 1] = max(maxima[depth - 1], allocated)
        if children:
            available = sum(c for c, _ in children)
            for child in children:
                if child[0]:
                    visit(child, allocated * child[0] / available, depth + 1, maxima)

    total, branches = capacity(tree, 0)
    result = []
    for branch in branches:
        if branch[0]:
            maxima = [Fraction(0)] * len(caps)
            visit(branch, Fraction(branch[0], total), 1, maxima)
            result.append(tuple(maxima))
    if len(result) != 2 or sum(values[0] for values in result) != 1:
        raise RuntimeError("Pure 3-power deletion must leave two first-digit branches")
    return tuple(result)


def comparison_laws(branches):
    """Aggregate the branch measures for each extreme depth allocation."""
    height = len(branches[0])
    laws = set()
    for allocation in range(1 << height):
        weights = [Fraction(0)] * (height + 1)
        for index, branch in enumerate(branches):
            previous = branch[0]
            count = 0
            for depth, bound in enumerate(branch):
                if ((allocation >> depth) & 1) == index:
                    weights[count] += previous - bound
                    previous = bound
                    count += 1
            weights[count] += previous
        laws.add(tuple(weights))
    return laws


def branch_comparison(primes, heights, caps, branches):
    laws = comparison_laws(branches)
    states = {1: Fraction(1)}
    loss = Fraction(0)
    for p, a, c in zip(primes, heights, caps):
        sigma = Fraction(p**a - 1, p**a * (p - 1))
        probabilities = [1 - c / p]
        probabilities.extend(c * Fraction(p - 1, p**(e + 1)) for e in range(1, a))
        probabilities.append(c / p**a)
        next_states = defaultdict(Fraction)
        for u, mass in states.items():
            hinge = [max(0, 1 - c + c * sigma * u * (k + 1)) for k in range(len(branches[0]) + 1)]
            loss += mass * max(sum(w * v for w, v in zip(law, hinge)) for law in laws)
            for e, probability in enumerate(probabilities):
                if probability:
                    next_states[u * (e + 1)] += mass * probability
        states = next_states
    return loss


def breakpoint_caps(primes, heights, breakpoints):
    caps = []
    for p, a, t in zip(primes, heights, breakpoints):
        power = p**a
        geometric = (power - 1) // (p - 1)
        cap = Fraction(power, power - t * geometric)
        if not 1 <= cap <= p:
            raise ValueError(f"Invalid breakpoint {t} at prime {p}")
        caps.append(cap)
    return tuple(caps)


def check_geometry(primes, heights):
    capacity_schedules, breakpoints = GEOMETRY_CASES[heights]
    subsequent_caps = breakpoint_caps(primes[1:], heights[1:], breakpoints)
    trees = surviving_trees(heights[0])
    worst = Fraction(0)
    for tree in trees:
        loss = min(
            branch_comparison(primes[1:], heights[1:], subsequent_caps, branch_caps(tree, schedule))
            for schedule in capacity_schedules
        )
        if loss >= 1:
            raise RuntimeError(f"Branch certificate failed for {heights}: {loss}")
        worst = max(worst, loss)
    return len(trees), worst


def ordinary_schedules(primes, heights):
    rank = len(primes)
    yield tuple(Fraction(n, 1_000) for n in COMMON_CAPS[:rank])
    if rank <= len(ALTERNATE_CAPS):
        yield tuple(Fraction(n, 1_000) for n in ALTERNATE_CAPS[:rank])

    if rank == 8:
        for t in (5, 6):
            yield breakpoint_caps(primes, heights, (1, 1, 2, 4, t, 8, 9, 12))
    if rank in (9, 10):
        for t in (4, 5, 6):
            yield breakpoint_caps(primes, heights, (1, 1, 2, 4, t, 8, 8, 12, 16, 16)[:rank])


def main():
    available_primes = odd_primes_for_limit(BOUND_WITH_RANK_NINE - 1)
    geometry_checked = set()
    for rank in range(1, len(available_primes) + 1):
        primes = available_primes[:rank]
        limit = (SELF_CONTAINED_BOUND if rank < 9 else BOUND_WITH_RANK_NINE) - 1
        count = 0
        for value, heights in maximal_profiles(primes, limit):
            count += 1
            if heights in GEOMETRY_CASES:
                tree_count, loss = check_geometry(primes, heights)
                geometry_checked.add(heights)
                print(f"LCM {value}: {tree_count} tree shapes, largest verified loss {loss}")
            elif not any(comparison_loss(primes, heights, caps) < 1 for caps in ordinary_schedules(primes, heights)):
                raise RuntimeError(f"Ordinary certificate failed for {value} and profile {heights}")
        print(f"rank {rank:2}: {count:4} profiles")

    if geometry_checked != GEOMETRY_CASES.keys():
        raise RuntimeError("Some branch certificates were never used")
    print(f"Self-contained: any odd distinct covering has LCM >= {SELF_CONTAINED_BOUND}.")
    print(f"Using the rank-nine theorem: any odd distinct covering has LCM >= {BOUND_WITH_RANK_NINE}.")


if __name__ == "__main__":
    main()
