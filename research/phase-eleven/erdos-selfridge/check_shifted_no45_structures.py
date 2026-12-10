"""Rational comparisons for the shifted five-adic no-45 branch."""

from fractions import Fraction as F

from check_shifted_five_structures import BASE, ROWS, SCALE


def budget(bound, depth):
    w, tail = ROWS[bound]
    reserve = 1-BASE-(depth+3)**3*F(tail,SCALE)
    deep = F(11,18)*(F(w,SCALE)-1)
    assert reserve > 0
    return reserve, deep


def main():
    reserve, deep = budget(10**6,3)
    assert 36*reserve > deep
    print("Depth three: P+ <= 1000000, at least 26 live prefixes with conflicts.")

    reserve, deep = budget(10**6,4)
    assert 38*reserve > deep
    assert 311*reserve-deep > F(5,3)*156*F(3,14)
    assert 61*reserve > deep
    print("Depth four: at least 274 live prefixes with conflicts on at least two cofactors.")
    print("Each live first digit has a depth-four repetition with P+ <= 1000000.")

    reserve, deep = budget(10**7,18)
    assert 61*reserve > deep
    print("Each live prefix of depth b <= 15 has a conflict within b+3 digits.")


if __name__ == "__main__":
    main()
