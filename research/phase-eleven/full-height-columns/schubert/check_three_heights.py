"""Check the three-height interlacer directly from the last two path heights."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import comb, gcd

from check_all_rank_rows import basis, contribution, linear, strict


def choose(i, j):
    return comb(i, j) if 0 <= j <= i else 0


def physical(n, m, kind):
    # Through time n-2, j includes the penultimate internal time.
    # At time n-1 the height must be 0 or 1.
    coeff = Counter()
    for (h, k, j), count in prefix(n).items():
        for last in (0, 1):
            if abs(h-last) > 1:
                continue
            eligible = j-(h > 0)
            ways = choose(eligible, m)
            if kind in ("one", "two", "mixed"):
                ways += (h > 0)*choose(eligible, m-1)
            if kind in ("one", "mixed"):
                ways += last*choose(eligible, m-1)
            if kind == "one":
                ways += last*(h > 0)*choose(eligible, m-2)
            if ways:
                coeff[k+(last > h)-1] += count*ways
    assert min(coeff) >= 0
    return linear(*((c, basis(n-2, k)) for k, c in coeff.items()))


@lru_cache(None)
def prefix(n):
    layer = Counter({(0, 0, 0): 1})
    for i in range(1, n-1):
        nxt = Counter()
        for (h, k, j), c in layer.items():
            for d in (-1, 0, 1):
                if 0 <= h+d <= n-i:
                    nxt[h+d, k+(d > 0), j+(h+d > 0)] += c
        layer = nxt
    return layer


def mixed_symbol(N, m):
    def p(s, j, k):
        return sum((s+1-i)*choose(i, j)*choose(i+1, k+1) for i in range(s+1))
    out = []
    for k in range(N//2+1):
        a = (F(N+m+2, m)*p(N-1, m-1, k)
             + p(N-3, m-2, k) + p(N-3, m-3, k))
        b = a*comb(N-k, k)/(N-k)
        assert b.denominator == 1
        out.append((b.numerator, basis(N, k)))
    return linear(*out)


def all_short(N, m):
    f = contribution(N, m)
    u = linear((comb(N, m+1), contribution(N, 0)), (-1, contribution(N, m+1)))
    old = physical(N+1, m, "two")
    return linear((2, (0,)+old), (1, f), (1, u))


def verify():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for n in range(4, 26):
        N = n-2
        empty = contribution(n-1, 0)
        for kind, largest in (("one", N+1), ("two", N), ("mixed", N), ("three", N-1)):
            for m in range(1, largest+1):
                d = physical(n, m, kind)
                if kind == "mixed":
                    assert d == mixed_symbol(N, m)
                    if N <= 5 and m >= 2:
                        print("N", N, "m", m, "primitive D", *(a//gcd(*d) for a in d))
                if kind == "three":
                    assert d == all_short(N, m)
                strict(empty, d, n-1)
    print("All four classes checked by integer remainder chains for ranks 4 through 25.")
    print("Mixed symbols and two-step recurrences agree with direct path counts.")


if __name__ == "__main__":
    verify()
