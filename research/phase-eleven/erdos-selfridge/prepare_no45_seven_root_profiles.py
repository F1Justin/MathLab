"""Rational endpoint data for finite root checks with seven folded groups."""

from fractions import Fraction as F
from sys import argv, stderr

from prepare_no45_absorbed_roots import HIGH, LOW, RESERVE, SCALE, ceilings
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_folded_pure_three_shape import TAIL, head
from verify_no45_seven_group_shape import bounds, envelope, matchings
from verify_no45_ten_without_five import rank_costs


def geom(name):
    if name == "shallow":
        return LOW, HIGH, F(2), RESERVE, lambda d: d == 0
    if name == "missing81":
        cap = F(162, 83)
        return F(29, 83), F(30, 83), cap, 1-head(cap)-TAIL, lambda d: True
    if name == "one-deep":
        return LOW, HIGH, F(2), RESERVE, lambda d: d == 1
    raise SystemExit("choose shallow, missing81 or one-deep")


def main():
    if len(argv) != 2:
        raise SystemExit("choose shallow, missing81 or one-deep")
    mode = argv[1]
    low, high, cap, reserve, allowed_depth = geom(mode)
    ranks = rank_costs()
    prime, composite = cofactor_types(12)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1, 7)), reverse=True)
    assert deep[6] > max(weights[-1]/3, weights[0]/3**7)
    assert prime[:7] == [w for w, _, _ in ranks[:7]]
    assert prime[:2] == [F(3, 14), F(10, 77)]

    endpoints = [low+(high-low)*i/4 for i in range(5)]
    precomputed = {p: envelope(ranks,p,cap,7) for p in endpoints}
    survivors = set()
    for left, right in zip(endpoints, endpoints[1:]):
        centre = (left+right)/2
        extra = (1-centre)/(3*centre)
        available = matchings("short", extra)
        for p in (left, right):
            costs, usual, paired = bounds(p, available, precomputed[p])
            for n_prime in range(2,8):
                for n_composite in range(8-n_prime):
                    n_deep = 7-n_prime-n_composite
                    if not allowed_depth(n_deep):
                        continue
                    mass = sum(costs[:n_prime])+usual*sum(composite[:n_composite]+deep[1:n_deep])
                    if n_deep:
                        mass += paired*deep[0]
                    if mass >= reserve:
                        survivors.add((n_prime, n_composite, n_deep))
    print(mode, "types:", sorted(survivors), file=stderr)
    ceiling_down = reserve.numerator*SCALE//reserve.denominator
    print(low.numerator, low.denominator, high.numerator, high.denominator, ceiling_down)
    print(len(survivors))
    for p, c, d in sorted(survivors):
        print(p,c,d)
        print(*(ceilings(x) for x in prime[:p]+composite[:c]+deep[:d]))
        for limit in (low,high):
            for row in precomputed[limit][:p]:
                print(*(ceilings(x) for x in row))


if __name__ == "__main__":
    main()
