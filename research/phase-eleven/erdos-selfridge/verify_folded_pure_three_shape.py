"""Exact ternary density constraints for the no-45 folded groups."""

from fractions import Fraction as F

from verify_folded_by_depth import cofactor_weights


LOW_CAP = F(6,5)
LOW_HEAD = F(459,1000)
HIGH_HEAD = F(738582927,10**9)
TAIL = F(243,10**6)


def head(cap):
    blend = (cap-LOW_CAP)/(F(2)-LOW_CAP)
    assert 0 <= blend <= 1
    return LOW_HEAD+(HIGH_HEAD-LOW_HEAD)*blend


def main():
    weights = cofactor_weights(30)
    pairs = sorted((w/3**j for w in weights for j in range(1,7)),reverse=True)
    assert pairs[18] > max(weights[-1]/3,weights[0]/3**7)
    for depth, groups in ((1,19),(2,7),(3,4)):
        cap = 1/(F(1,2)+F(1,3**depth))
        bound = head(cap)+TAIL+(1+cap/3)*sum(pairs[:groups])
        assert bound < 1
        print(f"pure depth {depth} missing or redundant: at least {groups+1} groups")
    cap = F(25,13)
    assert head(cap)+TAIL+(1+cap/3)*sum(pairs[:4]) < 1
    print("Exactly four groups force pure ternary union mass > 12/25.")


if __name__ == "__main__":
    main()
