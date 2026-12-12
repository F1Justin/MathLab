"""Compare both Laguerre symbols with independent Motzkin path counts.

Use only integer and rational arithmetic. The coefficient arrays for a
symbol Q are the derivatives at zero of Q(-z), not its Taylor coefficients.
"""
from fractions import Fraction as F
from math import comb

from check_all_rank_rows import basis, linear, strict
from check_two_terminal_comparison import forced_pair, stripped_middle


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def transform(n, symbol):
    out = []
    for k in range(1 + n // 2):
        a = F(symbol[k] * comb(n - k, k), n - k)
        assert a.denominator == 1
        out.append((a.numerator, basis(n, k)))
    return linear(*out)


def symbols(n, width, short):
    q = n - 1
    v = [comb(width + i + 2, width) for i in range(q + 1)]
    t = F(0)
    d = []
    for j in range(q):
        t = (comb(short + 1, j + 2) + j*t) / (q - j)
        d.append(comb(width, j + 1) * (F(q + 2, j + 1) + F(width + 1, j + 2))
                 + comb(short, j + 2) - 2*t)
        if j and j <= width:
            assert d[j] * comb(width + 2, j + 1) < d[j-1] * comb(width + 2, j + 2)
        if j > width:
            assert d[j] <= 0

    coeff = [(q-i) * sum(c * comb(i, j) for j, c in enumerate(d)) for i in range(q)]
    stripped = []
    forced = []
    for k in range(q + 1):
        def laguerre_sum(w):
            return sum(comb(w+i+2, w)*choose(i+1, k+1) for i in range(q+1))

        def auxiliary(r):
            return sum((q-i)*v[i]*choose(i, r) for i in range(q))

        common = sum((q-i)*v[i]*choose(i+1, k+1) for i in range(q))
        assert common == auxiliary(k) + auxiliary(k+1)
        assert common == (q+width+3)*laguerre_sum(width) - (width+1)*laguerre_sum(width+1)
        forced.append(laguerre_sum(width) + auxiliary(k))
        stripped.append(sum(coeff[i]*choose(i+1, k+1) for i in range(q)))
    return transform(n, forced), transform(q, stripped)


def verify():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for n in range(2, 13):
        for width in (1, 2, 3, 6, 9, 23, 100):
            for short in sorted({0, 1, width//2, width-1, width}):
                forced, stripped = symbols(n, width, short)
                assert forced == forced_pair(n, width)
                assert stripped == stripped_middle(n, width, short)
                strict(forced, stripped, n)
    print("Both symbols and their root order agree with exact Motzkin counts.")


if __name__ == "__main__":
    verify()
