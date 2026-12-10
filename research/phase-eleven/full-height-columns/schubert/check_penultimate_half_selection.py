"""Certify the penultimate-height prefix uniformly for at least half occupancy."""

from collections import defaultdict
from fractions import Fraction
from math import comb, lcm, prod

LAST_LAYER = 8
MINIMUM_RANK_OFFSET = 14


class Polynomial(dict):
    """Integer powers of the rank offset, squared node and scaled deficit."""

    @classmethod
    def cast(cls, value):
        return value if isinstance(value, cls) else cls({(0, 0, 0): value})

    def __add__(self, other):
        result = defaultdict(int, self)
        for degree, value in self.cast(other).items():
            result[degree] += value
        return Polynomial({degree: value for degree, value in result.items() if value})

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({degree: -value for degree, value in self.items()})

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        result = defaultdict(int)
        for (i, j, k), a in self.items():
            for (l, m, n), b in self.cast(other).items():
                result[i + l, j + m, k + n] += a*b
        return Polynomial({degree: value for degree, value in result.items() if value})

    __rmul__ = __mul__

    def __pow__(self, exponent):
        return prod([self] * exponent, start=self.cast(1))


N = Polynomial({(1, 0, 0): 1, (0, 0, 0): MINIMUM_RANK_OFFSET})
X = Polynomial({(0, 1, 0): 1})
T = Polynomial({(0, 0, 1): 1})
ZERO = Polynomial()
ONE = Polynomial.cast(1)


def node_numerators(last_layer):
    """Express B_0 through B_(last_layer+1) over one positive denominator."""
    numerators = [2*N + 5, (2*N + 3)*X*(2*N + 5) - (N + 3)*(N + 1)]
    for q in range(1, last_layer + 1):
        numerators.append(X*((2*N - 2*q + 3)*numerators[q]
                             - (N - q + 3)*(N - q + 1)*numerators[q - 1]))
    return [
        numerator*prod(N - i for i in range(q, last_layer + 1))
        for q, numerator in enumerate(numerators)
    ]


def next_probability_numerators(previous, rank, stage):
    return [
        (rank + q - 2*stage)*(previous[q] if q <= stage else ZERO)
        + (rank - q + 1)*(previous[q - 1] if q else ZERO)
        for q in range(stage + 2)
    ]


def prefix_numerator(last_layer):
    """Clear denominators from the first layers minus three quarters."""
    node = node_numerators(last_layer)
    common_node = prod(N - i for i in range(-1, last_layer + 1))
    common_probability = prod(N - i for i in range(last_layer + 1))**2
    numerator = -3*2**(2*last_layer - 1)*common_node*common_probability
    for shift in (0, 1):
        probabilities = [ONE]
        falling_deficit = ONE
        for j in range(last_layer + 1):
            if j:
                probabilities = next_probability_numerators(probabilities, N - shift, j - 1)
                falling_deficit *= N*T - 2*(j - 1)
            complementary = prod(
                N - i for i in range(last_layer + 1) if not shift <= i < shift + j
            )
            weight = (j + 1)*2**(2*last_layer + 1 - 2*j - shift)*complementary**2
            weight *= falling_deficit*(2 - T)**shift
            numerator += weight*sum(
                (probability*node[q + shift] for q, probability in enumerate(probabilities)),
                ZERO,
            )
    return numerator


def bernstein_minimum(polynomial):
    rank_degree, x_degree, t_degree = (
        max(degree[axis] for degree in polynomial) for axis in range(3)
    )

    def weights(degree):
        scale = lcm(*(comb(degree, j) for j in range(degree + 1)))
        return scale, [
            [comb(i, j)*(scale // comb(degree, j)) for j in range(i + 1)]
            for i in range(degree + 1)
        ]

    x_scale, wx = weights(x_degree)
    t_scale, wt = weights(t_degree)
    in_x = defaultdict(int)
    for (k, i, j), coefficient in polynomial.items():
        for row in range(i, x_degree + 1):
            in_x[k, row, j] += wx[row][i]*coefficient
    in_both = defaultdict(int)
    for (k, row, j), coefficient in in_x.items():
        for column in range(j, t_degree + 1):
            in_both[k, row, column] += wt[column][j]*coefficient
    count = (rank_degree + 1)*(x_degree + 1)*(t_degree + 1)
    assert len(in_both) == count
    minimum = Fraction(min(in_both.values()), x_scale*t_scale)
    assert minimum > 0
    return count, minimum


def main():
    count, minimum = bernstein_minimum(prefix_numerator(LAST_LAYER))
    tail = Fraction(179, 512)*Fraction(16*17*14, 13**2*11)
    assert tail < Fraction(3, 4)
    print(f"Prefix: {count} strictly positive Bernstein/rank coefficients, minimum {minimum}.")
    print(f"Uniform negative tail bound: {tail} < 3/4.")


if __name__ == "__main__":
    main()
