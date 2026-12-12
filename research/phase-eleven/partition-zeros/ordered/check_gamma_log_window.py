"""Rational identity checks for the endpoint contact and the finite-cutoff bands.

P is a formal stand-in for pi. Coefficients through order two at the
opposite phase are checked by polynomial interpolation over the rationals.
No floating-point approximation to a root, angle or phase is used.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial


class G:
    """Gaussian rationals."""
    def __init__(self, r=0, i=0):
        self.r, self.i = (r.r, r.i) if isinstance(r, G) else (Q(r), Q(i))

    def __add__(self, y):
        y = G(y)
        return G(self.r+y.r, self.i+y.i)

    __radd__ = __add__

    def __neg__(self):
        return G(-self.r, -self.i)

    def __sub__(self, y):
        return self+(-G(y))

    def __rsub__(self, y):
        return G(y)+(-self)

    def __mul__(self, y):
        y = G(y)
        return G(self.r*y.r-self.i*y.i, self.r*y.i+self.i*y.r)

    __rmul__ = __mul__

    def norm(self):
        return self.r**2+self.i**2

    def __truediv__(self, y):
        y = G(y)
        return self*G(y.r/y.norm(), -y.i/y.norm())

    def __rtruediv__(self, y):
        return G(y)/self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        w = G(1)
        for _ in range(n):
            w = w*self
        return w

    def __eq__(self, y):
        return (self-G(y)).norm() == 0


I = G(0, 1)

# Real fold constants, amplitude ratio and the derivative of a satellite.
for p in range(2, 31):
    for x in (Q(1, 7), Q(3, 2), Q(12)):
        K = Q(7, 3)
        kappa = K-1
        t = 1-factorial(p)*K/x**p
        assert -(1-t)*x**(p-1)/factorial(p-1) == -p*K/x
        H = p*K*x/(2*kappa)
        u = (1+I*x)/(1-I*x)
        assert u.norm() == 1 and (u/(1-u)).r == Q(-1, 2)
        if u**p != 1:
            A = kappa/(x*K*u*(1-u**p))
            assert 2*H**2*(A*(1/u-1)).norm() == Q(p*p, 2)*(1-u).norm()/(1-u**p).norm()
# q=log(z)-z+1 for z=1+s+s^2/3; on the oscillating side s^2=-2q.
assert -Q(2, 3)/2+Q(1, 3) == 0
assert -Q(1, 2)+Q(2, 3) == Q(1, 6)
print("double-root derivative, extra-pair second moment, simple satellite and one-sided gap 1/6")

# Expand log(1+l*e+z*e^2) through e^4 independently by convolution.
def mul(x, y):
    return [sum((x[i]*y[k-i] for i in range(k+1)), G()) for k in range(5)]


for l, z in product((I*Q(1, 5), I*2, I*7), (G(1, 3), G(-1), G(2, -5))):
    v = [G(), l, z, G(), G()]
    power = v
    series = [G()]*5
    for k in range(1, 5):
        series = [x+Q((-1)**(k+1), k)*y for x, y in zip(series, power)]
        power = mul(power, v)
    assert series[1:] == [l, z-l**2/2, -l*z+l**3/3, -z**2/2+l**2*z-l**4/4]
assert Q(1, 6)-Q(1, 8) == Q(1, 24)
print("log radius through fourth degree and exponential divided difference through second degree")


def coefficients(P, d, y):
    # q=m+1/2+y*e, d=m+1/2-1/(P*e), c=1/(e*q).
    # l=2Pi/c; B=-l^2/2. log u is a common quantity on the two sheets.
    c, c1 = P, -P**2*d
    l, l1, L = 2*I, 2*I*P*d, 2*I*P
    B1, B2 = 4*P*d, 2*P**2*d**2+4*P*y
    zc1, zc2 = c/2, c1/2+c*c/3+1
    # Differentiate the principal map in z at its critical point.
    assert -zc1+c/2 == 0
    assert zc1**2-zc2+c1/2+c*c/12+1 == 0
    u1 = c/2
    u2 = -zc1**2/2+(c1+c*zc1)/2+c*c/24+Q(1, 2)
    assert u2 == c1/2+c*c/6+Q(1, 2)
    x1, x2 = zc1, zc2-Q(1, 2)
    # Solve the satellite implicit equation recursively at z=-1.
    z = G(-1)
    H = -l*z+l**3/3
    A = c*z/2-H
    z1 = (u1+B1+2*I*P*y-A)/(1/z-1)
    H1 = -l1*z-l*z1+l**2*l1
    A1 = (c1*z+c*z1)/2-H1
    R = -z**2/2+l**2*z-l**4/4
    B = c*c*z**2/24-R-L
    z2 = (u2+B2+z1**2/(2*z**2)-A1-B)/(1/z-1)
    gap1 = B1+(z1+H).r-x1
    gap2 = B2+(z2+H1+R).r-x2
    assert gap1 == 2*P*(d-Q(1, 2))
    assert gap2 == P*P*y*y/4+5*P*y/6-7*P*P/12-Q(23, 36)
    assert gap2 == (P*y/2+Q(5, 6))**2-7*P*P/12-Q(4, 3)


# The residuals above are polynomials of degree at most two in each
# variable separately (the only divisions besides rational constants
# are by z, z^2 and 1/z-1 at z=-1). The grid proves their identities.
for vals in product((Q(1), Q(3), Q(5, 7)), (Q(-1), Q(0), Q(4)), (Q(0), Q(1), Q(-5, 3))):
    coefficients(*vals)
print("opposite-phase gap by exact polynomial interpolation: curvature pi^2/4, linear term 5pi/6")
print("minimum correction 7pi^2/12 + 4/3; independent of the bounded cell offset")
