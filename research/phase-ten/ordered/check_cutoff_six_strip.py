"""Exact one-variable beta-slice cosine bound at cutoff six."""

from fractions import Fraction as Q
from math import comb, factorial


def lower_polynomial(m=5, width=Q(11, 2)):
    # The coefficient of b^h in the integrated fourteenth-degree cosine minorant.
    degree = 14 + 2 * m
    coeff = [Q(0) for _ in range(degree + 1)]
    for k in range(8):
        trig = (-1)**k * width**(2 * k) / factorial(2 * k)
        for l in range(m + 1):
            weight = trig * (-1)**l * comb(m, l) / (2 * k + 2 * l + 1)
            power = 2 * (m - l)
            for h in range(power + 1):
                coeff[2 * k + 2 * l + h] += (
                    weight * comb(power, h) * (-1)**h * 2**(power - h)
                )
    return coeff


def initial_bernstein(coeff):
    # Change b=(1+t)/2; convert its ordinary powers to Bernstein coefficients.
    degree = len(coeff) - 1
    powers = [
        sum(coeff[k] * Q(comb(k, h), 2**k) for k in range(h, degree + 1))
        for h in range(degree + 1)
    ]
    return [
        sum(powers[h] * Q(comb(i, h), comb(degree, h)) for h in range(i + 1))
        for i in range(degree + 1)
    ]


def certify(coeff, depth=0):
    if min(coeff) > Q(1, 1000):
        return 1, depth, min(coeff)
    if depth == 8:
        raise ArithmeticError(("sixth-cutoff strip", min(coeff)))
    row = coeff
    left, right = [row[0]], [row[-1]]
    while len(row) > 1:
        row = [(a + b) / 2 for a, b in zip(row, row[1:])]
        left.append(row[0])
        right.append(row[-1])
    lo = certify(left, depth + 1)
    hi = certify(right[::-1], depth + 1)
    return lo[0] + hi[0], max(lo[1], hi[1]), min(lo[2], hi[2])


if __name__ == "__main__":
    leaves, depth, lower = certify(initial_bernstein(lower_polynomial()))
    print(f"cutoff=6, doubled-strip=11, leaves={leaves}, depth={depth}, lower={lower}")
