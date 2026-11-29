"""Certify a nonreal pair by upper-half-plane evaluation, using python-flint 0.9.0."""
from fractions import Fraction
from flint import acb, arb, ctx


def rational(value):
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def block_series(z, j):
    term = 1
    small = 0
    for i in range(1, j):
        term = z * term / i
        small += term
    return small, z.exp() - 1 - small


def verify(j, n, marking, radius, outer, points):
    ctx.prec = 160
    r, R = rational(radius), rational(outer)
    assert 0 < n < points and 0 < r < R
    t = acb(rational(marking[0]), rational(marking[1]))
    assert t.imag > 0
    A, M = block_series(R, j)
    error = (A + abs(t)*M).exp() * (r/R)**(n+points) / (1-(r/R)**points)
    f = acb(0)
    derivative = acb(0)
    tau = 2 * arb.pi() / points
    for k in range(points):
        z = r * acb(0, tau*k).exp()
        A, B = block_series(z, j)
        phase = tau*((-k*n) % points)
        coefficient = (A + t*B + acb(0, phase)).exp()
        f += coefficient
        derivative += B*coefficient
    f /= points
    derivative /= points
    measured = (derivative*f.conjugate()).imag
    uncertainty = error*(abs(derivative) + M*abs(f) + M*error)
    assert measured > uncertainty, "Increase the aliasing radius or sampling order"
    print(f"j={j}, n={n}, t={marking}, Im(P'/P) is positive")
    print("signed signal divided by the alias-error upper bound:", measured/uncertainty)


if __name__ == "__main__":
    verify(9, 18682, ("-1/2", "1/100000"), "9", "101/10", 262144)
