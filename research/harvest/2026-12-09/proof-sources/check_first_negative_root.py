"""Uniform sign certificate for the first negative root of the j=4 row.

Run with Python and python-flint 0.9.0. All decisions use Arb comparisons.
"""

from math import factorial
from flint import arb, ctx

ctx.prec = 80
ZERO = arb(0)
ONE = arb(1)
HALF = ONE / 2
H = arb(13) / 4


def hull(left, right):
    return (left + right) / 2 + arb(0, (right - left) / 2)


def horner(coefficients, variable):
    value = ZERO
    for coefficient in coefficients:
        value = value * variable + coefficient
    return value


def parameters(q, h):
    d = q**3
    e = 1 - q
    b = 1 + e*d
    C = HALF + d*(1 + d*(1 + d))
    G = e*(3*HALF + d*(2 + 3*HALF*e) + d*d*(1 + e + HALF*e*e)) - d*d
    D = (G/b + h*q*q)*hull(ONE, ONE + ONE/10000)
    assert D > 0 and D < 8*ONE/5
    c = horner([-HALF, 2, -3, 1, 7*HALF, -6, 5, 1, -3, 5, 0, 0, 3*HALF], q)/b**2 - h*q
    c += hull(-ONE/3000, ZERO)
    assert c > ONE/4
    x = hull(ZERO, ONE/100000)
    return d, b, C, D, c, x


TRIG_SERIES = {
    k: [(-1)**i * ONE/factorial(2*i + k) for i in reversed(range(9))]
    for k in (3, 4)
}
TRIG_ERRORS = {k: arb(0, arb(4)**18/factorial(18 + k)) for k in (3, 4)}


def box_integral(q, width):
    d, b, C, D, c, x = parameters(q, H)
    real_quadratic = -c/2
    real_trig = -D*q
    real_log = C*q**7/(2*b**4)
    imag_cubic = -(1 + x)*d/6
    imag_atan = C*d/b**3
    q2 = q*q
    y_factor = q**8/b**2
    total = arb(0)
    for index in range(9*width):
        s = arb(2*index + 1, 1)/(2*width)
        s2 = s*s
        s3 = s2*s
        s4 = s2*s2
        t2 = q2*s2
        y = y_factor*s2
        cosine = horner(TRIG_SERIES[4], t2) + TRIG_ERRORS[4]
        sine = horner(TRIG_SERIES[3], t2) + TRIG_ERRORS[3]
        log = HALF + y*(-ONE/3 + y*(ONE/4 + hull(-ONE/5, ZERO)*y))
        atan = ONE/3 + y*(-ONE/5 + y*(ONE/7 + hull(-ONE/9, ZERO)*y))
        real = real_quadratic*s2 + (real_trig*cosine + real_log*log)*s4
        imag = -H*s + (D*sine + imag_cubic + imag_atan*atan)*s3
        total += real.exp()*imag.cos()
    return total/width


def main():
    slabs = 128
    width = 128
    step = arb(13)/(32*slabs)
    upper_bounds = []
    for index in range(slabs):
        q = arb(2*index + 1, 1)*step/2
        value = box_integral(q, width)
        assert value < -ONE/25, (index, value)
        upper_bounds.append(float(value.upper()))
    print(f"Upper bound below -1/25 on all {slabs} parameter slabs.")
    print(f"Largest upper endpoint (floating display only) {max(upper_bounds):.8f}")


if __name__ == "__main__":
    main()
