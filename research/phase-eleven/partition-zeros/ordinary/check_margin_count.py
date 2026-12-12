"""Rational and formal checks for the count of failed corrections.

The transcendental transform and the uniform remainder bounds are analytic.
"""
from fractions import Fraction as Q
from math import factorial


for p in range(3, 81):
    unit = [0]+[1]*p
    equal = [0]+[Q(p**(p-k), factorial(p-k)) for k in range(1, p+1)]
    for a in (unit, equal, [0]+[Q(k*k+2, k+3) for k in range(1, p+1)]):
        d = [Q()]+[a[k]*Q(1, factorial(k-1)) for k in range(1, p+1)]
        # p (R+1) g - (R+p) Dg + (p-1)(R+1) by shifts.
        P = [Q(p-1), Q(p-1)]+[Q()] * p
        for k in range(1, p+1):
            P[k+1] += (p-k)*d[k]
            P[k] += p*(1-k)*d[k]
        assert P[:2] == [p-1, p-1] and P[-1] == 0
        for l in range(1, p):
            numer = l*a[p-l]-p*a[p-l+1]
            assert P[p-l+1] == numer*Q(1, factorial(p-l-1))
        if a == equal:
            assert not any(P[2:])
        E1 = P[p]/(p*p*d[p])
        assert E1 == Q(p-1, p)*(Q(1, p)*a[p-1]/a[p]-1)
        if a == equal:
            b = a[:]
            for k in range(1, p):
                b[k] = a[k]+1
                l = p-k
                coeff = (p-k)*b[k]/factorial(k-1)-p*k*b[k+1]/factorial(k)
                assert coeff == l*Q(1, factorial(k-1))
                if l == 2:
                    E2 = coeff/(p*p*d[p])
                    assert E2 == (p-1)*(p-2)*(2*b[p-2]/(p*p*b[p])-1)
                b[k] = a[k]
    for l in range(2, p+1):
        assert p-2+Q(3, 2)*(1-l) == Q(3, 2)*(Q(2*p-1, 3)-l)
for k in range(1, 75):
    y, cot = Q(k, 25), Q(24-k, 13)
    u = y*cot
    du = cot-y*(1+cot*cot)
    # y(log Z)' = pi H'.
    assert 1-y*cot-y*du == (1-u)**2+y*y == 1-u-y*du
    r = Q(k, 26)
    if r == 1:
        continue
    s = r*r
    # v=t^2. Integral of the two partial fractions in t.
    t = Q(k+2, 43)
    assert t*t/((t*t+s)*(t*t+1)) == (1/(t*t+1)-s/(t*t+s))/(1-s)
    assert (1-s/r)/(1-s) == 1/(1+r)
print("short-weight cancellation polynomial through p=80, all orders of cancellation")
print("first and second margin coefficients, rank exponent, Lambert and partial-fraction identities")
