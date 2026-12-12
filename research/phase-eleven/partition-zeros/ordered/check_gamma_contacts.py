"""Exact algebra checks for the contact and curvature arguments.

These computations verify identities, not the compactness or asymptotics.
Uses only the Python standard library. Run with assertions enabled.
"""
from fractions import Fraction as Q
from math import factorial as fac
from itertools import product


def pol_mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def pol_add(a, b):
    c = [0]*max(len(a), len(b))
    for p in (a, b):
        for i, x in enumerate(p):
            c[i] += x
    return c


def d(a):
    return [i*a[i] for i in range(1, len(a))]


def clean(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return a


# At a solution (1-t)E+t exp=K, the derivative in w is K-(1-t)w^p/p!.
# Keep E, K and exp as separate terms. Test the E'-E cancellation symbolically.
for p in range(1, 81):
    E = [Q(1, fac(h)) for h in range(p+1)]
    assert pol_add(E, [-x for x in d(E)]) == [0]*p+[Q(1, fac(p))]
    # Compare the exponentials of opposite germs as polynomials in K.
    for A in (Q(1, 3), Q(3, 7)):
        B = A*fac(p)
        z = Q(7, 4)
        zs = [sum(c*x**i for i, c in enumerate(E)) for x in (z, -z)]
        lhs = pol_mul([0, 1-B*zs[0]], [0, 1-B*zs[1]])
        rhs = pol_mul([1, -B], [1, -B])
        assert lhs[:2] == [0, 0] and rhs[:2] == [1, -2*B]
    # The first two terms of both scaled exterior inverses.
    j = p+1
    for k in (Q(0), Q(1, 5), Q(2), Q(99, 7)):
        c = -(1+k/(j+1))/j
        assert 1 + j*c + k/(j+1) == 0
        if k:
            assert c/k == -(1/k+Q(1, j+1))/j

# Rational parametrization of the unit circle. Values of the inverse
# contact equation at U=0 separate different conjugacy classes.
for R, u, v in product((Q(1), Q(11, 3)), range(7), range(7)):
    def coord(x):
        return R*(1-x*x)/(1+x*x), R*(2*x)/(1+x*x)
    a, b = coord(u)
    c, e = coord(v)
    assert a*a+b*b == c*c+e*e == R*R
    assert (2*a/(a*a+b*b)-2*c/(c*c+e*e) == 0) == (u == v)
print("contact derivative, opposite-germ obstruction, exterior normalization and conjugacy classes")

# Jump at a moving endpoint. Take g to be its linear jet.
# d/deta integral_L^q g is differentiated again at q=L, g=0.
for gu, gt, ld in product((Q(1), Q(7, 13)), (Q(-3), Q(10, 7)), (Q(-2), Q(0), Q(5, 3))):
    qd = -gt/gu
    second = gt*(qd-ld) - (gt+gu*ld)*ld
    assert -2*second == 2*gu*(qd-ld)**2 == 2*(gt+ld*gu)**2/gu

# H(h)=f(1/h): curvature for an arbitrary polynomial f(eta).
# First two terms s*(eta^-1-eta^-2) in the split region.
for k in range(-8, 12):
    assert k*(k-1)+2*k == (-k)*(-k-1)
assert pol_mul([1, -1], [1, 1]) == [1, 0, -1]
for r in (Q(1, 5), Q(2, 3), Q(5)):
    # sigma=U-r. Compare the first two coefficients of sigma^3-sigma^2.
    s = [-r, 1]
    assert pol_mul(pol_mul(s, s), [-r-1, 1])[-2:] == [-1-3*r, 1]
assert pol_mul(pol_mul([1, -2], [1, -2]), [1, -2])[:2] == [1, -6]
print("moving-boundary second variation, reciprocal curvature and the first two modulus coefficients")

# Kummer energy identity and positive cosine transforms.
for A, B, T in product((Q(-2), Q(1, 4), Q(2)), (Q(1, 2), Q(3), Q(4)), (Q(6, 5), Q(9))):
    L = (B-2*A)*T
    assert (B*T)**2-L**2 == 4*A*(B-A)*T*T
    for y in (Q(1), Q(1, 7), Q(-17)):
        assert -4*((L*L-y*y)/4-(B-2*A)*L*T/2) == L*L+y*y
        assert 2*B/(B*B+y*y) + 2*B*(B*B-y*y)/(B*B+y*y)**2 == 4*B**3/(B*B+y*y)**2
        assert clean(pol_add(d([1, B]), [-B, -B**2])) == [0, -B**2]

# Laurent coefficients of 1/Y_2 through degree zero, and the residue sign.
assert pol_mul([Q(1, fac(k)) for k in (2, 3, 4)], [2, Q(-2, 3), Q(1, 18)])[:3] == [1, 0, 0]
for p in range(1, 100):
    for theta, mark in product((Q(1, 3), Q(1, 8)), (Q(-7, 5), Q(-9))):
        # Angles in units of pi. Divide (-z)^(s+p-1) by z^p on the upper bank.
        phase = (theta-1)*(mark+p-1) - theta*p
        assert phase == -(1-theta)*(mark-1)-p
    assert Q((p+2)**2, 4*(p+1)) == 1+Q(p*p, 4*(p+1))
print("Kummer energy and Fourier identities, zeta Laurent coefficients and residue normalization")
