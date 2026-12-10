"""Verify the finite certificates for a forced first-row Schubert mark."""

from fractions import Fraction
from math import prod

from check_penultimate_half_selection import (
    LAST_LAYER,
    N,
    ONE,
    T,
    ZERO,
    bernstein_minimum,
    next_probability_numerators,
    node_numerators,
)
from check_penultimate_three_four import choose, negative_remainder, variations


def check_moment_boundary():
    factors = [Fraction(1)]
    for step in range(6):
        factors.append(factors[-1] * Fraction(2*step + 1, 8 + step))
    large_rank_bound = sum(factors[:-1]) + factors[-1] * Fraction(31**2, 8)
    assert large_rank_bound < Fraction(9, 4) < Fraction(52, 21)

    margins = []
    for rank in range(3, 13):
        half_rank, parity = divmod(rank, 2)
        end = half_rank + parity
        x_cap = 1 - Fraction(8, (2*rank + 3)**2)
        end_upper = Fraction(1)
        term = Fraction(1)
        for depth in range(12):
            j = end + depth
            term *= x_cap * Fraction(
                (half_rank + j + 2)*(2*depth + 1), 2*(j + 1)*(j + 2)
            )
            end_upper += term if depth < 11 else term/(1 - x_cap)
        needed = Fraction(3*rank*end*(end + 1), rank + 1) / (
            end*(end - 1) + Fraction(3*rank, 2)*x_cap
        )
        margins.append(needed - end_upper)
    assert min(margins) > Fraction(11, 100)
    print(f"Radial boundary: large-rank bound {large_rank_bound}; all ten small ranks have margin > 11/100.")


def prefix_numerator(last_layer):
    node = node_numerators(last_layer)
    common_node = prod(N - i for i in range(-1, last_layer + 1))
    common_probability = prod(N - i for i in range(last_layer + 1))**2
    numerator = -3*2**(2*last_layer - 1)*common_node*common_probability
    whole, shorter = [ONE], [ONE]
    deficit = ONE
    for j in range(last_layer + 1):
        if j:
            whole = next_probability_numerators(whole, N, j - 1)
            deficit *= N*T - 2*(j - 1)
        if j > 1:
            shorter = next_probability_numerators(shorter, N - 1, j - 2)
        layer = (j + 1)*sum(
            (weight*node[q] for q, weight in enumerate(whole)), ZERO
        )
        if j:
            layer -= 2*j*N*sum(
                (weight*node[q + 1] for q, weight in enumerate(shorter)), ZERO
            )
        complement = prod(N - i for i in range(j, last_layer + 1))
        numerator += 2**(2*(last_layer - j))*complement**2*deficit*layer
    return numerator


def first_short_gamma(rank, chosen):
    offset = rank - 2
    return [
        sum(
            Fraction(
                choose(offset - j, chosen) * choose(offset - j, q)
                * ((j + 1)*choose(offset - q, q) - j*choose(offset - 1 - q, q)),
                q + 1,
            )
            for j in range(offset - chosen + 1)
        )
        for q in range(offset//2 + 1)
    ]


def check_small_ranks():
    checked = 0
    for rank in range(3, 16):
        degree = rank//2
        empty = [
            Fraction(choose(rank, 2*q)*choose(2*q, q), q + 1)
            for q in range(degree + 1)
        ]
        for chosen in range(rank - 1):
            chain = [empty, first_short_gamma(rank, chosen)]
            while chain[-1]:
                chain.append(negative_remainder(*chain[-2:]))
            chain.pop()
            left = variations(row[-1]*(-1)**(len(row) - 1) for row in chain)
            right = variations(row[0] for row in chain)
            assert left - right == degree, (rank, chosen)
            checked += 1
    print(f"Small ranks: {checked} marked selections have every exact outward node sign.")


def main():
    check_moment_boundary()
    count, minimum = bernstein_minimum(prefix_numerator(LAST_LAYER))
    tail = Fraction(33, 64)*Fraction(16*17*14, 13**2*11)
    assert tail == Fraction(357, 338) < Fraction(3, 2)
    print(f"Dense prefix: {count} strictly positive coefficients, minimum {minimum}; negative tail at most {tail}.")
    check_small_ranks()


if __name__ == "__main__":
    main()
