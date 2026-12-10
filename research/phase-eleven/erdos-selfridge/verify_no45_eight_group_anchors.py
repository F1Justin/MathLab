"""Root geometry and the first prime anchor for an eight-group budget."""

from fractions import Fraction as F
from pathlib import Path
from sys import argv

from prepare_no45_absorbed_roots import COUNTS, HIGH, LOW, RESERVE, ceilings
from prepare_no45_calibrated_roots import calibrated_costs, prefix_difference
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_no45_eight_without_five import PROFILES
from verify_no45_fourteen_without_five_fifteen import price
from verify_no45_seven_group_shape import bounds, envelope, matchings


GROUPS = 8


def group_budget(shallow, ordinary, paired, composite, deep, groups):
    masses = []
    for n_prime in range(groups+1):
        for n_comp in range(groups+1-n_prime):
            n_deep = groups-n_prime-n_comp
            upper = sum(shallow[:n_prime])+ordinary*sum(composite[:n_comp]+deep[1:n_deep])
            if n_deep:
                upper += paired*deep[0]
            masses.append(upper)
    return max(masses)


def inactive_pair(anchor, p, cap, distribution):
    costs = [price(*anchor, s, l, p, cap) for s,l in COUNTS]
    maximum = F(0)
    for ordinary in range(-1,4):
        for marked in range(-1,8):
            counts = [(int(s==ordinary)+int(s==marked), int(l==ordinary)+int(l+4==marked))
                      for s,l,_ in distribution]
            if any(s+l > 1 for s,l in counts):
                continue
            average = sum(t*costs[COUNTS.index(count)] for count, (_,_,t) in zip(counts,distribution))
            maximum = max(maximum,average)
    return maximum


def maximum(ranks, composite, deep, low, high, cap, mode, anchor=None):
    probabilities = ((F(6,25), F(1,4), F(13,50)) if mode == "long" else
                     tuple(F(i,100) for i in (42,44,46,54,56,58,60,62,64,66,68)))
    endpoints = [low+(high-low)*i/4 for i in range(5)]
    table = {p: envelope(ranks,p,cap,GROUPS) for p in endpoints}
    upper = F(0)
    for left,right in zip(endpoints,endpoints[1:]):
        candidates = []
        for probability in probabilities:
            distribution = matchings(mode,probability)
            interval = F(0)
            for p in (left,right):
                shallow,ordinary,paired = bounds(p,distribution,table[p])
                value = group_budget(shallow,ordinary,paired,composite,deep,GROUPS)
                if anchor is not None:
                    present = group_budget(shallow,ordinary,paired,composite,deep,GROUPS-1)
                    value = max(value,present+inactive_pair(anchor,p,cap,distribution))
                interval = max(interval,value)
            candidates.append(interval)
        upper = max(upper,min(candidates))
    return upper


def report(name, upper, reserve):
    print(f"{name}: upper {ceilings(upper)}/10^6, reserve above {ceilings(reserve)-1}/10^6",
          flush=True)
    assert upper < reserve


def main():
    if len(argv) != 2:
        raise SystemExit("expected the tightened suffix-moment table")
    ranks = calibrated_costs(Path(argv[1]))
    prime,composite = cofactor_types(12)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1,7)),reverse=True)
    assert deep[GROUPS-1] > max(weights[-1]/3,weights[0]/3**7)
    assert prime[:GROUPS] == [w for w,_,_ in ranks[:GROUPS]]
    assert prime[0] == F(3,14)
    _,low,high,reserve = PROFILES[2]
    report("9 and 27 split",maximum(ranks,composite,deep,low,high,F(2),"short"),reserve)
    report("15 short, no effective 81",
           maximum(ranks,composite,deep,F(29,83),F(30,83),F(162,83),"long"),
           F(278016418,10**9))
    report("15 short, effective 81 long",
           maximum(ranks,composite,deep,F(29,81),HIGH,F(2),"long"),
           RESERVE+F(2,81)*prefix_difference())
    for mode in ("short","long"):
        report(f"shallow 7 never doubles, extra in {mode}",
               maximum(ranks[1:],composite,deep,LOW,HIGH,F(2),mode,ranks[0]),RESERVE)


if __name__ == "__main__":
    main()
