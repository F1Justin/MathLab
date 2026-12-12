"""A nine-group budget when the literal modulus 7 is missing."""

from fractions import Fraction as F
from pathlib import Path
from sys import argv

from prepare_no45_absorbed_roots import ceilings
from prepare_no45_calibrated_roots import calibrated_costs
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_no45_eight_group_second_anchor import deep_average
from verify_no45_eight_without_five import PROFILES
from verify_no45_seven_group_shape import bounds, envelope, matchings


GROUPS = 9


def maximum(ranks, composite, deep, low, high, cap, mode, joint):
    endpoints = [low+(high-low)*i/4 for i in range(5)]
    table = {p: envelope(ranks,p,cap,GROUPS) for p in endpoints}
    best = (F(0),None)
    for left,right in zip(endpoints,endpoints[1:]):
        centre = (left+right)/2
        probability = F(59,100) if joint else (1-centre)/(3*centre) if mode == "short" else F(1,4)
        distribution = matchings(mode,probability)
        data = {p: bounds(p,distribution,table[p]) for p in (left,right)}
        for n_prime in range(GROUPS+1):
            for n_comp in range(GROUPS+1-n_prime):
                n_deep = GROUPS-n_prime-n_comp
                profile = n_prime,n_comp,n_deep
                greedy,full = [],[]
                for p in (left,right):
                    shallow,ordinary,paired = data[p]
                    base = sum(shallow[:n_prime])+ordinary*sum(composite[:n_comp])
                    greedy.append(base+ordinary*sum(deep[1:n_deep])+paired*sum(deep[:min(1,n_deep)]))
                    if joint:
                        full.append(base+deep_average(p,deep[:n_deep]))
                upper = min(max(greedy),max(full)) if joint else max(greedy)
                best = max(best,(upper,profile))
    return best


def main():
    if len(argv) != 2:
        raise SystemExit("expected the tightened suffix-moment table")
    ranks = calibrated_costs(Path(argv[1]))
    prime,composite = cofactor_types(12)
    cofactor = cofactor_weights(25)
    deep = sorted((w/3**j for w in cofactor for j in range(1,7)),reverse=True)
    assert deep[GROUPS-1] > max(cofactor[-1]/3,cofactor[0]/3**7)
    assert prime[:GROUPS] == [w for w,_,_ in ranks[:GROUPS]]
    assert ranks[0][0] == F(3,14) and all(v == 0 for v in ranks[0][1]+ranks[0][2])
    for i,((name,low,high,reserve),cap) in enumerate(zip(PROFILES,(F(18,11),F(54,29),F(2),F(2)))):
        reserve += cap/42
        for mode in ("short","long","both"):
            upper,profile = maximum(ranks,composite,deep,low,high,cap,mode,i==3 and mode=="short")
            print(f"{name}, {mode}: {ceilings(upper)}/10^6 at {profile}, "
                  f"reserve above {ceilings(reserve)-1}/10^6",flush=True)
            assert upper < reserve


if __name__ == "__main__":
    main()
