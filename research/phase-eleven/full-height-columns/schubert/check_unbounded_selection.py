"""Exact audit of (2), (11), (13) for the unbounded-selection theorem.

For the polynomial identities p means i*s, so p*p = x*x-1.
Checking more grid values than each variable's degree proves identity.
Finite path checks are a separate sanity check of the mark shifts in (2).
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb


def identities():
    # After clearing r in (13), each polynomial degree in each of x,r,T
    # is at most 7 by the displayed products, including p^2 -> x^2-1.
    for x, r, T in product(range(-4, 5), repeat=3):
        S, h, q = 1 - x*x, 1+T, 1-T

        def mul(u, v):
            a, b = u
            c, d = v
            return a*c - S*b*d, a*d + b*c

        # Coefficient of p equals the average of both branches after
        # dividing by p. The common factor 4T is removed throughout.
        factor = mul((1-r*x, r), mul((2*T*x, h), (2*T*x, h)))
        R = 4*T**3*x*x + h*T*(3-T)*S + (1-r*x)*h*q*q*S
        D = 4*T*x*h - r*(4*T*x*x + h*h*S)
        assert mul(factor, (T*x, -1))[1] == R
        assert factor[1] == D
        assert r*R - (x*r-1)*D == T*x*(
            r*r*(4-q*q*S) + 4*h - 4*(2-T)*h*x*r)
        assert (4-q*q*S) - (2-T)**2*h*x*x == (
            (3-T)*T**2 + (3+2*T-4*T**2+T**3)*S)


def paths(length, x, v):
    # Count by number of positive internal times and first-step flag.
    states = {(0, 0, False): 1}
    for index in range(length):
        following = defaultdict(Fraction)
        for (height, count, first), value in states.items():
            for step, weight in [(-1, 1), (0, x), (1, v)]:
                new = height + step
                if new >= 0:
                    key = (new, count + (new > 0), first or (index == 0 and new > 0))
                    following[key] += weight*value
        states = following
    return {(k, start): w for (h, k, start), w in states.items() if h == 0}


def mark_shifts(n, x):
    v = (x*x-1)/4
    short, old, new = [paths(i, x, v) for i in (n-1, n, n+1)]
    E = sum(short.values())
    # Form the first-return coefficients independently by the Catalan recursion.
    A = [1]
    for k in range(1, n+1):
        A.append(x*A[-1]+v*sum(A[i]*A[k-2-i] for i in range(k-1)))
    C = [0, x] + [v*a for a in A[:-1]]
    powers = [[1] + [0]*n]
    for ell in range(1, n+1):
        powers.append([sum(powers[-1][k-i]*C[i] for i in range(1, k+1))
                       for k in range(n+1)])
    assert E == A[n-1]
    for m in range(1, n):
        j = m+1
        for delta in (0, 1):
            R = sum((comb(k-1, m)+delta*comb(k-1, m-1))*w
                    for (k, first), w in new.items() if first)/v
            D = sum(comb(k, m)*w for (k, _), w in old.items())/v
            assert R == (comb(n, j)+delta*comb(n, j-1))*E - sum(
                powers[ell][n-1]*(comb(n-1-ell, j)+delta*comb(n-1-ell, j-1))
                for ell in range(1, n))
            assert D == sum(powers[ell][n]*comb(n-ell, j-1)
                            for ell in range(1, n+1))/v


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    identities()
    for n in range(3, 13):
        for x in (Fraction(0), Fraction(1, 3), Fraction(4, 5), Fraction(99, 100)):
            mark_shifts(n, x)
    print("Verified polynomial identities (11), (13) and finite mark shifts (2) through rank 12.")
