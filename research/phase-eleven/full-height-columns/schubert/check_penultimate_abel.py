"""Spot checks of both residue reductions and the Abel tail constants, over Q."""

from fractions import Fraction as Q
from math import comb, factorial, prod
import sys


def up(x, k):
    return prod((x + i for i in range(k)), start=Q(1))


def down(x, k):
    return prod((x - i for i in range(k)), start=Q(1))


def check(n, m):
    L, e = divmod(n, 2)
    B, D = L + e + Q(3, 2), L + Q(1, 2)
    assert n >= 69 and 1 <= m <= n // 6
    a = n + 2 * e

    # The two coefficient multipliers before taking residues.
    def full(p):
        return sum((-1)**j * comb(n + 1, m - j) * comb(n + j, j)
                   * up(2, j) * up(p + B, j) / (up(B, j) * up(p + 2, j))
                   for j in range(m + 1))

    def forced(p):
        return Q((n - 1) * (L - p), L) * sum(
            (-1)**j * comb(n - 1, m - 1 - j) * up(n, j) * (j + 2)
            * up(B + p, j) / (up(B, j) * up(p + 2, j + 1))
            for j in range(m))

    weights, loss = {}, {}
    tail = Q(0)
    for k in range(m, 0, -1):
        h = m - k
        P = (factorial(m - 1) * up(n + 1, k) * down(B - 2, k) * down(D, h)
             / (up(B, m) * factorial(k)**2 * (k + 1) * factorial(h)))
        linear = m * (k + 1) - a * h
        rho = (Q((n - 1) * n * (L + k + 1), L * (n + k - 1) * (n + k))
               * (B + m - 1) * (D - h) / ((B - 2) * D))
        weights[k] = P * linear
        loss[k] = P * rho * (linear + 2 * h)
        assert tail >= Q(n, 2) * h * P
        previous = tail + weights[k]
        if k >= 2:
            assert k * (k + 1) * (k + 2) * tail * 6 < (
                n * (L + k + 2) * (L + e - Q(1, 2) - k) * previous)
        tail = previous
    assert tail > 0
    # The difference from p=0 kills the constant at infinity. The common
    # denominator has degree m, so m+1 distinct evaluations suffice.
    for multiplier, values, sign in ((full, weights, -1), (forced, loss, 1)):
        base = multiplier(0)
        for p in range(1, m + 1):
            assert multiplier(p) - base == sign * sum(
                v * k * (k + 1) * (Q(1, p + k + 1) - Q(1, k + 1))
                for k, v in values.items())
    print(f"n={n} m={m} rational identities and tails verified")


if __name__ == "__main__":
    assert not sys.flags.optimize
    for case in [(69, 1), (69, 11), (70, 11), (72, 12), (101, 16)]:
        check(*case)
