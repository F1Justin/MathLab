"""Rational inequalities in three.md and three-window.md. No root finding."""

from fractions import Fraction as Q
from math import factorial
import json


def exp_interval(x):
    """Positive Taylor sum through 32 and a geometric tail."""
    assert 0 <= x <= 6
    x = Q(x)
    lower = sum(x**i / factorial(i) for i in range(33))
    return lower, lower + x**33 / factorial(33) / (1-x/34)


def cosine_lower(x):
    assert 0 <= x <= Q("1.2")
    return 1-x**2/2+x**4/24-x**6/720


def cofactor():
    b = Q(7, 6)
    assert (b+2)**2 > 10
    assert 1-b**2/6 > Q(2, 3) and b*Q(3, 4)/2 == Q(7, 16) < Q(1, 2)
    numerator = Q(1, 12)-b/30+b**2/120-b**3/630
    denominator = Q(1, 3)-b/12+b**2/60
    assert 5*numerator > denominator > 0
    assert Q(1, 2)-Q(1, 3)-Q(1, 9) > 0
    assert Q(1, 12)-Q(1, 25) == Q(13, 300)
    assert (Q(3, 10)+Q(13, 300))/(1+Q(1, 5))**2 < Q(1, 4)
    # At lambda=1-2V/7 the quadratic inequality fails for 0<V<=1.
    assert Q(5, 7) > Q(2, 7) + Q(9, 7)**2/4
    assert (1-Q(1, 4))/(1+Q(1, 4)) == Q(3, 5)
    # Maximum of (4x-1)^2(1-x)/x at x=(1+sqrt(3))/4.
    t = Q("1.73")
    assert t**2 < 3 and 3*(3-t)/(1+t) < Q(36, 25)
    assert Q(1, 3) + b/(12*(1-b/5)) < Q(1, 2)


def end_intervals(n):
    v = Q(4, 5*n)
    h, p = 5*v/3, 2*v
    assert h <= Q(1, 30) and p <= Q(1, 25)
    assert (1-p-p**2/2)*(1-h/4) > Q(9, 10)
    w = Q(3*(n+1), 4)
    assert 3*w/(n-2) < Q(5, 2)
    assert (w*p)**3/Q(9, 10) < Q(21, 10)
    for r in range(3):
        assert 2*factorial(r)*Q(5, 2)**r*Q(21, 10)/factorial(3+r) <= Q(7, 10)
    assert Q(3, 2)*Q(21, 10)/(4*5*6) < Q(1, 30)
    assert Q(7, 10)/(1-Q(1, 30)) < 1
    # theta <= n^-2. The sine comparison is affine in alpha/theta.
    theta = Q(1, n**2)
    assert 1/(4*(1-Q(1, 4))**2*cosine_lower(theta)) < Q(1, 2)
    assert 1-(Q(7, 2)*theta)**2/6 > Q("0.999")
    for t in (Q(0), Q(1, 2)):
        assert Q(5, 2)+3*t/2 < Q("0.999")*(3+t)
    assert 2*(1+Q(7, 12)) < 4
    delta = 4*theta**2
    ratio = delta*(n+1)**2*exp_interval(n*delta)[1]
    assert ratio < 1 and n*ratio/(1-ratio) < 1


def radial_integrals(n, rmin, rmax):
    h = Q(7, 6)
    assert (rmax-rmin)/4 == Q("0.05")
    assert cosine_lower(h*rmax/2) > Q("0.15")*exp_interval(h*rmax/3)[1]
    lower = (rmin-1)**2 * Q("0.05") * Q("0.15")
    assert 3*Q(22, 7)+h*rmax < 12
    assert (1+rmax)**3 < exp_interval(6-h*rmax)[0]
    assert max(1/lower-1, 6)+12 < 200
    assert cosine_lower(rmax/4) > Q("0.86")
    assert (Q(1, 2)+rmax/3)*5/3 < 2
    assert 4*(1+h/2) < 7
    assert 2*rmin**(-n) + 7*200*n*rmin**(-n) < Q("0.001")
    assert Q("0.578")**2 * 3 > 1
    for v, sin_lower, derivative in ((Q(1, 4), Q("0.78"), 3),
                                      (Q(4, 5), Q("0.435"), 6)):
        c = (1+v)/2
        assert 1-c*c > sin_lower**2
        hmax = min(h, 5*v/3)
        assert ((1+hmax/2)/Q("0.86")
                * (1/(2*sin_lower)+Q("0.578")+hmax/Q("0.86"))) < derivative
    assert Q(3, 5)-Q(2, n) >= Q("0.55")
    assert Q("0.65")*exp_interval(Q("0.55")*Q(4, 5))[0] > 1
    assert Q("0.10")*exp_interval((Q(2, 7)*n-2)/4)[0] > 1
    assert Q("0.65")+Q(6, n-1)+Q("0.001") < Q("0.81")
    assert Q("0.10")+Q(12, n-1)+Q("0.001") < Q("0.41")
    # Compare both errors to the one-, two- and three-step cosine bounds.
    assert Q("0.81")**2 < 1-Q(1, 4)
    assert Q("0.41")**2 < min(1-Q(4, 5), 4*Q("0.19"))
    assert Q("0.41")**2 < min(Q(1, 4)**2*(3+Q(1, 4)), 4-Q(4, 5)**2*(3+Q(4, 5)))


