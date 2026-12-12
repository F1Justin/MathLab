"""Exact rational checks of the deformed-exponential and fold constants."""
from fractions import Fraction as F
from math import comb, factorial

q = F(61, 100)
assert q*sum(F(1, 2**k*factorial(k)) for k in range(4)) > 1
bound = q/(1-q)+q**2/(1-q**2)+q**3/((1-q)*(1-q**3))
assert bound < 3
print("3 + L_1 >=", 3-bound, "at b=1")


def coeff(n, k):
    return comb(n, k)*(-1)**k*q**comb(k, 2) if 0 <= k <= n else F()


for n in range(1, 41):
    for k in range(n+1):
        assert coeff(n, k) == coeff(n-1, k)-q**(k-1)*coeff(n-1, k-1)
        assert (k+1)*coeff(n, k+1) == -n*q**k*coeff(n-1, k)
        assert -comb(k, 2)*coeff(n, k) == -F(k*(k-1), 2)*coeff(n, k)
for c in map(F, (1, 3, 4)):
    for b in (F(1), F(4, 7)):
        for d in (F(-3, 8), F(1, 9), F()):
            for L in (F(-5, 4), F(17, 8)):
                # Cancellation of the saddle displacement in the margin.
                assert (c-d)/(4*b)+(2*d+1+L)/(8*b) == (2*c+1+L)/(8*b)
print("Jensen recurrence and derivatives, cancellation of quadratic displacement")


def product(a, b):
    return [sum(a[h]*b[k-h] for h in range(k+1)) for k in range(3)]


def plus(a, b):
    return [x+y for x, y in zip(a, b)]


def scale(a, c):
    return [v*c for v in a]


unit = [F(1), F(), F()]
for p in range(3, 61):
    # u = 1/a. Verify N(R_f)=n through u^2 and the inverse series for m_f.
    R = [F(1), F(1), F(p-3, 2)]
    powR = [unit]
    for k in range(p):
        powR.append(product(powR[-1], R))
    for e in (F(0), F(p-1), F(5, 7)):
        for f in (F(0), F((p-1)*(p-2)), F(4, 3)):
            n = [F(1), e, f]
            g, gprime, second = [F()]*3, [F()]*3, [F()]*3
            for k in range(3):
                mon = [F()]*3
                mon[k] = n[k]
                term = product(mon, powR[p-k])
                g = plus(g, term)
                gprime = plus(gprime, scale(product(mon, powR[p-k-1]), p-k))
                second = plus(second, scale(term, p-k-1))
            assert plus(n, product(gprime, [0, 1, -1])) == g
            m = [F(1, p), -(p*(p-1)-e)/p**2,
                 (p*p*(p-1)-(p-1)*e*e+2*p*f)/p**3]
            assert product(m, plus(n, second)) == n
            if e == p-1:
                assert m[1] == -F((p-1)**2, p**2)
    # Normalized leading even and odd terms of sin(y)/y and cos(y).
    s = F(1, 2)-F(1, 6)
    assert s == F(1, 3) and s+F(1, 6) == F(1, 2)
    assert 2*s*F(p-1, p) == F(2*(p-1), 3*p)
print("real fold, reciprocal margin, ordinary correction and Airy scaling constants")
