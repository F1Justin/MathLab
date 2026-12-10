"""Exact node signs for selections of nine or ten penultimate-height columns."""

import argparse
from fractions import Fraction
from math import comb

import check_penultimate_three_four as base
from check_penultimate_seven_eight import (
    H_MAX,
    RANK_START,
    bernstein_minimum,
    rank_bernstein_minimum,
    series_partial,
    slope,
)

FIRST_LOWER = Fraction(36704926605309733, 10**16)
FIRST_UPPER = Fraction(36704926605309734, 10**16)
SECOND_LOWER = Fraction(123046140804236509, 10**16)
SECOND_UPPER = Fraction(123046140804236510, 10**16)


def curvature(value):
    return value*(2*value**2 + 63*value + 180)/45


def node_brackets():
    """Cubic brackets in the variable u=L(1-x)/2."""
    return [
        ((FIRST_LOWER, -slope(FIRST_UPPER), curvature(FIRST_LOWER), -104),
         (FIRST_UPPER, -slope(FIRST_LOWER), curvature(FIRST_UPPER), -103), 4),
        ((SECOND_LOWER, -slope(SECOND_UPPER), curvature(SECOND_LOWER), -1375),
         (SECOND_UPPER, -slope(SECOND_LOWER), curvature(SECOND_UPPER), -1370), 200),
    ]


def check_node_bounds(brackets):
    h = H_MAX*base.X
    for (lower, upper, error), (k_lower, k_upper, sign, lo, hi) in zip(
            brackets, [(17, 18, 1, 0, 4), (24, 25, -1, 12, 13)], strict=True):
        u_lower = sum(value*h**i for i, value in enumerate(lower))
        u_upper = sum(value*h**i for i, value in enumerate(upper))
        assert bernstein_minimum(sign*series_partial(u_lower, h, k_lower)) > 0
        assert bernstein_minimum(-sign*series_partial(u_upper, h, k_upper)) > 0
        for endpoint in (lower, upper):
            a, b, c, d = endpoint
            variation = sum(abs(value)*H_MAX**i
                            for i, value in enumerate(endpoint) if i)
            assert lo < a - variation < a + variation < hi
            tail = 4*H_MAX*(2*abs(a*d + b*c) + abs(2*b*d + c*c)*H_MAX
                            + 2*abs(c*d)*H_MAX**2 + d*d*H_MAX**3)
            assert tail < error
    assert 1 - Fraction(4, 3) + Fraction(16, 24)*(1 - 14*H_MAX) - Fraction(64, 360) > 0
    assert 4*FIRST_LOWER > Fraction(19, 5)**2
    assert 4*SECOND_LOWER > Fraction(701, 100)**2
    assert (Fraction(701, 100) + Fraction(157, 50))**2 > 103
    square = Fraction(2*RANK_START + 7, 2)**2
    assert 103*(1 - (Fraction(103, 3) + Fraction(9, 4))/square) > 101


def scaled_z(endpoint, scale, error):
    """Truncate 4u(1-uh) at h^3 and multiply by L^3."""
    a, b, c, d = endpoint
    return (4*a*scale**3 + (4*b - 4*a*a)*scale**2 + (4*c - 8*a*b)*scale
            + 4*d - 8*a*c - 4*b*b + error)


def check_large_ranks(brackets):
    scale = base.L
    bands = []
    for lower, upper, error in brackets:
        z_lower = scaled_z(lower, scale, -error)
        z_upper = scaled_z(upper, scale, error)
        bands.append((scale**4 - z_lower, z_lower - z_upper, scale**4))
    bands.append((0, scale - 101, scale))
    for selection in (9, 10):
        polynomial = base.node_polynomial(selection)
        minima = [rank_bernstein_minimum(polynomial, a, b, d) for a, b, d in bands]
        floors = [value.numerator // value.denominator for value in minima]
        print(f"m={selection}: floors of three Bernstein minima {floors}", flush=True)


def check_small_ranks():
    checked = 0
    for rank_offset in range(9, RANK_START):
        rank = rank_offset + 2
        degree = rank // 2
        empty = [
            Fraction(comb(rank, 2*q)*comb(2*q, q), q + 1)
            for q in range(degree + 1)
        ]
        for selection in (9, 10):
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
    brackets = node_brackets()
    check_node_bounds(brackets)
    check_large_ranks(brackets)
    if not arguments.analytic_only:
        print(f"Exact signed-remainder check: {check_small_ranks()} finite cases.")


if __name__ == "__main__":
    main()