def small_angles(n, rmin, rmax):
    theta, sine, h = Q("0.452"), Q("0.436"), Q(7, 6)
    root_two = Q("1.415")
    assert root_two**2 > 2
    assert 1-theta**2/2+theta**4/24 < Q("0.9")
    assert sine**2 > 1-Q("0.9")**2
    assert 1-theta**2/6 > Q("0.95")
    y = rmax/2
    assert theta+y < Q(3, 2) and 3*theta < Q(3, 2)
    assert h*(1+h*rmax/4)/(1-y*y/4) < Q("2.6")
    assert Q("2.6")+1/(2+2*Q("0.9")) < 3
    assert 3*(rmax-1)*sine < Q(3, 2)
    assert (3+Q("0.8")) > exp_interval(h*rmax/3)[1]
    assert 1-Q(2, 7)*Q(4, 5) == Q(27, 35)
    eta = Q(27, 35)**n+200*n*rmin**(-n)
    assert n**2*eta < Q("0.06")
    # Consecutive ratios for the decreasing powers, including n^3 R^(-n).
    assert Q(n+1, n)**2 * Q(27, 35) < 1 and Q(n+1, n)**3 < rmin
    assert Q("0.1")+2*sine < 1 and 1+Q(27, 35)*Q("1.1") < 2
    assert 1/(1-Q("1.1")*h/3) < 2
    for r, angle, norm, factor, claimed in (
            (1, Q("0.95"), Q("1.04"), Q("1.2"), Q("0.08")),
            (3, Q("0.86"), Q("1.11"), Q("1.4"), Q("0.09"))):
        assert 1-r*root_two/(n-1)-Q(12*r, (n-1)*(n-2)) > angle
        assert 1+r*root_two/(n-1) < norm
        assert Q(1, 4) + ((1+norm)/(2*angle))**2 < factor**2
        assert factor*Q("0.06")/Q("0.95") < claimed
        assert (1-Q("1.1")**(-n))/(4*root_two) > claimed


def shift_three(n, rmin, rmax):
    assert 1-Q(3, n-1)-rmin**(-n) > Q("0.92")
    assert (Q("0.65")+Q("0.001"))/(2*Q("0.92")) < Q("0.36")
    assert Q("0.93")**2+Q("0.36")**2 < 1
    v = Q(1, 4)
    assert 4-9*v-6*v**2-v**3 > 0 and Q("1.7")**2 < 3
    assert v*(3+v)/2 < Q(3, 5)
    main = 2*Q("0.92")*(Q("1.7")*Q("0.93") - 3*Q("0.36"))
    assert main > Q("0.92")
    assert 1+3*(rmax-1) < 5 and exp_interval(2*v)[1] < 2
    assert 2+(5*v/3)*(1+v) < 3
    rneg = rmin/(1+v)
    assert rneg == Q("1.48") and Q(n+1, n)**2 < rneg
    # Each rational or exponential term after multiplication by n decreases.
    error = Q(5*n, 4) * (9*Q("2.65")*(n+3)/((n-1)**2*(n-2))
                         + (20+2800*n)*rmin**(-n)+4*rneg**(-n))
    assert error < Q("0.91")
    return main, error


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable exact inequalities")
    n0, r1, r2 = 40, Q("1.85"), Q("2.05")
    cofactor()
    end_intervals(n0)
    radial_integrals(n0, r1, r2)
    small_angles(n0, r1, r2)
    main, error = shift_three(n0, r1, r2)
    print(json.dumps({"n_min": n0, "shift_three_main_lower": str(main),
                      "shift_three_error_upper_millionths": -((-10**6*error)//1)}))
