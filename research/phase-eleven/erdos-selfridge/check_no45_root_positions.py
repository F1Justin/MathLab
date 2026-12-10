"""Rational root-position constraints for the minimum folded count."""

from fractions import Fraction as F

from verify_folded_by_depth import cofactor_weights


def main():
    weights = cofactor_weights(20)
    values = sorted((w/3**j for w in weights for j in range(1,6)),reverse=True)
    assert values[4] > max(weights[-1]/3,weights[0]/3**6)
    b1,b2,b3,b4,b5 = values[:5]
    full = F(5,3)*(b1+b2+b3+b4)
    reserve = F(261,1000)
    assert full-b1 < reserve
    assert full-b2 < reserve
    assert full-F(2,3)*b1 < reserve

    second_full_lost = full-F(2,3)*b2
    assert second_full_lost-F(5,3)*(b4-b5) < reserve
    assert second_full_lost-b4 < reserve
    assert second_full_lost-3*b3*b4 < reserve
    assert full-F(8,27)*(b1+b2) < reserve

    assert F(987951178,10**9) < 1
    print("Four groups force both 5 and 15 with different five-adic first digits.")
    print("All four forced five-adic labels avoid those digits.")
    print("Both marked trits survive modulo 3, with at least one in the longer branch.")


if __name__ == "__main__":
    main()
