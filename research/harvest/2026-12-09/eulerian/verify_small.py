#!/usr/bin/env python3
"""Independent finite check with Worpitzky's coefficients and exact Sturm chains."""

from functools import reduce
from math import comb, gcd


def trim(coefficients):
    while coefficients and coefficients[-1] == 0:
        coefficients.pop()
    return coefficients


def primitive(coefficients):
    coefficients = trim(coefficients)
    if not coefficients:
        return []
    common = reduce(gcd, coefficients, 0)
    return [coefficient // common for coefficient in coefficients]


def signed_remainder(left, right):
    """Return a positive multiple of the rational polynomial remainder."""
    rest = list(left)
    right_lead = right[-1]
    right_sign = 1 if right_lead > 0 else -1
    while len(rest) >= len(right):
        offset = len(rest) - len(right)
        scale = right_sign * rest[-1]
        rest = [abs(right_lead) * coefficient for coefficient in rest]
        for index, coefficient in enumerate(right):
            rest[index + offset] -= scale * coefficient
        rest = primitive(rest)
    return rest


def remainder_chain(polynomial, divisor):
    if not divisor:
        return [polynomial]
    chain = [polynomial, primitive(divisor)]
    while True:
        remainder = signed_remainder(chain[-2], chain[-1])
        if not remainder:
            return chain
        chain.append([-value for value in remainder])


def variations(values):
    nonzero = [component > 0 for component in values if component]
    return sum(left != right for left, right in zip(nonzero, nonzero[1:]))


def index_on_negative_axis(polynomial, divisor):
    chain = remainder_chain(polynomial, divisor)
    assert len(chain[-1]) == 1, "polynomials have a common root"
    negative_infinity = [(-1)**(len(row)-1)*row[-1] for row in chain]
    at_zero = [row[0] for row in chain]
    return variations(negative_infinity) - variations(at_zero)


def shifted_eulerian(n, j):
    return sum((-1)**h * comb(n+1, h) * (j-h)**n for h in range(j))


def main():
    limit = 33
    triangle = [
        [shifted_eulerian(n, j) for j in range(1, n + 1)]
        for n in range(1, limit + 1)
    ]
    previous = []
    for n, row in enumerate(triangle, start=1):
        coefficients = [
            sum(row[j - 1] * triangle[j - 1][k - 1] for j in range(k, n + 1))
            for k in range(1, n + 1)
        ]
        reversed_double_sum = [0] * n
        for a in range(1, n + 1):
            for b in range(1, n + 2 - a):
                reversed_double_sum[a + b - 2] += row[a - 1] * triangle[n - a][b - 1]
        assert coefficients[::-1] == reversed_double_sum, n
        derivative = [index * coefficient for index, coefficient in enumerate(coefficients) if index]
        assert index_on_negative_axis(coefficients, derivative) == n - 1, n
        if previous:
            # A maximal index forces the preceding row to agree in sign with
            # the current derivative at every root of the current polynomial.
            assert index_on_negative_axis(coefficients, previous) == n - 1, n
        previous = coefficients
    print(f"Worpitzky construction, exact reciprocal double sum and Sturm count agree for rows 1 through {limit}.")
    print(f"Signed Cauchy indices certify every strict adjacent comparison through {limit}.")


if __name__ == '__main__':
    main()
