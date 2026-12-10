"""Certify at least one quarter occupancy for penultimate-height Schubert columns."""

from fractions import Fraction
from math import prod

from check_penultimate_third_selection import (
    bernstein_tensor,
    prefix_numerator,
    split_tensor,
)

LAST_LAYER = 32
MINIMUM_RANK_OFFSET = 34


def prefix_certificate():
    polynomial = prefix_numerator(MINIMUM_RANK_OFFSET, LAST_LAYER, 3, 4)
    shape, tensor = bernstein_tensor(polynomial)
    low_deficit, high_deficit = split_tensor(tensor, shape, 2)
    left, right = split_tensor(low_deficit, shape, 1)
    cells = [high_deficit, left, *split_tensor(right, shape, 2)]
    assert all(min(cell.values()) > 0 for cell in cells)
    return sum(map(len, cells))


def initial_factor(rank):
    return Fraction((rank + 2)*(rank + 3), (rank - 1)**2)*prod(
        Fraction((3*rank - 4*i)*(rank - i + 1), 3*(rank - i - 1)**2)
        for i in range(1, 9)
    )


def absolute_factor(rank, i):
    d = rank - i - 1
    return (Fraction((3*rank - 4*i)*(d + 2), 3*d*d)
            * max(1, Fraction(i, d)))


def tail_certificate():
    assert Fraction(3, 4)*Fraction(16, 14)*Fraction(15, 14)**2 < 1
    assert Fraction(13, 11)*Fraction(30, 13)*(Fraction(12, 11)-Fraction(10, 13)) < 1
    bound = Fraction(5, 4)
    for rank in range(44, 65):
        assert initial_factor(rank)*absolute_factor(rank, 31)*absolute_factor(rank, 32) < bound
    assert initial_factor(65)*absolute_factor(87, 31)*absolute_factor(87, 32) < bound
    assert initial_factor(88) < bound

    deficit = Fraction(3, 4)
    cutoff = LAST_LAYER + 1
    tail_linear = deficit**cutoff*((cutoff + 1)/(1 - deficit) + deficit/(1 - deficit)**2)
    tail_quadratic = deficit**cutoff*(
        cutoff*(cutoff + 1)/(1 - deficit)
        + (2*cutoff + 1)*deficit/(1 - deficit)**2
        + deficit*(1 + deficit)/(1 - deficit)**3
    )
    tail = bound*((5 - 3*deficit)*tail_linear + (2 - deficit)*tail_quadratic)
    assert tail < Fraction(27, 40)
    return tail


def main():
    count = prefix_certificate()
    tail = tail_certificate()
    print(f"Prefix: {count} strictly positive coefficients across four cells.")
    print(f"Uniform absolute tail bound: {tail} < 27/40 < 3/4.")


if __name__ == "__main__":
    main()
