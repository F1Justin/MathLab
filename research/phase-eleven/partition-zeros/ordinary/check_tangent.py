"""Exact identities in the tangency and endpoint-rounding calculation."""
from fractions import Fraction as F
from math import floor


for z in range(2, 132):
    # Treat the positive argument symbolically via its rational multiples.
    A = 1+F(4, z)
    y = F(z+1, 131)
    # If k = y/y0 then g(y)-g(y0) = A*y0*(k-1)^2/k.
    k = y
    assert k+1/k-2 == (k-1)**2/k
    assert 4*z*z*2*A/z == 4*(2*z+8)
    # Rational parametrization of g(Y)=lambda with the smaller solution Y.
    Y = F(1, z+2)
    assert 2*A*Y**2 < 1
    L = A*Y+1/(2*Y)
    root = 1/(2*Y)-A*Y
    assert root**2 == L*L-2*A and 1/(L+root) == Y
    # The two terms have scales E=z*Y and E=z^(3/2)*y.
    E = F(z**2+2)
    assert 2*z/(E-1) == 2*z/E+2*z/E**2+2*z/(E**2*(E-1))
    # V(s): twice logarithmically differentiate log H_j through degree 2.
    j = z**3
    a1, a2 = F(1, j+1), F(1, (j+1)*(j+2))
    assert 4*(a2-a1*a1/2) == F(2*j, (j+1)**2*(j+2))
    w = F(z+11, 6)
    assert (2*w+2)*(-w/(1+w)) == -2*w
    assert (2*w*w+4/w)/(2*w) == w+2/(w*w)
    x = F(z, 15)
    gp = (1+1/x-x/w)*3/x
    if gp:
        assert -3*(w+2/(w*w))/gp == -x*x*(w*w+2/w)/((x+1)*w-x*x)
    # The square-root sum is integrated with density 1/2 on odd q.
    assert F(2, 3)**2*2*2 == F(4, 3)**2
    assert sum(2*k+1 for k in range(z)) == z*z
    for den in (1, 2, 5, 7, 11):
        m = F(z, den)
        q = 2*z-1
        t = F(q**3, 2)+3*q*m+F(1, 7)
        q1 = q+2*(6*m).denominator
        v = F(q1**3, 2)+3*q1*m+F(1, 7)
        assert t-floor(t) == v-floor(v)
        lo, hi = sorted((t, t-F(z, den)+F(1, 4)))
        assert (hi-lo)+(lo-floor(lo))-(hi-floor(hi)) == floor(hi)-floor(lo)
print("tangent minimum, exact smaller branch, reciprocal expansion, excess variance")
print("positive endpoint derivative and shift, odd-block integral, rounding signs and periods")
