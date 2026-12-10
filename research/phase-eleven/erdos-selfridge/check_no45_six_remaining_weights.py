"""Exact weight and collision reductions for the six-group root geometries."""

from fractions import Fraction as F

from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_folded_pure_three_shape import TAIL


def reduce_types(ordinary, composite, deep, coefficient, rebate, reserve):
    surviving = {}
    for p in range(7):
        for c in range(7-p):
            d = 6-p-c
            total = sum(ordinary[:p] + composite[:c] + deep[:d])
            upper = coefficient * total - (rebate * deep[0] if d else 0)
            if upper >= reserve:
                surviving[p, c, d] = upper - reserve
    return surviving


def main():
    ordinary, composite = cofactor_types(8)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1, 7)), reverse=True)
    assert deep[5] > max(weights[-1]/3, weights[0]/3**7)
    assert ordinary[:6] == [F(3, 14), F(10, 77), F(4, 39), F(4, 51), F(18, 247), F(11, 184)]
    assert composite[0] == F(3, 98)
    assert deep[:2] == [F(1, 14), F(10, 231)]

    reserve = F(261175342, 10**9)
    split_reserve = 1 - F(708924144, 10**9) - TAIL
    assert split_reserve == F(36354107, 125000000)
    assert F(261175, 10**6) < reserve
    assert F(290832, 10**6) < split_reserve

    both = reduce_types(ordinary, composite, deep, F(5, 12), F(1, 12), reserve)
    assert set(both) == {(5, 0, 1), (5, 1, 0), (6, 0, 0)}
    assert both[5, 1, 0] < ordinary[3] * ordinary[4] / 4

    split = reduce_types(ordinary, composite, deep, F(113, 243), F(17, 243), split_reserve)
    assert set(split) == {(4, 0, 2), (5, 0, 1), (5, 1, 0), (6, 0, 0)}
    for p, c, d in ((4, 0, 2), (5, 1, 0)):
        slack = split[p,c,d]
        assert slack < F(17, 243) * ordinary[p-1]
        assert slack < F(65, 243) * ordinary[p-2] * ordinary[p-1]

    print("Split roots: six prime groups or five prime groups plus one deeper group.")
    print("Four common roots: the same two shapes.")


if __name__ == "__main__":
    main()
