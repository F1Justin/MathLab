"""Cutoff three. Exact integer elimination on the unit shape interval."""
import json
from hashlib import sha256
from math import comb, factorial

import flint
from flint import fmpz, fmpz_poly as Poly

if not __debug__:
    raise RuntimeError("Assertions are required")


def rows(a, last):
    # P_m = a^(m-1) R_m(6x/a^2).
    x = Poly([0, 1])
    p = [None, Poly([1]), Poly([1+2*a]), Poly([(1+a)*(2+4*a), 6])]
    for m in range(3, last):
        b = comb(m, 2)
        p.append((a+m)*p[m]+(a+1)*x*p[m].derivative()
                 + (m*a**2+b*a)*p[m-1]
                 + b*x*(6*a*p[m-2]+(6*x-a**2)*p[m-2].derivative()))
    return p


def interpolate(values):
    # Return D! times the polynomial with these samples at integers 0..D.
    d = len(values)-1
    first = []
    while values:
        first.append(values[0])
        values = [v-u for u, v in zip(values, values[1:])]
    result = Poly([first[d]])
    f = fmpz(1)
    for i in reversed(range(d)):
        f *= i+1
        result = result*Poly([-i, 1]) + f*first[i]
    assert f == factorial(d)
    return result


def check(n, m):
    d, e = n//3, m//3
    D = e*(n-1)+d*(m-1)-2*d*e
    values = []
    for a in range(D+2):
        p = rows(a, m)
        assert p[n].degree() == d and p[m].degree() == e
        values.append(p[n].resultant(p[m]))
    poly = interpolate(values[:-1])
    assert poly(D+1) == factorial(D)*values[-1]
    # D! (D-j)! times coefficient j of (1+u)^D poly(u/(1+u)).
    f = [fmpz(factorial(i)) for i in range(D+1)]
    scaled = Poly([poly[i]*f[D-i] for i in range(D+1)]) * Poly([f[-1]//v for v in f])
    sign = 1 if scaled[0] > 0 else -1
    assert all(sign*scaled[j] > 0 for j in range(D+1)), (n, m)
    digest = sha256((' '.join(str(scaled[j]) for j in range(D+1))+'\n').encode()).hexdigest()
    print(json.dumps(dict(n=n, m=m, D=D, sign=sign, scaled_sha256=digest)), flush=True)


if __name__ == '__main__':
    print("python-flint", flint.__version__, flush=True)
    for n in range(3, 40):
        for shift in (1, 2, 3):
            check(n, n+shift)
