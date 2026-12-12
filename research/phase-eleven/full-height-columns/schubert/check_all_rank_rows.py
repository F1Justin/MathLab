"""Small exact cross-check of rectangular Schubert row extensions.

Count Motzkin paths directly, distinguishing the last internal time.
All degree-s homogeneous polynomials are multiplied by 2**s.
"""
from collections import Counter
from functools import lru_cache
from math import comb, gcd, prod


def linear(*terms):
    p = [0] * max((len(f) for a, f in terms), default=0)
    for a, f in terms:
        for i, b in enumerate(f):
            p[i] += a*b
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)


def lower(f, rank):
    p = [0] * (rank+2)
    for i, a in enumerate(f):
        if i:
            p[i-1] += i*a
        p[i+1] += (rank-i)*a
    return linear((1, p))


def strict(f, g, rank):
    """Euclidean chain with negative remainders and positive scaling."""
    assert len(f) == rank+1 and f[-1] > 0
    while rank:
        assert len(g) == rank and g[-1] > 0, (rank, f, g)
        while len(f) >= len(g):
            f = linear((g[-1], f), (-f[-1], (0,)*(len(f)-len(g))+g))
        scale = gcd(*f)
        f, g = g, tuple(-a//scale for a in f)
        rank -= 1


@lru_cache(None)
def paths(s):
    # (height, up-steps, positive times); record final descent separately.
    counts = Counter({(0, 0, 0): 1})
    for i in range(1, s):
        nxt = Counter()
        for (h, k, j), c in counts.items():
            for d in (-1, 0, 1):
                if 0 <= h+d <= s-i:
                    nxt[h+d, k+(d == 1), j+(h+d > 0)] += c
        counts = nxt
    return counts


@lru_cache(None)
def basis(s, k):
    # (2x)^(s-2k) (x^2-1)^k
    p = [0] * (s+1)
    for j in range(k+1):
        p[s-2*j] = (-1)**j * comb(k, j) * 2**(s-2*k)
    return tuple(p)


@lru_cache(None)
def contribution(s, m, marked=False):
    # Marked counts only choices of m times that use the last internal time.
    if m < 0 or m >= s or (marked and not m):
        return ()
    coeff = Counter()
    for (h, k, j), c in paths(s).items():
        if not marked or h:
            coeff[k] += c * comb(j-marked, m-marked)
    return linear(*((c, basis(s, k)) for k, c in coeff.items()))


def component(s, m):
    if not 0 <= m < s:
        return ()
    return linear(*((c*comb(j-1, m), basis(s-1, k-1))
                    for (h, k, j), c in paths(s+1).items() if h))


def check_rank(s):
    for m in range(s+2):
        f = contribution
        assert lower(f(s, m), s) == linear(
            (2*(s+m), f(s-1, m)), (2*(m-1), f(s-1, m-1)))
        r = component(s, m)
        assert r == linear((comb(s, m+1), f(s-1, 0)), (-1, f(s-1, m+1)))
        assert lower(r, s-1) == linear(
            (2*(s+m), component(s-1, m)), (2*m, component(s-1, m-1)))


def check_row(s, weights, active):
    # active[m] sums a(S)*delta(S) over |S|=m. Both arrays have one scale.
    old = linear(*((a, contribution(s, m)) for m, a in enumerate(weights)))
    new = linear(*((a, contribution(s+1, m)) for m, a in enumerate(weights)),
                 *((b-a, contribution(s+1, m, True))
                   for m, (a, b) in enumerate(zip(weights, active))))
    diff = linear(*((a, component(s, m)) for m, a in enumerate(weights)),
                  *((b, component(s, m-1)) for m, b in enumerate(active)))
    assert new == linear((2, (0,)+old), (1, (0, 0)+diff), (-1, diff))
    strict(old, diff, s)
    strict(new, old, s+1)


def verify():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for s in range(2, 13):
        check_rank(s)
        for w in range(9):
            weights = [comb(w, m) for m in range(w+1)]
            for e in range(w+1):
                active = [a-comb(w-e, m) for m, a in enumerate(weights)]
                check_row(s, weights, active)
            r = min(w, s-1)
            u, v = (r, r-1) if r >= 2 else (23, 1)
            top = [a*u**m*v**(w-m) for m, a in enumerate(weights)]
            down = [(s+1+m)*a+m*b for m, (a, b)
                    in enumerate(zip(top, top[1:]+[0]))]
            for m in range(r):
                assert top[m]*down[m+1] >= down[m]*top[m+1]
            if w == r and r >= 2:
                assert top[r-1]*down[r] == down[r-1]*top[r]
            for e in range(w+1):
                active = [(a-comb(w-e, m))*u**m*v**(w-m)
                          for m, a in enumerate(weights)]
                check_row(s, top, active)
        # Column i has weight i/6, and delta(S) = max(S union {0})/6.
        weights, active = [0]*7, [0]*7
        for mask in range(64):
            subset = [i+1 for i in range(6) if mask & (1 << i)]
            m = len(subset)
            a = prod(subset)*6**(6-m)
            weights[m] += 6*a
            active[m] += max(subset, default=0)*a
        check_row(s, weights, active)
    print("Direct paths, Jacobi descent and strict row interlacing verified")
    print("ranks 2..12, widths 0..8, all extensions at unit and boundary weights, plus weighted six-column rows")


if __name__ == "__main__":
    verify()
