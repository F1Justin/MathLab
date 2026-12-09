"""Exact arithmetic checks for the assigned runner roles."""

from fractions import Fraction


def verify_runner_bounds():
    threshold = Fraction(1, 59)
    tolerance = Fraction(4, 9735)
    removed = (31, 37, 41, 43, 47, 49, 53, 55)
    radius = {q: (Fraction(1, q) - threshold - tolerance)/58 for q in removed}
    cofactor_bound = {q: threshold/(q*radius[q]) for q in removed}
    primes = (31, 37, 41, 43, 47, 53)
    caps = [int(k*cofactor_bound[q]) for q, k in zip(primes, range(8, 2, -1))]
    assert caps == [17, 19, 20, 19, 21, 36]
    assert int(2*cofactor_bound[49]) == 13
    assert int(2*cofactor_bound[53]) == 24
    assert int(cofactor_bound[55]) == 21
    assert 4*threshold*8 < 1
    assert 5*7 + 3*2 < 42
    for rows in range(3):
        for columns in range(9-rows):
            assert (4-rows)*(10-columns) > 2*(8-rows-columns)
    assert 3*sum(Fraction(1, 7*i) for i in range(1, 5)) == Fraction(25, 28)
    assert Fraction(7, 2)*sum(Fraction(1, 7*i) for i in range(1, 4)) == Fraction(11, 12)
    assert Fraction(33, 5)*(Fraction(1, 11)+Fraction(1, 22)) == Fraction(9, 10)
    assert radius[55] == tolerance/29 == min(radius.values())
    assert 3*tolerance < threshold
    print("Restricted runner proof: prime and composite cofactor and interval bounds verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    verify_runner_bounds()
