"""Integer certificate for the Schubert width condition (n-1)/2."""
from fractions import Fraction
from math import comb, lcm, prod


def largest_coefficient_ratio(n):
    degree = n + 24
    cap = (n - 3) // 2
    common = lcm(*(comb(n - j, 3) for j in range(n - 2)))
    total = prod(3*n + 1 - 2*i for i in range(n - 1))
    scale = 32 * total * 4**cap * common
    weights = [total]
    for i in range(n - 1):
        divisor = 3*n + 1 - 2*i
        assert weights[-1] % divisor == 0
        weights.append(weights[-1] // divisor * 2 * (n - i))
    coefficients = [0] * (degree + 1)
    for j in range(n - 2):
        growth = comb(n + 2, 3) * (common // comb(n - j, 3))
        for a in range(j // 2 + 1):
            weight = sum(weights[ell + 1] * comb(ell - 1 - j + a, a)
                         for ell in range(j + 1, n - 1))
            base = weight * growth * comb(j - a, a) * 4**(cap - a)
            # u^(j-2a) (1+2u)^a (1+u)^(degree-j-4) times the quartic below.
            for r in range(a + 1):
                first = base * comb(a, r) * 2**r
                for s in range(degree - j - 3):
                    term = first * comb(degree - j - 4, s)
                    d = j - 2*a + r + s
                    for t, c in enumerate((8, 32, 44, 24, 3)):
                        coefficients[d + t] += c * term
    for j, value in enumerate(coefficients):
        assert 50 * value < 49 * scale * comb(degree, j), (n, j)
    return max((Fraction(v, scale * comb(degree, j)), n, j)
               for j, v in enumerate(coefficients))


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions to verify the inequalities")
    maximum, rank, degree = max(largest_coefficient_ratio(n) for n in range(3, 41))
    print(f"Maximum at rank {rank}, degree {degree} equals {maximum}")
    ratio = prod(Fraction(3 * (41 - j) * (43 - j), (40 - j) * (124 - 2*j))
                 for j in range(9))
    assert ratio < Fraction(69, 50)
    assert Fraction(69, 50) * Fraction(17, 24) < Fraction(49, 50)
    print(f"Large-rank product at 41 equals {ratio}")


if __name__ == "__main__":
    verify()
