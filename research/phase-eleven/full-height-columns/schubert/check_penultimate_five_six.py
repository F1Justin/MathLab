"""Exact node signs for selections of five or six penultimate-height columns."""

import argparse
from fractions import Fraction
from math import comb, factorial

import check_penultimate_three_four as base

RANK_START = 94
FIRST_LOWER = Fraction(1468197, 100000)
FIRST_UPPER = Fraction(734099, 50000)


def check_bessel():
    """Check a narrow bracket for the square of the first Bessel zero."""
    lower = FIRST_LOWER / 4
    upper = FIRST_UPPER / 4

    def partial(value, last):
        return sum(
            (-value)**j / (factorial(j)*factorial(j + 1))
            for j in range(last + 1)
        )

    assert partial(lower, 9) > 0 > partial(upper, 10)
    assert 1 - upper/3 + upper**2/24 - upper**3/360 > 0
    assert FIRST_UPPER * (FIRST_UPPER/3 + Fraction(9, 4)) < 105
    assert FIRST_LOWER > Fraction(19, 5)**2
    assert (Fraction(19, 5) + Fraction(157, 50))**2 > 48
    square = Fraction(2*RANK_START + 7, 2)**2
    assert 48*(1 - Fraction(73, 4)/square) > 45


def rank_bernstein_minimum(polynomial, start, step, denominator):
    """Use the shared Bernstein certificate with this band's denominator."""
    original_rank, original_denominator = base.RANK_START, base.L
    base.RANK_START, base.L = RANK_START, denominator
    try:
        return base.bernstein_rank_minimum(polynomial, start, step)
    finally:
        base.RANK_START, base.L = original_rank, original_denominator


def check_large_ranks():
    scale = base.L
    for selection in (5, 6):
        polynomial = base.node_polynomial(selection)
        first = rank_bernstein_minimum(
            polynomial,
            scale**2 - FIRST_LOWER*scale + 105,
            (FIRST_LOWER - FIRST_UPPER)*scale - 105,
            scale**2,
        )
        if selection == 5:
            rest = [rank_bernstein_minimum(polynomial, 0, scale - 45, scale)]
        else:
            rest = [
                rank_bernstein_minimum(polynomial, 0, scale - 70, scale),
                rank_bernstein_minimum(polynomial, scale - 70, 25, scale),
            ]
        print(f"m={selection}: first band minimum {first}; other band minima {rest}",
              flush=True)


def check_small_ranks():
    checked = 0
    for rank_offset in range(5, RANK_START):
        rank = rank_offset + 2
        degree = rank // 2
        empty = [
            Fraction(comb(rank, 2*q)*comb(2*q, q), q + 1)
            for q in range(degree + 1)
        ]
        for selection in (5, 6):
            if selection > rank_offset:
                continue
            selected = [
                base.time_sum(rank, selection, q)
                + base.time_sum(rank - 1, selection - 1, q)
                for q in range(degree)
            ]
            chain = [empty, selected]
            while chain[-1]:
                chain.append(base.negative_remainder(*chain[-2:]))
            chain.pop()
            left = base.variations(row[-1]*(-1)**(len(row)-1) for row in chain)
            right = base.variations(row[0] for row in chain)
            assert left - right == degree, (rank, selection, left - right, degree)
            checked += 1
    return checked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--analytic-only", action="store_true",
                        help="check the rational Bessel and large-rank bounds")
    arguments = parser.parse_args()
    check_bessel()
    check_large_ranks()
    if not arguments.analytic_only:
        print(f"Exact signed-remainder check: {check_small_ranks()} finite cases.")


if __name__ == "__main__":
    main()
