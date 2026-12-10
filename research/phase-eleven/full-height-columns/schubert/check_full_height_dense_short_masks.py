"""Certify the dense height-two short contributions at every rank."""

from fractions import Fraction
from math import prod

from check_full_height_first_short import first_short_gamma
from check_penultimate_half_selection import (
    N,
    ONE,
    T,
    ZERO,
    bernstein_minimum,
    next_probability_numerators,
    node_numerators,
)
from check_penultimate_three_four import choose, negative_remainder, variations


LAST_LAYER = 10


def prefix_numerators():
    last = LAST_LAYER
    node = node_numerators(last)
    common = prod(N - i for i in range(-1, last + 1))*prod(N - i for i in range(last + 1))**2
    double_numerator = -3*2**(2*last - 1)*common
    combined_numerator = double_numerator
    whole, shorter, twice_shorter = [ONE], [ONE], [ONE]
    deficit_after_first = ONE
    for j in range(last + 1):
        if j:
            whole = next_probability_numerators(whole, N, j - 1)
        if j >= 2:
            shorter = next_probability_numerators(shorter, N - 1, j - 2)
            deficit_after_first *= N*T - 2*(j - 1)
        if j >= 3:
            twice_shorter = next_probability_numerators(twice_shorter, N - 2, j - 3)

        complement = prod(N - i for i in range(j, last + 1))
        factor = 2**(2*(last - j))*complement**2
        first = (j + 1)*sum(
            (weight*node[q] for q, weight in enumerate(whole)), ZERO
        )
        if j == 0:
            combined_numerator += factor*first
            continue
        second = 2*j*N*sum(
            (weight*node[q + 1] for q, weight in enumerate(shorter)), ZERO
        )
        third = 4*(j - 1)*N*(N - 1)*sum(
            (weight*node[q + 2] for q, weight in enumerate(twice_shorter)), ZERO
        )
        double_numerator += factor*(2*N*deficit_after_first)*(first - second)
        combined_numerator += factor*(N*T*deficit_after_first)*(2*first - second - third)
    return double_numerator, combined_numerator


def empty_gamma(rank):
    return [
        Fraction(choose(rank, 2*q)*choose(2*q, q), q + 1)
        for q in range(rank//2 + 1)
    ]


def assert_outward(empty, contribution):
    chain = [empty, contribution]
    while chain[-1]:
        chain.append(negative_remainder(*chain[-2:]))
    chain.pop()
    negative_infinity = variations(row[-1]*(-1)**(len(row) - 1) for row in chain)
    at_zero = variations(row[0] for row in chain)
    assert negative_infinity - at_zero == len(empty) - 1


def check_small_ranks():
    double_count = 0
    combined_count = 0
    for rank in range(4, 16):
        empty = empty_gamma(rank)
        offset = rank - 2
        subtract = empty_gamma(offset)
        for chosen in range(offset + 1):
            first = first_short_gamma(rank, chosen)
            shifted = first_short_gamma(rank - 1, chosen)
            double = [
                marked - choose(offset, chosen)*subtraction
                for marked, subtraction in zip(first, subtract, strict=True)
            ]
            if chosen < offset:
                assert_outward(empty, double)
                double_count += 1
            else:
                assert not any(double)
            combined = [
                a + b + (shifted[q] if q < len(shifted) else 0)
                for q, (a, b) in enumerate(zip(first, double, strict=True))
            ]
            assert_outward(empty, combined)
            combined_count += 1
    print(f"Small ranks: {double_count} double and {combined_count} height-two combined selections.")


def main():
    for kind, numerator in zip(("Double", "Height two"), prefix_numerators(), strict=True):
        count, minimum = bernstein_minimum(numerator)
        print(f"{kind}: {count} strict prefix coefficients, minimum {minimum}.")
    tail = max(Fraction(91, 256), Fraction(361, 1024))*Fraction(16*17*14, 13**2*11)
    assert tail < Fraction(3, 4)
    print(f"Both negative tails at most {tail} < 3/4.")
    check_small_ranks()


if __name__ == "__main__":
    main()
