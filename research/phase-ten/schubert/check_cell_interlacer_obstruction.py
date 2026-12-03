"""Exact rational endpoints for the two-cell critical-point obstruction."""

from fractions import Fraction as F


def bessel_partial(order, x, last):
    term = value = F(1)
    y = x*x/4
    for k in range(1, last+1):
        term *= -y/(k*(k+order))
        value += term
    return value


def verify():
    center = F(10271, 2000)
    checks = (
        (2, F(5135, 1000), F(1, 100000), F(1)),
        (2, F(5136, 1000), F(-1), -F(1, 100000)),
        (1, center, -F(1324, 10000), -F(1321, 10000)),
        (1, center/3, F(6757, 10000), F(6759, 10000)),
        (1, 2*center/3, F(985, 10000), F(1000, 10000)),
    )
    for order, x, low, high in checks:
        lower = bessel_partial(order, x, 13)
        upper = bessel_partial(order, x, 14)
        assert low < lower < upper < high
    p = F(11, 12)
    margin = -F(1327, 10000)-2*p*F(6763, 10000)*F(1004, 10000)+p*p*F(6753, 10000)**3
    assert margin > F(1, 1000)
    print("two-cell obstruction: five rational Bessel brackets; positive margin", margin)


if __name__ == "__main__":
    verify()
