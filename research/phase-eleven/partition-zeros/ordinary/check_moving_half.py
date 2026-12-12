"""Exact algebra behind the moving phase and inversion of the first row.

Formal symbols are sparse polynomials over Q. No saddle approximation,
root test or numerical extrapolation is used to decide an analytic limit.
"""
from fractions import Fraction as Q
from math import comb


class Poly(dict):
    @classmethod
    def of(cls, x):
        return x if isinstance(x, cls) else cls({(): Q(x)}) if x else cls()

    def __add__(self, x):
        out = Poly(self)
        for key, a in self.of(x).items():
            out[key] = out.get(key, 0)+a
            if not out[key]:
                del out[key]
        return out

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.items()})

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return (-self) + x

    def __mul__(self, x):
        out = Poly()
        for k, a in self.items():
            for m, b in self.of(x).items():
                out += Poly({tuple(sorted(k+m)): a*b})
        return out

    __rmul__ = __mul__

    def __truediv__(self, x):
        return self * Q(1, x)

    def __pow__(self, n):
        assert type(n) is int and n >= 0
        out = Poly.of(1)
        for _ in range(n):
            out *= self
        return out

    def trunc(self, symbol, n):
        return Poly({k: a for k, a in self.items() if k.count(symbol) <= n})


def variables(names):
    return [Poly({(x,): Q(1)}) for x in names.split()]


# Moving phase. e=1/sqrt(r), delta is signed. The primary and
# secondary corrections have the same tilt coefficient at first order.
delta, e, v, g, pi, L, f, m = variables("delta e v g pi L f m")
phase = delta+v*e/2
assert (phase**2-e*phase).trunc("e", 1) == delta**2+e*delta*(v-1)
assert 2*e*g*pi**2/2 == e/2*(2*pi)**2*g/2
# At the stationary v=L the cost of the relevant exponential is epsilon.
assert not ((L-1)+1-L)
assert not (-(L-1)+1-(2-L))
# Under v shift w, f represents exp(-w), m represents d_*.
w, u = variables("w u")
t = m-Q(3, 2)-u+w
assert t**2+t-m**2+2*m*f == 2*m*(-u-1+w+f)+(w-1-u)**2-Q(1, 4)
# Match the fourth order term. P denotes pi^2 and y the odd-cube offset.
y, P, t, rho, H = variables("y P t rho H")
D = P/6+Q(5, 16)+3*y/2
gap = -3*(2*y-t)+rho+H+(t-1)**2-2-2*P/3
assert gap == (t+Q(1, 2))**2-4*D+rho+H
assert P/12-(Q(1, 4)+P/4)-Q(1, 4) == -Q(1, 2)-P/6
# In this expansion e=1/sqrt(z), z-q=A and t=T*sqrt(z).
# S=s/z^2, so 4b_s^2=S^-3 and 2 Delta_s=T*e*(1-A e^2)/S.
A, T = variables("A T")
S = sum((A*e**2)**k for k in range(4))-T*e**3
one_over_S = sum((1-S)**k for k in range(4)).trunc("e", 4)
assert not (S*one_over_S-1).trunc("e", 4)
twodelta = T*e*(1-A*e**2)*one_over_S
assert (one_over_S**3-1+twodelta**2-2*e**2*twodelta).trunc("e", 3) == (
    (T**2-3*A)*e**2+T*e**3)
# Inversion and counting in blocks of odd integers.
p, a, b = variables("p a b")
assert (p+a)**3-p**3 == 3*p*(p+a)*a+a**3
assert ((p+b)**3-(p+a)**3)/2 == sum(
    comb(3, k)*p**(3-k)*(b**k-a**k)/2 for k in range(1, 4))
for n in range(1, 100):
    assert 3*sum((2*k-1)**2 for k in range(1, n+1)) == n*(4*n*n-1)
print("exact polynomial identities: signed phase, tilt, two moving costs, tangent,")
print("fourth-order match, residual radius series, odd-cube inversion and counting")
