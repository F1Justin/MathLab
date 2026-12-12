"""Rational bounds for dense selected sets in adjacent full Schubert rows."""
from fractions import Fraction as Q
from math import comb


def growth(n, j):
    return Q(comb(n + 2, 3), comb(n + 2 - j, 3))


def kernel(ell, j, v_bound):
    return sum(comb(j - a, a) * comb(ell - 1 - j + a, a) * v_bound**a
               for a in range(j // 2 + 1))


def loss(n, m):
    """Bound |R_m / (binom(n,m+1) E) - 1| with z <= 1."""
    return sum(Q(comb(n - 1 - ell, m + 1), 4 * comb(n, m + 1))
               * sum(kernel(ell, j, Q(1, 4)) * growth(n, j + 2)
                     for j in range(ell))
               for ell in range(1, n - m - 1))


def correction(n, m):
    """Bound kappa D / (binom(n,m+1) E) in the only case kappa > 0."""
    return Q(n, n + 3) * sum(
        Q(comb(n - ell, m), comb(n, m + 1)) * sum(
            kernel(ell, j, Q(1, 8))
            * (Q(7, 40) + Q(max(0, j - 2), 2) * growth(n, j + 1))
            for j in range(ell))
        for ell in range(1, n - m + 1))


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions to verify the inequalities")
    inequalities = []
    for n in range(3, 21):
        for m in range(n // 2, n):
            main = 1 - loss(n, m) - correction(n, m)
            extra = 1 - loss(n, m - 1)
            assert main > Q(1, 32) and extra > Q(1, 8), (n, m, main, extra)
            inequalities.append((n, m, main, extra))
    for i in (2, 3):
        n, m, *bounds = min(inequalities, key=lambda row: row[i])
        print(f"minimum {i-1} for ranks 3 to 20 at n={n}, m={m} is {bounds[i-2]}")
    assert 1 - Q(5, 28)*Q(20, 17) - Q(7, 20) - Q(23, 80)*Q(24, 17) > Q(1, 32)
    assert 1 - Q(22*20, 4*17*15) > Q(1, 8)


if __name__ == "__main__":
    verify()
