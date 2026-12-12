"""Rational bounds used in circle-split.md. No partition row is generated."""

from fractions import Fraction as Q
from math import factorial


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def atan_bounds(d):
    # An even number of terms in atan(1/d) gives a lower bound.
    low = sum(Q((-1) ** k, (2 * k + 1) * d ** (2 * k + 1)) for k in range(12))
    return low, low + Q(1, 25 * d**25)


def cosine(t):
    check(abs(t) < 8, "cosine argument")
    return sum((-1) ** k * t ** (2 * k) / factorial(2 * k) for k in range(21))


def weights(j):
    w = Q(1)
    for s in range(1, j + 1):
        yield s, w
        w *= Q(5 * (j - s), 6 * j)


def main():
    pi = Q("3.14159265359")
    lo5, hi5 = atan_bounds(5)
    lo239, hi239 = atan_bounds(239)
    check(pi - Q(1, 10**12) < 16 * lo5 - 4 * hi239, "lower pi bound")
    check(16 * hi5 - 4 * lo239 < pi, "upper pi bound")
    error = Q(29, 12 * 10**12) + Q(8**42, factorial(42))
    check(error < Q(3, 10**12), "cosine remainder including pi")

    for j in range(9, 20):
        delta = Q(0)
        for s, w in weights(j):
            u = pi * (j - s) / (12 * j)
            delta += w * (cosine(29 * u) - cosine(5 * u) - 2 * error)
        check(j * delta > Q(8, 100), f"angle gap at j={j}")
        print(f"j={j}  Delta > {int(1000 * delta)}/1000")

    m0, m1, m2 = [sum(w * s**k for s, w in weights(20)) for k in range(3)]
    ratio = m2 / (20 * m1)
    check(ratio == (6 * m0 / m1 - 1) / 5 < Q(211, 1000), "moment at j=20")
    check(2 * Q("3.14") * (Q(".96") - Q("4.46") * ratio) > Q(".11"),
          "uniform tail")
    check(Q("10.8") ** 8 / factorial(8) > 4500, "first integer interval")
    print("j=20  M2/(20 M1) < 211/1000")


if __name__ == "__main__":
    main()
