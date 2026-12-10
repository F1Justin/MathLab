"""The three remaining seven-group shapes with the tighter short-branch range."""

from fractions import Fraction as F
from pathlib import Path
from sys import argv

from prepare_no45_absorbed_roots import LOW, RESERVE
from prepare_no45_calibrated_roots import calibrated_costs
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_no45_seven_group_shape import envelope


SHAPES = ((4,0,3), (4,1,2), (5,0,2))
SCALE = 10**8


def ceilings(w):
    return -(-w.numerator*SCALE//w.denominator)


def main():
    if len(argv) != 2:
        raise SystemExit("expected the tightened suffix-moment table")
    high = F(28,81)
    rank = calibrated_costs(Path(argv[1]))
    prime,composite = cofactor_types(12)
    cofactor = cofactor_weights(25)
    deep = sorted((w/3**j for w in cofactor for j in range(1,7)),reverse=True)
    assert deep[2] > max(cofactor[-1]/3,cofactor[0]/3**7)
    assert prime[:5] == [w for w,_,_ in rank[:5]]
    table = [envelope(rank,p,F(2),5) for p in (LOW,high)]
    print(LOW.numerator,LOW.denominator,high.numerator,high.denominator,int(RESERVE*SCALE))
    print(len(SHAPES))
    for p,c,d in SHAPES:
        print(p,c,d)
        print(*(ceilings(w) for w in prime[:p]+composite[:c]+deep[:d]))
        for interval in table:
            for row in interval[:p]:
                print(*(ceilings(w) for w in row))


if __name__ == "__main__":
    main()
