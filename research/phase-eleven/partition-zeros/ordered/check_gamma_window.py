"""Rational bounds for the comparison at distance j in gamma-window.md."""
from fractions import Fraction as F
from math import factorial


def check_bounds():
    e = F("2.72")
    assert sum(F(1, factorial(k)) for k in range(7)) + F(8, 7*factorial(7)) < e
    assert 2 * (15/e - 5) > 1
    assert F(4**2, 2*(4**2 - 1)) < F(".693")
    assert F(".693") * 4/3 == F(".924")
    short4 = F(4, 81) * (1/F(".924") + F("3.6") +
                         F(".8") * 9/2 + F(".6") * 27/6)
    short5 = F(5, 243) * (1/F(".693") + F("3.5") + e**3 - 4)
    assert short4 < F(".543") and short5 < F(".434")
    term = lambda l: F((l-1)*3**l, factorial(l+3))
    # term(l+1)/term(l) = 3*l/((l-1)*(l+4)) decreases for l >= 8.
    assert term(9) / term(8) <= F(1, 3)
    tail = F(3, 20) + F(6, 5) * (sum(term(l) for l in range(2, 9))
                                 + term(9) * F(3, 2))
    assert tail < F(".44") and F(".543") + F(".44") < 1
    ratio = F(1, 3)
    first = (1 + F(1, 4) + F(1, 8)) * ratio
    rest = (2 * ratio**2 / (1-ratio)
            + (ratio/(1-ratio)**2 - ratio)/4)
    assert first == F(11, 24) and rest == F(7, 16) and first + rest < 1
    print(f"short4<={short4}  short5+<={short5}  delayed<={tail}")
    print(f"signed tail<={first + rest}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this checker with assertions enabled.")
    check_bounds()
