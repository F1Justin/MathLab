"""Exact node signs for selections of seven or eight penultimate-height columns."""

import argparse
from fractions import Fraction
from math import comb, factorial

import check_penultimate_three_four as base

RANK_START = 40
FIRST_LOWER = Fraction(3670492660530, 10**12)
FIRST_UPPER = Fraction(3670492660532, 10**12)
SECOND_LOWER = Fraction(492184, 10000)
SECOND_UPPER = Fraction(492185, 10000)
H_MAX = Fraction(1, (RANK_START + 2)*(RANK_START + 5))


def slope(value):
    return value*(value + 6)/3


def series_partial(value, h, last):
    term = 1
    result = term
    for k in range(1, last + 1):
        term *= -value*(1 - (k - 1)*(k + 2)*h)*Fraction(1, k*(k + 1))
        result += term
    return result


def bernstein_minimum(polynomial):
    power = [row.coefficients.get((0, 0), 0) for row in polynomial.x_coefficients()]
    degree = len(power) - 1
    return min(
        sum(Fraction(comb(row, j), comb(degree, j))*power[j]
            for j in range(row + 1))
        for row in range(degree + 1)
    )


def check_node_bounds():
    h = H_MAX*base.X
    lower = FIRST_LOWER - slope(FIRST_UPPER)*h + 35*h**2
    upper = FIRST_UPPER - slope(FIRST_LOWER)*h + 37*h**2
    lower_minimum = bernstein_minimum(series_partial(lower, h, 13))
    upper_minimum = bernstein_minimum(-series_partial(upper, h, 14))
    assert lower_minimum > Fraction(1, 10**13)
    assert upper_minimum > Fraction(1, 10**13)
    assert FIRST_LOWER - slope(FIRST_UPPER)*H_MAX > 0
    assert FIRST_UPPER + 37*H_MAX**2 < 4
    assert 1 - Fraction(4, 3) + Fraction(16, 24)*(1 - 14*H_MAX) - Fraction(64, 360) > 0

    assert FIRST_UPPER < Fraction(15, 4)
    assert slope(FIRST_UPPER) < 13
    assert 4*H_MAX*(13**2 + 2*Fraction(15, 4)*37
                    + 2*13*37*H_MAX + 37**2*H_MAX**2) < 1
    assert 140 + 8*FIRST_LOWER*slope(FIRST_UPPER) > 487
    assert 148 + 8*FIRST_UPPER*slope(FIRST_LOWER) < 496

    assert series_partial(SECOND_LOWER/4, 0, 16) < 0
    assert series_partial(SECOND_UPPER/4, 0, 17) > 0
    assert SECOND_UPPER*(SECOND_UPPER/3 + Fraction(9, 4)) < 920
    assert 4*FIRST_LOWER > Fraction(19, 5)**2
    assert Fraction(19, 5) + 2*Fraction(157, 50) > 10
    square = Fraction(2*RANK_START + 7, 2)**2
    assert 100*(1 - (Fraction(100, 3) + Fraction(9, 4))/square) > 95


def rank_bernstein_minimum(polynomial, start, step, denominator):
    original_rank, original_denominator = base.RANK_START, base.L
    base.RANK_START, base.L = RANK_START, denominator
    try:
        return base.bernstein_rank_minimum(polynomial, start, step)
    finally:
        base.RANK_START, base.L = original_rank, original_denominator


def check_large_ranks():
    scale = base.L
    z_lower = (4*FIRST_LOWER*scale**2
               - (4*slope(FIRST_UPPER) + 4*FIRST_LOWER**2)*scale + 486)
    z_upper = (4*FIRST_UPPER*scale**2
               - (4*slope(FIRST_LOWER) + 4*FIRST_UPPER**2)*scale + 497)
    for selection in (7, 8):
        polynomial = base.node_polynomial(selection)
        minima = [
            rank_bernstein_minimum(
                polynomial, scale**3 - z_lower, z_lower - z_upper, scale**3),
            rank_bernstein_minimum(
                polynomial, scale**2 - SECOND_LOWER*scale + 920,
                (SECOND_LOWER - SECOND_UPPER)*scale - 920, scale**2),
            rank_bernstein_minimum(polynomial, 0, scale - 95, scale),
        ]
        floors = [value.numerator // value.denominator for value in minima]
        print(f"m={selection}: floors of three Bernstein minima {floors}", flush=True)


def check_small_ranks():
    checked = 0
    for rank_offset in range(7, RANK_START):
        rank = rank_offset + 2
        degree = rank // 2
        empty = [
            Fraction(comb(rank, 2*q)*comb(2*q, q), q + 1)
            for q in range(degree + 1)
        ]
        for selection in (7, 8):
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
                        help="check the exact node brackets and large-rank bands")
    arguments = parser.parse_args()
    check_node_bounds()
    check_large_ranks()
    if not arguments.analytic_only:
        print(f"Exact signed-remainder check: {check_small_ranks()} finite cases.")


if __name__ == "__main__":
    main()
