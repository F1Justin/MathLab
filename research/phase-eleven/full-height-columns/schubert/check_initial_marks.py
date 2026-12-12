"""Integer interval proof for the initial marks with one free height.

Endpoint signs certify every nominated bracket. Each pair (a,b)
denotes the entire closed interval [a/2**256,b/2**256].
"""
from fractions import Fraction as F
from math import cos, pi, sin, factorial, prod

from check_all_rank_rows import linear, lower, strict
from check_forced_prefix import mul, walk

D = 1 << 256
ONE = (D, D)
ZERO = (0, 0)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def sub(a, b):
    return a[0]-b[1], a[1]-b[0]


def times(a, b):
    p = (a[0]*b[0], a[1]*b[1], a[0]*b[1], a[1]*b[0])
    return min(p)//D, -(-max(p)//D)


def scale(a, k, d=1):
    assert k >= 0 and d > 0
    return a[0]*k//d, -((-a[1]*k)//d)


def values(n, x):
    a = [ONE, x]
    for j in range(1, n):
        v = sub(scale(times(x, a[j]), 2*j+3), scale(a[j-1], j))
        a.append(scale(v, 1, j+3))
    return a


def nominate(n, k):
    angle = pi*(k+.25)/(n+1.5)
    for _ in range(6):
        x, s = cos(angle), sin(angle)
        a, b = 1., 0.
        for i in range(n):
            w = i*b/(i+3)
            a, b = x*a-s*w, s*a+x*w
        angle += a/(n*b)
    center = round(D*cos(angle))
    # Tighten by Newton steps at dyadic points, then verify both endpoints.
    for _ in range(2):
        f = values(n, (center, center))
        delta = f[-1][0]*(D*D-center**2)//(n*(D*f[-2][0]-center*f[-1][0]))
        center -= delta
    width = D >> 144
    return center-width, center+width


def signs(n):
    previous = D
    count = 0
    for k in range(1, (n-1)//2+1):
        x = nominate(n-1, k)
        left, right = x
        assert 0 < left < right < previous
        previous = left
        lsign = values(n-1, (left, left))[-1]
        rsign = values(n-1, (right, right))[-1]
        assert lsign[1] < 0 < rsign[0] or rsign[1] < 0 < lsign[0]
        a = values(n, x)
        v = scale(sub(times(x, x), ONE), 1, 4)
        w = [ZERO, ZERO]
        g = [ZERO, ZERO]
        b = [ZERO, ZERO]
        for j in range(2, n+1):
            w.append(sub(a[j], times(x, a[j-1])))
            g.append(sub(w[j], times(v, a[j-2])))
            b.append(sub(a[j], times(a[2], a[j-2])))
        for m, seq in [(1, w), (2, g), (2, b)]:
            acc = ZERO
            for j in range(m+1, n):
                acc = add(acc, sub(seq[n], times(seq[j], a[n-j])))
                # Use a sign comparison without rounding a tiny product to zero.
                assert (acc[0] > 0 and a[n][0] > 0) or (acc[1] < 0 and a[n][1] < 0)
                count += 1
    return count


def descent(n, s):
    def build(m):
        w = F(1)
        u = walk(m, 1)
        for j in range(2, m):
            w *= (j-1+s)/(j-1)
            cut = mul(walk(j, 1), walk(m-j, 0))
            u = linear((1, u), (w, walk(m, 1)), (-w, cut))
        return mul(u, (-1, 0, 1))

    p, q = build(n), build(n-1)
    assert lower(p, n) == linear((2*(n+s), q))
    # Clear denominators separately before the integer Euclidean chain.
    a = linear((1, walk(n, 0)), (5, p))
    b = linear((n-2, walk(n-1, 0)), (5*(n+s), q))

    def clear(f):
        from math import lcm
        d = lcm(*(v.denominator for v in f))
        return tuple(int(d*v) for v in f)
    strict(clear(a), clear(b), n)


def constants():
    y = F(93, 50)**2
    lower5 = sum((-y)**k/(factorial(k)*factorial(k+1)) *
                 (1 if k%2 else prod(1-F((2*h+3)**2, 4*96**2)
                                      for h in range(k))) for k in range(6))
    assert lower5 > 0
    c = F(95, 98)
    # 0.468 (1-(1-x^2)/(4c)) > 0.425 (3+x)/4 on the real line.
    a, b = F(468, 1000), F(425, 1000)
    assert a-a/(4*c)-3*b/4 > b*b*c/(16*a)
    t = F(68, 10)
    for w, goal in [(F(41, 100), F(109, 100)), (F(59, 100), F(108, 100))]:
        m = 96*w
        gap = 1-F(3, 4)/(w*t)**2*m/(m-1)
        factor = 1/(1-F(1, 4)/m**2)
        bound = (1+F(3, 192))**2/gap if w < F(1, 2) else 1+F(9, 4)/(w*t)**2/gap
        assert gap > 0 and factor*bound < goal**2
    assert a*F(109, 100)*F(196, 100) < 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    constants()
    print("Jacobi lower bound, short and long energy factors checked.")
    print("Ranks 3..95, all positive nodes, all heights, marks {1}, {1,2}, {2}:",
          sum(signs(n) for n in range(3, 96)), "strict interval signs.")
    for n in range(3, 25):
        for s in map(F, (-1, "-2/3", "-1/5", 0)):
            descent(n, s)
    print("Ranks 3..24: exact horizontal deletion and endpoint interlacing checked.")
