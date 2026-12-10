"""Certify the prefix for at least one third of penultimate-height rows selected."""

from collections import defaultdict
from fractions import Fraction
from math import comb, lcm, prod

import check_penultimate_half_selection as half

LAST_LAYER = 21
MINIMUM_RANK_OFFSET = 23
DEFICIT_NUMERATOR = 2
DEFICIT_DENOMINATOR = 3
ZERO = half.ZERO
ONE = half.ONE
T = half.T


def prefix_numerator(rank_offset, last_layer, deficit_num, deficit_den):
    """Clear denominators of the layer prefix minus three quarters."""
    original = half.N
    rank = original + rank_offset - half.MINIMUM_RANK_OFFSET
    half.N = rank
    try:
        node = half.node_numerators(last_layer)
    finally:
        half.N = original
    common_node = prod(rank - i for i in range(-1, last_layer + 1))
    common_probability = prod(rank - i for i in range(last_layer + 1))**2
    scale = 2**last_layer*deficit_den**(last_layer + 1)
    numerator = -(3*scale//4)*common_node*common_probability
    for shift in (0, 1):
        probabilities = [ONE]
        falling_deficit = ONE
        for j in range(last_layer + 1):
            if j:
                probabilities = half.next_probability_numerators(
                    probabilities, rank - shift, j - 1)
                falling_deficit *= deficit_num*rank*T - deficit_den*(j - 1)
            complementary = prod(
                rank - i for i in range(last_layer + 1) if not shift <= i < shift + j
            )
            weight = ((j + 1)*2**(last_layer - j)
                      * deficit_den**(last_layer + 1 - j - shift)*complementary**2)
            weight *= falling_deficit*(deficit_den - deficit_num*T)**shift
            numerator += weight*sum(
                (probability*node[q + shift] for q, probability in enumerate(probabilities)),
                ZERO,
            )
    return numerator


def bernstein_tensor(polynomial):
    """Convert the two bounded variables, with one positive integer rescaling."""
    shape = tuple(max(degree[axis] for degree in polynomial) for axis in range(3))
    rank_degree, x_degree, t_degree = shape

    def weights(degree):
        scale = lcm(*(comb(degree, j) for j in range(degree + 1)))
        return [
            [comb(i, j)*(scale // comb(degree, j)) for j in range(i + 1)]
            for i in range(degree + 1)
        ]

    wx, wt = weights(x_degree), weights(t_degree)
    in_x = defaultdict(int)
    for (k, i, j), coefficient in polynomial.items():
        for row in range(i, x_degree + 1):
            in_x[k, row, j] += wx[row][i]*coefficient
    in_both = defaultdict(int)
    for (k, row, j), coefficient in in_x.items():
        for column in range(j, t_degree + 1):
            in_both[k, row, column] += wt[column][j]*coefficient
    assert len(in_both) == (rank_degree + 1)*(x_degree + 1)*(t_degree + 1)
    return shape, in_both


def split_tensor(values, shape, axis):
    """De Casteljau at one half, rescaled by 2**degree to retain integers."""
    degree = shape[axis]
    other, last = [dimension for dimension in range(3) if dimension != axis]
    lower, upper = {}, {}
    for i in range(shape[other] + 1):
        for j in range(shape[last] + 1):
            index = [0, 0, 0]
            index[other], index[last] = i, j
            row = []
            for k in range(degree + 1):
                index[axis] = k
                row.append(values[tuple(index)])
            for k in range(degree + 1):
                scale = 2**(degree - k)
                index[axis] = k
                lower[tuple(index)] = row[0]*scale
                index[axis] = degree - k
                upper[tuple(index)] = row[-1]*scale
                row = [a + b for a, b in zip(row, row[1:])]
    return lower, upper


def tail_bound():
    rank = MINIMUM_RANK_OFFSET
    deficit = Fraction(DEFICIT_NUMERATOR, DEFICIT_DENOMINATOR)
    constant = Fraction((rank + 2)*(rank + 3), (rank - 1)**2)
    constant *= prod(
        Fraction((2*rank - 3*i)*(rank - i + 1), 2*(rank - i - 1)**2)
        for i in range(1, 6)
    )
    cutoff = LAST_LAYER + 1
    tail_linear = deficit**cutoff*((cutoff + 1)/(1 - deficit) + deficit/(1 - deficit)**2)
    tail_quadratic = deficit**cutoff*(
        cutoff*(cutoff + 1)/(1 - deficit)
        + (2*cutoff + 1)*deficit/(1 - deficit)**2
        + deficit*(1 + deficit)/(1 - deficit)**3
    )
    return constant*((5 - 3*deficit)*tail_linear + (2 - deficit)*tail_quadratic)


def main():
    polynomial = prefix_numerator(
        MINIMUM_RANK_OFFSET, LAST_LAYER, DEFICIT_NUMERATOR, DEFICIT_DENOMINATOR
    )
    shape, tensor = bernstein_tensor(polynomial)
    low_deficit, high_deficit = split_tensor(tensor, shape, 2)
    cells = (*split_tensor(low_deficit, shape, 1), high_deficit)
    assert all(min(cell.values()) > 0 for cell in cells)
    tail = tail_bound()
    assert tail < Fraction(27, 40)
    print(f"Prefix: {sum(map(len, cells))} strictly positive coefficients across three cells.")
    print(f"Uniform absolute tail bound: {tail} < 27/40 < 3/4.")


if __name__ == "__main__":
    main()
