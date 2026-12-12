"""Outward dyadic intervals for the marks {1,3} and {1,2,3}.

Only the guesses for bracketing depend on floating point. This file
uses check_initial_marks for the same interval arithmetic at 640 bits.
"""
from fractions import Fraction as F
from math import cos, pi, sin, factorial, prod

import check_initial_marks as jac
from check_initial_marks import add, sub, scale, times, values, ZERO

D = jac.D = 1 << 640
ONE = jac.ONE = (D, D)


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
    # Point approximations need no rigorous error analysis.
    for _ in range(4):
        a, b = D, center
        for i in range(1, n):
            a, b = b, ((2*i+3)*center*b//D-i*a)//(i+3)
        center -= b*(D*D-center**2)//(n*(D*a-center*b))
    width = D >> 333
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
        xv = times(x, v)
        s13, s123 = [ZERO]*4, [ZERO]*4
        for j in range(4, n+1):
            w = sub(a[j], times(x, a[j-1]))
            t = times(xv, a[j-3])
            s13.append(sub(w, scale(t, 2)))
            s123.append(sub(sub(w, t), times(v, a[j-2])))
        for seq in (s13, s123):
            acc = ZERO
            # Also certify the initial term with no further choice.
            assert min(seq[n][0], a[n][0]) > 0 or max(seq[n][1], a[n][1]) < 0
            for j in range(4, n):
                acc = add(acc, sub(seq[n], times(seq[j], a[n-j])))
                assert min(acc[0], a[n][0]) > 0 or max(acc[1], a[n][1]) < 0
                count += 1
    return count


def constants():
    upper6 = sum(F((-4)**k, factorial(k)*factorial(k+1)) *
                 (1 if k%2 == 0 else prod(1-F((2*h+3)**2, 4*224**2)
                                          for h in range(k))) for k in range(7))
    assert upper6 < 0
    c = F(223, 226)
    assert (1/c-1)*F(9, 32)+F(3, 222)/(8*c) < F(".006")
    assert F(23, 32)-F(".006") > F(".712")
    for q, t, goal, p in [(F(".55"), F("3.7"), F("1.14"), True),
                          (F(".5"), F("11.2"), F("1.08"), False)]:
        m = 224*q
        gap = 1-F(3, 4)/(q*t)**2*m/(m-1)
        factor = 1/(1-F(1, 4)/m**2)
        bound = (1+F(3, 448))**2/gap if p else 1+F(9, 4)/(q*t)**2/gap
        assert gap > 0 and factor*bound < goal**2
    for b, k, bound in [(".741", ".45", "1.58"), (".707", ".50", "1.70"),
                        (".64", ".59", "1.96")]:
        b, d = F(b), F(".993")
        assert b*b < 1-F(k) and d*d < 1-F(3, 224)
        assert 2 < F(bound)*b*d*(b+d)
    assert (1+F(".86")/2)**2*(F(".50")-F(3, 448)) > 1
    assert F("1.09")*F(".86")/2 < F(".47")
    assert F("1.224")**2 < F("1.5")
    for t, alpha, bound in [("11.2", "1.224", ".420"), ("16", "1.224", ".280"),
                            ("56", "1", ".094")]:
        t = F(t)
        assert F(3, 224)+12/t**2+F("4.24")/(t*F(alpha)) < F(bound)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    constants()
    print("Outer zero, energy constants, short averages and long tails verified.")
    print("Ranks 4..223, all positive nodes, marks 13 and 123, all initial signs and",
          sum(signs(n) for n in range(4, 224)), "strict prefix signs.")
