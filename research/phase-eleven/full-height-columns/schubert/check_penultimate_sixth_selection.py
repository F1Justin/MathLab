"""Certify at least one sixth occupancy for penultimate-height Schubert columns."""

from fractions import Fraction
from math import comb, lcm, prod

import check_penultimate_half_selection as half
from check_penultimate_third_selection import (
    bernstein_tensor,
    prefix_numerator,
    split_tensor,
)

LAST_LAYER = 32
MINIMUM_RANK_OFFSET = 56
DEFICIT = Fraction(5, 6)
ANGULAR_BANDS = (
    (Fraction(1, 2), Fraction(3, 4), Fraction(3, 4)),
    (Fraction(7, 10), Fraction(4, 5), 4),
    (Fraction(3, 4), Fraction(7, 8), 8),
    (Fraction(6, 7), Fraction(15, 16), 18),
    (Fraction(9, 10), Fraction(31, 32), 35),
    (Fraction(15, 16), Fraction(1), 60),
)


def upper_deficit_interval(tensor, shape):
    """Restrict the scaled deficit to [24/25,1] and rescale by 25**degree."""
    rank_degree, x_degree, t_degree = shape
    upper = {}
    for k in range(rank_degree + 1):
        for i in range(x_degree + 1):
            row = [tensor[k, i, j] for j in range(t_degree + 1)]
            for stage in range(t_degree + 1):
                upper[k, i, t_degree - stage] = row[-1]*25**(t_degree - stage)
                row = [a + 24*b for a, b in zip(row, row[1:])]
    return upper


def prefix_certificate():
    numerator = prefix_numerator(MINIMUM_RANK_OFFSET, LAST_LAYER, 5, 6)
    shape, tensor = bernstein_tensor(numerator)
    upper = upper_deficit_interval(tensor, shape)
    del tensor
    first_half, second_half = split_tensor(upper, shape, 1)
    del upper
    first_quarter, second_quarter = split_tensor(second_half, shape, 1)
    del second_half
    first_eighth, second_eighth = split_tensor(first_quarter, shape, 1)
    third_eighth, fourth_eighth = split_tensor(second_quarter, shape, 1)
    del first_quarter, second_quarter
    fifth_part, sixth_part = split_tensor(fourth_eighth, shape, 1)
    del fourth_eighth

    cells = [
        (first_half, 1, 3),
        (first_eighth, 3, 16),
        (second_eighth, 3, 32),
        (third_eighth, 3, 72),
        (fifth_part, 4, 140),
        (sixth_part, 4, 240),
    ]
    rank = half.N + MINIMUM_RANK_OFFSET - half.MINIMUM_RANK_OFFSET
    denominator = (2**LAST_LAYER*6**(LAST_LAYER + 1)
                   * prod(rank - i for i in range(-1, LAST_LAYER + 1))
                   * prod(rank - i for i in range(LAST_LAYER + 1))**2)
    _, x_degree, t_degree = shape
    scale = (lcm(*(comb(x_degree, i) for i in range(x_degree + 1)))
             * lcm(*(comb(t_degree, j) for j in range(t_degree + 1)))
             * 25**t_degree)
    for cell, subdivisions, margin_in_quarters in cells:
        adjustment = ((margin_in_quarters - 3)*scale*2**(subdivisions*x_degree))//4
        assert all(
            value > adjustment*denominator.get((rank_degree, 0, 0), 0)
            for (rank_degree, _, _), value in cell.items()
        )
    return sum(len(cell) for cell, _, _ in cells)


def absolute_rows(rank, last_layer):
    probabilities = [1]
    denominator = 1
    for j in range(last_layer + 1):
        yield [abs(value) for value in probabilities], denominator
        if j < last_layer:
            probabilities = [
                (rank + q - 2*j)*(probabilities[q] if q <= j else 0)
                + (rank - q + 1)*(probabilities[q - 1] if q else 0)
                for q in range(j + 2)
            ]
            denominator *= 2*(rank-j)


def finite_tail(rank):
    p = int(DEFICIT*rank)
    bands = [
        (lower, [upper.numerator**q for q in range(p + 1)],
         [upper.denominator**q for q in range(p + 1)])
        for lower, upper, _ in ANGULAR_BANDS
    ]
    omega = Fraction(1)
    totals = [Fraction(0) for _ in bands]
    for j, rows in enumerate(zip(absolute_rows(rank, p),
                                 absolute_rows(rank-1, p), strict=True)):
        if j > LAST_LAYER:
            node = Fraction((rank + 2)*(rank + 3), (rank - j)*(rank - j + 1))
            weight = (j + 1)*omega*node*(j + 2 + Fraction(j + 3, 5))
            for i, (lower, positive_powers, denominator_powers) in enumerate(bands):
                mass = max(
                    Fraction(
                        sum(value*positive_powers[q]*denominator_powers[j-q]
                            for q, value in enumerate(row)),
                        denominator*denominator_powers[j],
                    )
                    for row, denominator in rows
                )
                totals[i] += weight*mass/lower
        omega *= Fraction(p - j, rank - 1 - j)
    return totals


def infinite_tail_bound():
    rank = 200
    constant = Fraction((rank + 2)*(rank + 3), (rank - 1)**2)
    constant *= prod(
        Fraction((5*rank - 6*i)*(rank-i+1), 5*(rank-i-1)**2)
        for i in range(1, 15)
    )
    cutoff = LAST_LAYER + 1
    linear = DEFICIT**cutoff*((cutoff + 1)/(1 - DEFICIT) + DEFICIT/(1 - DEFICIT)**2)
    quadratic = DEFICIT**cutoff*(
        cutoff*(cutoff + 1)/(1 - DEFICIT)
        + (2*cutoff + 1)*DEFICIT/(1 - DEFICIT)**2
        + DEFICIT*(1 + DEFICIT)/(1 - DEFICIT)**3
    )
    low = constant*(Fraction(13, 5)*linear + Fraction(6, 5)*quadratic)

    gamma = Fraction(78125, 124416)*Fraction(800, 929)
    assert Fraction(640, 609)**32 < 5
    assert Fraction(300, 97) < Fraction(31, 10)
    assert Fraction(202, 201)**18*gamma < 1
    high = constant*Fraction(31, 10)**4*10*201**3*gamma**33
    return low + high


def tail_certificate():
    for rank in range(MINIMUM_RANK_OFFSET, 200):
        for tail, (_, _, margin) in zip(finite_tail(rank), ANGULAR_BANDS, strict=True):
            assert tail < margin
    assert infinite_tail_bound() < 46
    cutoff = LAST_LAYER + 1
    for _, rho, margin in ANGULAR_BANDS:
        assert 46*((1 + rho)/2)**cutoff/rho < margin


def main():
    count = prefix_certificate()
    tail_certificate()
    print(f"Prefix: {count} strictly positive coefficients across six cells.")
    print("Six angular tail bounds are strictly below their paired prefix margins.")


if __name__ == "__main__":
    main()
