"""One-column Jacobi interlacer, Fourier signs and sharp weighted descent."""
from fractions import Fraction as F
from math import lcm

from check_all_rank_rows import linear, lower, strict
from check_forced_prefix import mul, rows, walk


def cuts(n):
    return [linear((1, walk(n, 0)), (-1, mul(walk(j, 0), walk(n-j, 0))))
            for j in range(1, n)]


def profile(parts, s):
    weights = [1]
    for j in range(1, len(parts)):
        weights.append(F(j+s, j+1)*weights[-1])
    return linear(*zip(weights, parts))


def laurent(n):
    forward = [a for a, q in rows(n-1)]
    reverse = [q for a, q in rows(n-2)]
    c = F(n-1, n+2)
    a = 4*c*F(n*(n+1), (n+3)*(n+4))
    b = 4*c*F(n+1, n+4)*F(2*n+3, n+3)-2*c
    assert n*c/2 > b
    h = ()
    for j in range(2, (n+1)//2):
        term = mul(mul(forward[j], reverse[j-2]), (-1, 2, -1))
        h = linear((1, (0,)+h), (F(1, 4), term))
        assert len(h) == 2*j+1 and h == h[::-1] and sum(h) == 0
        assert min(h[j:j+2]) > 0 > max(h[j+2:])
        assert 4*h[j+1] < c*j and 2*h[j]+4*h[j+1] < a
        if n == 2*j+1:
            one = [0]*len(h)
            one[j] = 1
            rhs = linear((a/2, one), (-a/2, forward[n-1]),
                         (b/8, (0,)*(j-1)+(1, -2, 1)))
            assert rhs == h


def verify(n):
    col = cuts(n)
    prev = cuts(n-1)
    total = ()
    for c in col:
        total = linear((1, total), (1, c))
        strict(linear((1, walk(n, 0)), (1, total)), walk(n-1, 0), n)
        rev = total[::2] if n%2 == 0 else total[1::2]
        assert sum(rev) == 0
        p = list(total)
        for i in range(len(p)-1, 1, -1):
            p[i-2] += p[i]
        assert p[:2] == [0, 0]
        strict(walk(n-1, 0), tuple(p[2:]), n-1)
    laurent(n)
    for s in (-1, F(-1, 2), 0, F(2, 3), 1):
        f, g = profile(col, s), profile(prev, s)
        assert lower(f, n) == linear((2*(n+s), g))
        new = linear((1, walk(n, 0)), (3, f))
        old = linear((n-2, walk(n-1, 0)), (3*(n+s), g))
        scale = lcm(*(v.denominator for v in new+old))
        strict(tuple(int(scale*x) for x in new),
               tuple(int(scale*x) for x in old), n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for n in range(3, 41):
        verify(n)
    print("Ranks 3..40: all heights and short Fourier expansions, midpoint formulas,"
          " five descent parameters and boundary interlacings checked.")
