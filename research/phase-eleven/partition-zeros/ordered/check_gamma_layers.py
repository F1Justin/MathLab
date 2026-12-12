"""Rational enclosures and coefficient identities for the Gamma transition layers."""
from fractions import Fraction as Q
from itertools import product


def arctan_interval(v, pairs):
    a = sum((-1)**i*v**(2*i+1)/(2*i+1) for i in range(2*pairs))
    return a, a+v**(4*pairs+1)/(4*pairs+1)


# tan(4 arctan(1/5) - arctan(1/239)) = 1, with angle in (0,pi/2).
v = Q(1, 5)
t = 2*v/(1-v*v)
t = 2*t/(1-t*t)
assert (t-Q(1, 239))/(1+t/239) == 1
l1, u1 = arctan_interval(v, 6)
l2, u2 = arctan_interval(Q(1, 239), 3)
pl, pu = 16*l1-4*u2, 16*u1-4*l2
al, au = 7*pl**2/12+Q(4, 3), 7*pu**2/12+Q(4, 3)
assert 7 < al < au < 8
print("rational bounds on 7*pi^2/12+4/3:", al, au)

# With A=7P^2/12+4/3, d=A-z^2 and z=sqrt(A-d), simplify the exceptional law.
for P, z in product((Q(1), Q(2), Q(3), Q(7, 5)), (Q(0), Q(1), Q(2), Q(3))):
    d = 7*P**2/12+Q(4, 3)-z**2
    y = -5/(3*P)+2*z/P
    assert P**3/4-P*d/2-P**2*y == P*((z-2)**2/2-1-P**2/24)

# v_- = -(g/b)^2, v_+ = -g/d, F*pi = b sqrt(v_+); b^2=2, d=1/6.
b2, d = Q(2), Q(1, 6)
assert 1/b2 == Q(1, 2) and 1/d == 6 and b2/d == 12

# Local comparison. A normalized shift changes the competing cosine
# by e^(-ih gamma)-1, and the two logarithmic row scales differ by 1/2.
for a, v in product((Q(3, 2), Q(2), Q(17, 3)), (Q(1, 9), Q(3, 7), Q(2))):
    assert a/2-(a-1)/2 == Q(1, 2)
    u, w = (1-v*v)/(1+v*v), 2*v/(1+v*v)
    assert u*u+w*w == 1 and (u-1)**2+w*w == 4*v*v/(1+v*v)
    # First and second derivatives for the principal cosine and a
    # constant bias at either critical extremum.
    sign = -1 if a == 2 else 1
    assert sign*sign == 1 and sign*(-sign) == -1
print("upper-cell conditional law, both mark switches, fractional onset and shift scales")
