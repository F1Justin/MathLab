"""Certify at least one fifth occupancy for penultimate-height Schubert columns."""

from fractions import Fraction
from math import comb, lcm, prod

import check_penultimate_half_selection as half
from check_penultimate_third_selection import (
    bernstein_tensor,
    prefix_numerator,
    split_tensor,
)

LAST_LAYER = 32
MINIMUM_RANK_OFFSET = 45
DEFICIT = Fraction(4, 5)


def prefix_certificate():
    numerator = prefix_numerator(MINIMUM_RANK_OFFSET, LAST_LAYER, 4, 5)
    shape, tensor = bernstein_tensor(numerator)
    for _ in range(4):
        _, tensor = split_tensor(tensor, shape, 2)
    first_half, second_half = split_tensor(tensor, shape, 1)
    del tensor
    first_quarter, second_quarter = split_tensor(second_half, shape, 1)
    del second_half
    first_eighth, second_eighth = split_tensor(first_quarter, shape, 1)
    third_eighth, fourth_eighth = split_tensor(second_quarter, shape, 1)
    del first_quarter, second_quarter
    cells = [
        (first_half, 1, 3),
        (first_eighth, 3, 3),
        (second_eighth, 3, 24),
        (third_eighth, 3, 24),
        (fourth_eighth, 3, 120),
    ]
    rank = half.N + MINIMUM_RANK_OFFSET - half.MINIMUM_RANK_OFFSET
    denominator = (2**LAST_LAYER*5**(LAST_LAYER + 1)
                   * prod(rank - i for i in range(-1, LAST_LAYER + 1))
                   * prod(rank - i for i in range(LAST_LAYER + 1))**2)
    _, x_degree, t_degree = shape
    scale = (lcm(*(comb(x_degree, i) for i in range(x_degree + 1)))
             * lcm(*(comb(t_degree, j) for j in range(t_degree + 1)))
             * 2**(4*t_degree))
    for cell, subdivisions, margin_in_quarters in cells:
        adjustment = ((margin_in_quarters - 3)*scale*2**(subdivisions*x_degree))//4
        assert all(
            value > adjustment*denominator.get((rank_degree, 0, 0), 0)
            for (rank_degree, _, _), value in cell.items()
        )
    return sum(len(cell) for cell, _, _ in cells)


def absolute_factor(rank, i):
    d = rank - i - 1
    return (Fraction((4*rank - 5*i)*(d + 2), 4*d*d)
            * max(1, Fraction(i, d)))


def absolute_tail(rank):
    factor = Fraction((rank + 2)*(rank + 3), rank*(rank + 1))
    upper = 0
    for i in range(int(DEFICIT*rank)):
        factor *= DEFICIT*absolute_factor(rank, i)
        j = i + 1
        if j > LAST_LAYER:
            upper += (j + 1)*factor*((5 - 3*DEFICIT) + (2 - DEFICIT)*j)
    return upper


def tail_certificate():
    assert all(absolute_tail(rank) < 13 for rank in range(MINIMUM_RANK_OFFSET, 200))
    rank = 200
    initial_product = Fraction((rank + 2)*(rank + 3), rank*(rank + 1))
    initial_product *= prod(absolute_factor(rank, i) for i in range(12))
    assert Fraction((rank - 26)*(rank - 24), 32*rank) > 4
    assert Fraction(100, 39) < Fraction(8, 3)
    cutoff = LAST_LAYER + 1
    linear = DEFICIT**cutoff*((cutoff + 1)/(1 - DEFICIT) + DEFICIT/(1 - DEFICIT)**2)
    quadratic = DEFICIT**cutoff*(
        cutoff*(cutoff + 1)/(1 - DEFICIT)
        + (2*cutoff + 1)*DEFICIT/(1 - DEFICIT)**2
        + DEFICIT*(1 + DEFICIT)/(1 - DEFICIT)**3
    )
    assert initial_product*((5 - 3*DEFICIT)*linear + (2 - DEFICIT)*quadratic) < 13
    for rho, margin in ((Fraction(4, 5), Fraction(3, 4)),
                        (Fraction(15, 16), Fraction(6)),
                        (Fraction(1), Fraction(30))):
        assert 13*((1 + rho)/2)**cutoff/rho < margin


def main():
    count = prefix_certificate()
    tail_certificate()
    print(f"Prefix: {count} strictly positive coefficients across five cells.")
    print("Three angular tail bounds are strictly below their paired prefix margins.")


if __name__ == "__main__":
    main()
