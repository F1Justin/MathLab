"""Exact consequences of the directed Euler product and tail bounds."""

from fractions import Fraction as F

from verify_folded_by_depth import cofactor_weights


SCALE = 10**9
BASE = F(738582927, SCALE)
ALPHA = F(38, 105)
# Bounds for W and H, each in units of 1 / SCALE.
ROWS = {
    125_000: (11618222756, 1678586),
    1_000_000: (14663252871, 110147),
    10**7: (18274704652, 9000),
}


def budget(bound, depth):
    w, tail = ROWS[bound]
    reserve = 1-BASE-(depth+1)**3*F(tail,SCALE)
    deep = ALPHA*(F(w,SCALE)-1)
    assert reserve > 0
    return reserve, deep


def main():
    reserve, deep = budget(125_000,2)
    assert 18*reserve-deep > F(469,10_000)
    print("Depth two: P+ <= 125000, shallow mass > 469/10000.")

    reserve, deep = budget(1_000_000,3)
    assert 93*reserve-deep > 31*sum(cofactor_weights(5))
    print("Depth three: P+ <= 1000000, at least six distinct cofactors.")

    reserve, deep = budget(1_000_000,4)
    assert 20*reserve > deep
    print("Depth four: P+ <= 1000000, repetitions in at least 449 live prefixes.")

    reserve, deep = budget(125_000,4)
    assert 93*reserve > deep
    print("Each live first digit has a depth-four repetition with P+ <= 125000.")

    reserve, deep = budget(10**7,26)
    assert 93*reserve > deep
    print("Every live prefix of depth b <= 23 has a shallow collision within b+3 digits.")


if __name__ == "__main__":
    main()
