"""Direct Motzkin counts and finite Laurent identities for the forced-prefix proof."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache

from check_all_rank_rows import basis, linear, strict


@lru_cache(None)
def walk(n, k):
    # Force positivity at times 1,...,k. Strip exactly one pair when k > 0.
    states = Counter({(0, 0): 1})
    for i in range(1, n+1):
        out = Counter()
        for (height, up), count in states.items():
            for step in (-1, 0, 1):
                if int(i <= k) <= height+step <= n-i:
                    out[height+step, up+int(step == 1)] += count
        states = out
    pair = int(k > 0)
    return linear(*((count, basis(n-2*pair, up-pair))
                    for (height, up), count in states.items()))


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, p in enumerate(a):
        for j, q in enumerate(b):
            out[i+j] += p*q
    return tuple(out)


def rows(l):
    # Index i in a row of degree j means z^(j-2i).
    a, b = (F(1),), ()
    q, p = (F(1),), ()

    def shift(f, g, k):
        return linear((F(2*k+3, 2*k+6), mul(f, (1, 1))),
                      (F(-k, k+3), (0,)+g))
    for j in range(l+1):
        yield a, q
        if j < l:
            b, a = a, shift(a, b, j)
            p, q = q, shift(q, p, j-l-3)


def fourier(l, ref):
    limit = F(4*(l+1), l+4)
    H = ()
    for m, (a, q) in enumerate(rows(l)):
        if 2*m >= l:
            break
        H = linear((1, (0,)+H), (F(1, 4), mul(mul(a, q), (-1, 2, -1))))
        assert H == H[::-1] and sum(H) == 0
        assert max(H[:m+1]) < 0 < 2*H[m+1] < limit
        if l == 2*m+1:
            mid = [0]*(l+2)
            mid[m+1] = 1
            assert H == linear((limit/2, mid), (-limit/2, ref))


def check(n):
    l = n-2
    interlacer = walk(n-1, 0)
    strict(walk(n, 0), interlacer, n)
    partial = ()
    for k in range(n-1, 0, -1):
        partial = linear((1, partial), (1, mul(walk(k-1, 0), walk(n-k-1, 0))))
        assert partial == walk(n, k)
        strict(interlacer, partial, n-1)
        strict(linear((1, walk(n, 0)), (1, mul((-1, 0, 1), partial))),
               interlacer, n)
    fourier(l, list(rows(l+1))[-1][0])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for n in range(2, 41):
        check(n)
    print("Ranks 2..40, all forced prefixes: direct paths, first returns, "
          "negative remainder chains, Laurent signs and midpoint identity verified.")
