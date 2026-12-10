"""Exact node signs for selections of three or four penultimate-height columns."""

from collections import defaultdict
from fractions import Fraction
from math import comb, factorial, prod


class Polynomial:
    """A sparse bivariate polynomial in the rank offset and the squared node."""

    def __init__(self, coefficients):
        self.coefficients = {key: value for key, value in coefficients.items() if value}

    @staticmethod
    def cast(value):
        if isinstance(value, Polynomial):
            return value
        return Polynomial({(0, 0): value})

    def __add__(self, other):
        result = defaultdict(int, self.coefficients)
        for degree, coefficient in self.cast(other).coefficients.items():
            result[degree] += coefficient
        return Polynomial(result)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({degree: -value for degree, value in self.coefficients.items()})

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        result = defaultdict(int)
        for (i, j), a in self.coefficients.items():
            for (k, l), b in self.cast(other).coefficients.items():
                result[i + k, j + l] += a * b
        return Polynomial(result)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        return prod([self] * exponent, start=self.cast(1))

    def derivative_x(self):
        return Polynomial({
            (i, j - 1): j * value
            for (i, j), value in self.coefficients.items()
            if j
        })

    def x_coefficients(self):
        degree = max(j for _, j in self.coefficients)
        return [
            Polynomial({(i, 0): value for (i, power), value in
                        self.coefficients.items() if power == j})
            for j in range(degree + 1)
        ]


N = Polynomial({(1, 0): 1})
X = Polynomial({(0, 1): 1})
U = 1 - X
L = (N + 2) * (N + 5)
RANK_START = 40


def raising_step(pair, denominator_power):
    """Apply N+7+2j+x d/dx, increasing the common power of U by one."""
    a, b = map(Polynomial.cast, pair)
    j = denominator_power
    constant = N + 7 + 2*j
    return (
        U * (constant*a + 2*X*a.derivative_x()) + 2*j*X*a - X*N*(N + 7)*b,
        U * (a + (constant + 1)*b + 2*X*b.derivative_x()) + (2*j + 8)*X*b,
    )


def euler_step(pair, denominator_power, offset):
    a, b = map(Polynomial.cast, pair)
    coefficient = N - 2 - 2*offset + N*X + 2*denominator_power*X
    return (
        coefficient*a + 2*X*U*a.derivative_x() - X*N*(N + 7)*b,
        (coefficient + 1 + 7*X)*b + U*a + 2*X*U*b.derivative_x(),
    )


def node_evaluation(pair):
    a, b = pair
    return 4*U*a + (24*X - (N + 1)*(N + 6)*U)*b


def node_polynomial(selection):
    """Clear positive denominators and cancel the common factor U."""
    r = selection - 1
    pair = (Polynomial.cast(1), Polynomial.cast(0))
    numerator = Polynomial.cast(0)
    for j in range(r + 1):
        transformed = pair
        for offset in range(j):
            transformed = euler_step(transformed, j, offset)
        coefficient = (-1)**j * comb(r, j) * factorial(j + 1)
        coefficient *= prod(N - 1 - j - i for i in range(r - j))
        coefficient *= prod(N + 7 + i for i in range(2*j, 2*r))
        value = (N + 2 - selection)*(N + 2)*node_evaluation(transformed)
        value += selection*node_evaluation(euler_step(transformed, j, j))
        numerator += coefficient * U**(r - j) * value
        pair = raising_step(pair, j)

    quotient = defaultdict(int)
    for (i, j), value in numerator.coefficients.items():
        for degree in range(j):
            quotient[i, degree] -= value
    result = Polynomial(quotient)
    assert not (result*U - numerator).coefficients
    return result


def bernstein_rank_minimum(polynomial, affine_start, affine_step):
    """Substitute X=(affine_start+affine_step*t)/L and check 0<=t<=1."""
    coefficients = polynomial.x_coefficients()
    degree = len(coefficients) - 1
    terms = [
        sum(comb(j, i)*coefficients[j]*affine_start**(j-i)
            * affine_step**i*L**(degree-j) for j in range(i, degree + 1))
        for i in range(degree + 1)
    ]
    minima = []
    for row in range(degree + 1):
        bernstein = sum(Fraction(comb(row, j), comb(degree, j))*terms[j]
                        for j in range(row + 1))
        univariate = bernstein.coefficients
        assert univariate and all(j == 0 for _, j in univariate)
        rank_degree = max(i for i, _ in univariate)
        shifted = [
            sum(value*comb(i, j)*RANK_START**(i-j)
                for (i, _), value in univariate.items() if i >= j)
            for j in range(rank_degree + 1)
        ]
        minimum = min(shifted)
        assert minimum > 0, (row, minimum)
        minima.append(minimum)
    return min(minima)


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def time_sum(rank, choices, q):
    coefficient = sum(
        (rank - h)*choose(h - 1, choices)*choose(h - 1, q)
        for h in range(1, rank)
    )
    return Fraction(choose(rank - 2 - q, q)*coefficient, q + 1)


def trim(row):
    while row and row[-1] == 0:
        row.pop()
    return row


def negative_remainder(left, right):
    remainder = left[:]
    while len(remainder) >= len(right):
        ratio = remainder[-1] / right[-1]
        shift = len(remainder) - len(right)
        for i, coefficient in enumerate(right):
            remainder[shift + i] -= ratio * coefficient
        trim(remainder)
    if not remainder:
        return []
    scale = abs(remainder[-1])
    return [-coefficient / scale for coefficient in remainder]


def variations(signs):
    signs = [value for value in signs if value]
    return sum(a*b < 0 for a, b in zip(signs, signs[1:]))


def check_small_ranks():
    checked = 0
    for rank_offset in range(3, RANK_START):
        n = rank_offset + 2
        degree = n // 2
        empty = [Fraction(comb(n, 2*q)*comb(2*q, q), q + 1)
                 for q in range(degree + 1)]
        for m in (3, 4):
            if m > rank_offset:
                continue
            selected = [time_sum(n, m, q) + time_sum(n - 1, m - 1, q)
                        for q in range(degree)]
            chain = [empty, selected]
            while chain[-1]:
                chain.append(negative_remainder(*chain[-2:]))
            chain.pop()
            index = variations(row[-1]*(-1)**(len(row)-1) for row in chain)
            index -= variations(row[0] for row in chain)
            assert index == degree, (n, m, index, degree)
            checked += 1
    return checked


def check_bessel():
    lower = Fraction(1467, 400)
    upper = Fraction(147, 40)

    def partial(z, last):
        return sum((-z)**j / (factorial(j)*factorial(j + 1)) for j in range(last + 1))

    assert partial(lower, 7) > 0 > partial(upper, 6)
    assert 1 - upper/3 + upper**2/24 - upper**3/360 > 0
    square = Fraction(2*RANK_START + 7, 2)**2
    assert Fraction(1467, 100)*(1 - Fraction(143, 20)/square) > Fraction(73, 5)
    assert 36*(1 - Fraction(57, 4)/square) > 30


def main():
    check_bessel()
    for selection in (3, 4):
        polynomial = node_polynomial(selection)
        first = bernstein_rank_minimum(polynomial, L - Fraction(73, 5), Fraction(-1, 10))
        rest = bernstein_rank_minimum(polynomial, 0, L - 30)
        print(f"m={selection}: strictly positive coefficients with minima {first} and {rest}")
    print(f"Exact signed-remainder check: {check_small_ranks()} finite (rank, selection) cases.")


if __name__ == "__main__":
    main()
