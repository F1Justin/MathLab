"""Exact test for the derivative-corrected Bell comparisons in RealRooted #1773.

Pure Python. Coefficients ascend. The search terminates at the first row
not certified, or at the selected bound. A rational witness W<0 proves
failure even of weak proper position. An unresolved tie is never counted.
"""
from math import comb, gcd
from fractions import Fraction as F
from hashlib import sha256
from argparse import ArgumentParser


def primitive(a):
    while a and not a[-1]:
        a.pop()
    if not a:
        return []
    g = gcd(*a)
    return [v//g for v in a]


def negrem(a, b):
    assert b[-1] > 0
    r = a[:]
    while len(r) >= len(b):
        m = len(r)-len(b)
        g = gcd(r[-1], b[-1])
        f, l = b[-1]//g, r[-1]//g
        r = [v*f for v in r]
        for i, v in enumerate(b):
            r[m+i] -= l*v
        while r and not r[-1]:
            r.pop()
    return primitive([-v for v in r])


def strict(a, b):
    # a << b. In the chain b,a,-rem(b,a),... require every leading
    # coefficient positive with no skipped degrees below a.
    assert len(a) <= len(b) <= len(a)+1 and min(a[-1], b[-1]) > 0
    while len(a) > 1:
        r = negrem(b, a)
        if len(r) != len(a)-1 or r[-1] <= 0:
            return False
        b, a = a, r
    return True


def evaluate(p, t):
    # Value and first derivative multiplied by den(t)^degree.
    h, d = t.numerator, t.denominator
    y, dy, scale = p[-1], 0, 1
    for a in reversed(p[:-1]):
        scale *= d
        y, dy = y*h+scale*a, dy*h+d*y
    return y, dy


def witness(a, b):
    # Search near the rightmost zero. The signed Wronskian is the certificate,
    # so this search requires no hypothesis about which zero was approached.
    lo, hi = F(0), F(2*a[0], a[1])
    for k in range(520):
        x = hi if k == 0 else (lo+hi)/2
        y, dy = evaluate(a, -x)
        z, dz = evaluate(b, -x)
        if y*dz < z*dy:
            print("x =", -x, "scaled W =", y*dz-z*dy, flush=True)
            print("A =", a)
            print("B =", b)
            return True
        if y > 0 and k == 0:
            hi = F(a[0], a[1])
            for _ in range(256):
                if evaluate(a, -hi)[0] < 0:
                    break
                hi *= F(17, 16)
        elif y > 0:
            lo = x
        else:
            hi = x
    return False


def insert(rows, j):
    n, p = len(rows)-1, j-1
    out = [0]*(1+(n+1)//j)
    for i, v in enumerate(rows[n]):
        out[i] = (i+1)*v
    for h in range(1, min(p, n+1)):
        c = comb(n, h)
        for i, v in enumerate(rows[n-h]):
            out[i] += c*v
    if n >= p:
        c = comb(n, p)
        for i, v in enumerate(rows[n-p]):
            out[i+1] += c*v
    rows.append(out)


def search(limit, selected):
    rows, checks = {}, sha256()
    for n in range(1, limit+1):
        bad = []
        for j in ([selected] if selected else range(3, n+3)):
            table = rows.setdefault(j, [[1]])
            while len(table) < n+3:
                insert(table, j)
            a, b, c = table[n:n+3]
            q = [(j-1)*v for v in b]
            for i, v in enumerate(a):
                q[i] -= i*v
            assert min(q) > 0
            checks.update((str((n, j, a, q, c))+"\n").encode("ascii"))
            for label, left, right in (("left", a, q), ("right", q, c)):
                if strict(left, right):
                    continue
                print("first non-strict test:", label, "j =", j, "n =", n)
                assert witness(left, right), "inconclusive: need an exact tie or other witness"
                bad.append((j, label))
        if bad:
            print("all earlier comparisons strict; first failures", n, bad)
            print("trace sha256", checks.hexdigest())
            return
        if not n % 20:
            print("through", n, "strict", flush=True)
    print("all strict through", limit, "trace sha256", checks.hexdigest())


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--limit", type=int, default=160)
    parser.add_argument("--threshold", type=int, default=0)
    args = parser.parse_args()
    assert args.threshold == 0 or args.threshold >= 3
    print("threshold", args.threshold or "all >= 3", "row limit", args.limit)
    search(args.limit, args.threshold)
