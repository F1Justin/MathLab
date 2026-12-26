"""Small exact comparisons for the paper. No rank, node or angular sweeps."""
from fractions import Fraction as Q
from math import factorial, isqrt

S = 10**12
PI = Q("3.14159")             # lower bound
PIPLUS = Q("3.14160")
N = 545
SM = Q(".4")
HI = Q("1.048")
T = Q("43.8")
V = Q("1.21")                # upper bound for h/sin(h)
v = Q(".973")                # lower bound for sin(h)/h in the small-angle band
eps = Q("1.01")


def lo(x):
    x = Q(x)
    return Q(isqrt(S*S*x.numerator//x.denominator), S)


def hi(x):
    return lo(x)+Q(1, S)


def power(x):
    return x*hi(x)


def exp_bound(x):
    assert 0 < x < 1
    return 1+x+x*x/(2*(1-x/3))


def sine(x, terms):
    return sum((-1)**i*x**(2*i+1)/factorial(2*i+1) for i in range(terms))


def cos_low(x):
    return sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(8))


def gamma(t, total):
    return power(total/(total-t))


def G(t, total):
    return gamma(t, total)*(1+eps*t/total/(total-t))


def forward():
    assert 14*PI*N/(N+Q("1.5")) > T
    assert 2*PIPLUS/(3*lo(3)) < V and sine(SM, 6) > SM*v
    assert Q(".8")*V/(1-Q(".8")*V/T) < eps
    assert power(Q(2))*(1+eps/T) < Q("2.90")
    for s, angle, ratio, umax, cap, bare, shift, move in (
        ("4", SM, v, ".4", "1.95", "2.327", ".273", "2.552"),
        ("10.5", HI, 1/V, ".867", "2.35", "2.500", ".712", "2.721")
    ):
        s = Q(s)
        def derivative(length):
            z = length*ratio
            return Q("1.6")*power(s/z)*(1+Q("1.5")/lo(z*z-Q(".75")))
        assert derivative(s) < Q(bare)
        assert derivative(s-angle/2) < Q(move)
        assert Q(umax)*Q(cap)*power(s/(s-2*angle))/4 < Q(shift)
    assert Q("1.6")*power(V)/lo(1-Q(".75")*(V/Q("10.5"))**2) < Q("2.16")
    assert G(Q(7), T) < Q("1.32") and G(Q("7.7"), T)/lo(2) < Q(".95")
    assert Q("3.30")*Q("2.9")*power(1/Q("6.2")) < Q(".63")
    assert exp_bound(Q(".75")*V/12) < Q("1.08")
    neg = Q(".26")*Q("2.16")
    assert neg*2/lo(12) < Q(".325")
    assert Q("2.90")*Q("2.16")*(1+power(Q(32, 26)))*power(Q(1, 32)) < Q(".083")
    assert Q("1.768")**3 > Q("2.35")**2
    conv = 2*Q("2.16")*(3*Q("1.768")+Q("3.657")*2*Q("2.35")/8)
    assert conv < 33
    a = Q(87, N)
    for p, end in ((1, "1.65"), (3, "1.34")):
        z = max(power(1/(1-a)), power(Q(2))*hi(2*a)**p)
        if p == 3:
            z *= 1+eps/218
        assert z < Q(end)
    for y, g, q, cap, marked in (
        ("32", "2.83", "2.90", ".82", ".151"),
        ("34.8", "1.65", "1.34", ".38", ".062")
    ):
        assert (neg*Q(g)+33*Q(q)/Q(y))/lo(Q(y)) < Q(cap)
        assert Q("9.4")*Q(q)/Q(y)/lo(Q(y)) < Q(marked)
    assert Q("3.30")*(1+power(Q("1.5"))) < Q("9.4")
    assert G(Q(4), T)/2 < Q(".60")
    assert Q("2.62")*Q("1.024")*gamma(Q(4), T)/8 < Q(".39")
    assert Q(".1875")-Q("3.30")*Q("2.90")/24/lo(24) > Q(".08")


def reflected():
    assert exp_bound(Q("2.4")*V/T) < Q("1.07")
    assert exp_bound(Q(".8")*V*Q("1.015")/T) < Q("1.024")
    assert Q("1.025")+Q("1.024")*Q("3.2")*V/T < Q("1.12")
    assert Q("1.024")*Q(".867")*(1+Q("3.2")/N)**2/4 < Q(".226")
    assert Q("1.6")/lo(1-Q(".75")/4) < Q("1.80")
    assert Q("1.6")*power(1/v)/lo(1-Q(".75")/(3*v)**2) < Q("1.80")
    assert power(Q(2))/(1+Q(".5")+Q(".125")) < Q("1.80")
    assert sine(PI/4-Q(".75")/PI, 6) > Q(".518")
    assert Q(2*274, 272) < Q("2.015")
    for small in (True, False):
        t, h, e, cap = ((T, SM, Q("4.44"), Q("1.80")) if small else
                         (Q(218), HI, Q("5.31"), Q("2.35")))
        assert (e/3)**3 > cap**2
        ratio = 1/v if small else V
        c0 = Q("1.75") if small else Q("2.27")
        assert Q("1.6")*power(ratio)/lo(1-Q(".75")*(ratio/PI)**2) < c0
        c1 = Q(".171") if small else Q(".246")
        assert (1-(lo(2)/2 if small else Q(".518")))/2+eps/t < c1
        integ = 2/lo(PI-h/2)+Q("1.25")*Q("8.1")/N/lo(t)
        imax = Q("1.18") if small else Q("1.24")
        assert integ < imax
        rhou = SM*cos_low(SM)/sine(SM, 7) if small else PI/(3*hi(3))
        half = 2*rhou*Q(N*(N+1), (N+3)*(N+4))
        assert half > (Q("1.871") if small else Q("1.196"))
        assert half-c0*c1*imax > (Q("1.50") if small else Q(".49"))
        loss = Q("1.07")*Q("2.015")*e/t
        assert loss*e < (Q(".971") if small else Q(".280"))
        assert loss*e*Q("1.5") < (Q("1.46") if small else Q(".42"))
        assert loss*gamma(Q("1.5"), t) < (Q(".231") if small else Q(".054"))
        if small:
            assert loss*gamma(Q(3), t)*(e-Q("3.60")/hi(3)) < Q(".575")
    for start, end in ((Q(".8"), Q(1)), (Q(1), Q("1.3")), (Q("1.3"), Q("1.5"))):
        assert start/2*(1-7*end*(end+SM)/48-SM*(2*end+SM)/8) > Q(".26")
    assert Q("1.07")*(1+Q(".8")*V/(Q(".49")*T)**2) < Q("1.08")
    assert Q("1.08")+Q("1.07")*(Q("3.2")/T+Q(".2")) < Q("1.4")
    assert gamma(Q(".8"), T)*(Q("1.07")*(2*gamma(Q(4), Q(43))+Q("3.30"))
                               +Q("1.4")*Q("4.44")) < Q("12.6")


def marked():
    assert 4/(3*PI)+Q(".12")/4 < Q(".455")
    # Pointwise estimate in (18) needs angle-dependent T, even below 0.4.
    for coefficient, cutoff, total, target, tail in (
        (".455", "4", "43.8", ".526", "2.62"),
        (".5", "4", "65.4", ".550", "2.62"),
        (".5", "10.5", "218", ".539", "3.30"),
    ):
        coef, cut, length, cap, decay = map(Q, (coefficient, cutoff, total, target, tail))
        assert coef*gamma(cut, length) < cap < Q(".56")
        assert decay < coef*cut*lo(cut)
    assert Q("1.024")*(2*gamma(Q(4), T)+Q("2.62")) < Q("5.05")
    assert Q("1.005")*(Q("5.25")*gamma(Q("10.5"), Q(218))
                       +Q("6.60")/lo(Q("10.5"))) < Q("7.74")
    # The only five cases here are the five displayed analytic bounds.
    for a, t, d, margin in (
        (".12", "43.8", ".980", ".43"),
        (".25", "65.4", ".919", ".34"),
        (".40", "136.25", ".804", ".24"),
        (".80", "218", ".397", ".16"),
        ("1.048", "436", ".1875", ".08")
    ):
        a, t, d, margin = map(Q, (a, t, d, margin))
        cos, sin2 = (cos_low(a), sine(a, 7)**2) if a < 1 else (Q(".5"), Q(".75"))
        assert min(cos*(1-Q("2.006")*sin2/4), cos*(1-Q(5, 6)*sin2)) >= d
        assert d >= 2*margin
        if a <= SM:
            fmax = Q(".455") if a <= Q(".12") else Q(".5")
            assert d-max(fmax*G(Q(4), t), Q(".39")) >= margin
        else:
            assert d-Q("3.30")*Q("2.90")/24/lo(24) > margin
        e, b = (Q("4.44"), Q("6.22")) if a <= SM else (Q("5.31"), Q("7.75"))
        assert Q("1.40")*e <= b
        assert 2*b/t*Q(274, 271) < d-margin
        assert b+Q(".70")*e < Q(".56")*(t/2-2*a)
        assert Q(".494")*margin*t > b+Q("1.07")*Q(".56")*e


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    forward()
    reflected()
    marked()
    print("paper constants checked by directed rational bounds")
