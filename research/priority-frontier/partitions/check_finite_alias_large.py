"""Arb certificate for n=10**100 and j=340. Requires python-flint >= 0.8."""

from flint import acb, acb_poly, arb, ctx


ctx.prec = 128
N = 10**100
J = 340
R = arb(N).lambertw()
MU = arb(N) / R
Q = MU / R
I = acb(0, 1)
ONE = arb(1)
ANGLE_ERROR = (I*arb(0, ONE/10**5)).exp()
FIRST = I*ANGLE_ERROR
SECOND = (-1 + I)/arb(2).sqrt()*ANGLE_ERROR
TOL = ONE / 10**16


def small_error():
    return acb(arb(0, TOL), arb(0, TOL))


def excess_polynomials():
    output = []
    for order in range(4):
        coefficients = []
        weight = ONE
        for h in range(120):
            coefficients.append(weight * ((J+h)/R)**order)
            weight *= R / (J+h+1)
        output.append(acb_poly(coefficients))
    return output


EXCESS = excess_polynomials()
# On |Re v|<=1 the ratio of absolute terms, including the moment
# ((j+h)/r)**order, is below 0.7 for every order from zero to three.
ratio = R/(J+1) * (1/R).exp() * (ONE+ONE/J)**3
assert ratio < arb(7)/10
assert (J/R).exp() * (J/R)**3 * (arb(7)/10)**120 / (arb(3)/10) < TOL
DENOM = EXCESS[0](1).real + arb(0, TOL)


def value(v, phase, order):
    """Derivative in v of the exponent after division by e**r."""
    assert abs(v.real) < 1
    z = (v/R).exp()
    bell = (R * (z-1)).exp()
    if order == 0:
        unmarked = bell-1-v
    elif order == 1:
        unmarked = bell*z-1
    elif order == 2:
        unmarked = bell*z*(z+1/R)
    else:
        unmarked = bell*z*(z*z+3*z/R+1/(R*R))
    marked = ((J/R*v).exp()*EXCESS[order](z) + small_error()) / DENOM
    return unmarked + 40/R*phase*marked


def verify_interval(lo, hi, predicate, depth=0):
    if predicate(arb(lo).union(arb(hi))):
        return 1
    assert depth < 22, (lo, hi)
    mid = (lo+hi)/2
    return (verify_interval(lo, mid, predicate, depth+1)
            + verify_interval(mid, hi, predicate, depth+1))


def above_arc():
    loss = R * (1-(-R*(1-(20/R).cos())).exp())
    assert loss > 100
    first = verify_interval(arb(-20), arb(20),
                            lambda y: R*value(I*y, FIRST, 0).real < 9)
    other = 0
    for lo, hi in ((arb(-20), arb(6)), (arb(34)/5, arb(20))):
        other += verify_interval(lo, hi,
                    lambda y: R*value(I*y, SECOND, 0).real < arb(23)/2)
    return first, other


def winning_arc():
    center = acb(arb(-120632)/10**6, arb(6390784)/10**6)
    rad = ONE/10**5
    disk_box = center + acb(arb(0, rad), arb(0, rad))
    divisor = value(center, SECOND, 2)
    assert abs(value(center, SECOND, 1)/divisor) < rad/2
    assert abs(1-value(disk_box, SECOND, 2)/divisor) < ONE/4
    assert R*value(disk_box, SECOND, 0).real > arb(25)/2
    for y in (arb(6), arb(34)/5):
        verify_interval(arb(-121)/1000, arb(0),
                        lambda u: R*value(acb(u, y), SECOND, 0).real < 11)
    def derivatives(y):
        v = acb(disk_box.real, y)
        second = value(v, SECOND, 2)
        return second.real > ONE/2 and abs(second) < 2 and abs(value(v, SECOND, 3)) < 3
    return verify_interval(arb(6), arb(34)/5, derivatives)


if __name__ == "__main__":
    assert 224 < R and R < 225 and MU > 10**96 and Q > 10**94
    print("angular intervals and saddle-derivative intervals", *above_arc(), winning_arc())
