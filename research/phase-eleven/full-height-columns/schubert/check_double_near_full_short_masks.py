"""Exact outward signs for the three short masks with two near-full columns."""

from collections import Counter
from fractions import Fraction
from math import factorial, prod

import check_penultimate_three_four as base


N, X, U, L = base.N, base.X, base.U, base.L


def denominator_product(shifts):
    return prod((N + shift)**power for shift, power in shifts.items())


class RankRatio:
    """A polynomial numerator over a product of positive rank factors."""

    def __init__(self, numerator, shifts=()):
        self.numerator = base.Polynomial.cast(numerator)
        self.shifts = Counter(shifts)

    @staticmethod
    def cast(value):
        return value if isinstance(value, RankRatio) else RankRatio(value)

    def __add__(self, other):
        other = self.cast(other)
        common = self.shifts | other.shifts
        left = self.numerator * denominator_product(common - self.shifts)
        right = other.numerator * denominator_product(common - other.shifts)
        return RankRatio(left + right, common)

    __radd__ = __add__

    def __neg__(self):
        return RankRatio(-self.numerator, self.shifts)

    def __sub__(self, other):
        return self + -self.cast(other)

    def __mul__(self, other):
        other = self.cast(other)
        return RankRatio(self.numerator * other.numerator, self.shifts + other.shifts)

    __rmul__ = __mul__


def jacobi_parameter_two_rows():
    # Numerators of x^q A_(N+1-q)^(2) in the A_n', x A_n basis.
    rows = [
        (base.Polynomial.cast(1), base.Polynomial.cast(0)),
        ((N + 5)*X, -L),
    ]
    for q in (1, 2):
        k = N + 1 - q
        rows.append(tuple(
            X * ((2*k + 5)*a - (k + 5)*(k + 1)*b)
            for a, b in zip(rows[-1], rows[-2])
        ))
    return rows


def normalized_jacobi_term(rows, q, parameter_steps):
    k = N + 1 - q
    a, b = rows[q]
    for d in range(parameter_steps):
        alpha = 2 + d
        c = k + 2*alpha + 1 - q
        scale = 2*alpha + 2
        a, b = (
            scale*(U*(c*a + 2*X*a.derivative_x() + X*b) + (4 + 2*d)*X*a),
            scale*(U*((c + 1)*b + 2*X*b.derivative_x()) + 2*d*X*b - L*a),
        )
    assert all(power_x >= 1 for _, power_x in a.coefficients)
    a_div_x = base.Polynomial({
        (power_n, power_x - 1): value
        for (power_n, power_x), value in a.coefficients.items()
    })
    return RankRatio(
        4*U**(2 - parameter_steps)*a_div_x,
        [5, *range(2 - q, 2), *range(6 - q, 6 - q + 2*parameter_steps)],
    )


def choose_two(size):
    return Fraction(1, 2)*size*(size - 1)


def choose_rank_plus(rank, increment):
    return Fraction(1, factorial(increment))*prod(
        rank + i for i in range(1, increment + 1)
    )


def three_masks(shortened):
    rows = jacobi_parameter_two_rows()

    def forced_first(rank_shift):
        capacity = N - rank_shift + 1 - int(shortened)
        rank = N - rank_shift
        terms = [choose_two(capacity), capacity, base.Polynomial.cast(1)]
        result = RankRatio(0)
        for j, placements in enumerate(terms):
            coefficient = (-1)**j*choose_rank_plus(rank, j + 1)*placements
            result += normalized_jacobi_term(rows, 1 + rank_shift, j)*coefficient
        if shortened:
            for j, placements in enumerate((rank - 1, base.Polynomial.cast(1))):
                coefficient = (-1)**j*choose_rank_plus(rank - 1, j + 1)*placements
                result += normalized_jacobi_term(rows, 2 + rank_shift, j)*coefficient
        return result

    first = forced_first(0)
    b0 = RankRatio(2*N + 5, [1])
    b1 = b0*RankRatio((2*N + 3)*X, [0]) - RankRatio(N + 3, [0])
    if shortened:
        difference = (b0*choose_two(N - 1) + b1*(N - 2))*U**3
    else:
        difference = b0*choose_two(N)*U**3
    combined = 2*first - difference + forced_first(1)
    return first, combined, first - difference


def main():
    base.check_bessel()
    for shortened in (False, True):
        label = "penultimate" if shortened else "full"
        for mask, ratio in zip(("first", "combined", "double"), three_masks(shortened)):
            polynomial = ratio.numerator
            first = base.bernstein_rank_minimum(polynomial, L - Fraction(73, 5), Fraction(-1, 10))
            rest = base.bernstein_rank_minimum(polynomial, 0, L - 30)
            print(f"{label}, {mask}: first band minimum {first}, other nodes {rest}")


if __name__ == "__main__":
    main()
