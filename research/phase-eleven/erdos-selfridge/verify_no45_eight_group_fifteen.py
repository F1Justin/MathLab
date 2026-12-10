"""Weighted two-level exclusions when modulus 15 is on the short branch."""

from fractions import Fraction as F
from pathlib import Path
from sys import argv

from prepare_no45_absorbed_roots import LOW, RESERVE, ceilings
from prepare_no45_calibrated_roots import calibrated_costs
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_no45_seven_group_shape import bounds, envelope, matchings


GROUPS = 8
HIGH = F(28,81)


def joint_average(p, deep):
    s,l = p/3,(1-p)/4
    mass = sum(deep)
    assert s <= F(3,4)*l and l <= F(3,5)*(s+l) and l <= F(3,2)*s
    h4 = min(F(3,4-k)*sum(deep[k:]) for k in range(1+min(2,len(deep))))
    return max(F(3,4)*(s+2*l)*mass,
               (s+F(3,2)*l)*mass,
               (F(3,5)*(s+l)+l)*mass,
               (F(3,5)*(s+l)+F(3,2)*s)*mass+s*h4)


def main():
    if len(argv) != 2:
        raise SystemExit("expected the tightened suffix-moment table")
    ranks = calibrated_costs(Path(argv[1]))
    prime,composite = cofactor_types(12)
    cofactor = cofactor_weights(25)
    deep = sorted((w/3**j for w in cofactor for j in range(1,7)),reverse=True)
    assert deep[GROUPS-1] > max(cofactor[-1]/3,cofactor[0]/3**7)
    assert prime[:GROUPS] == [w for w,_,_ in ranks[:GROUPS]]
    root = matchings("long",F(1,4))
    data = {p: bounds(p,root,envelope(ranks,p,F(2),GROUPS)) for p in (LOW,HIGH)}
    best = (F(0),None)
    for n_prime in range(GROUPS+1):
        for n_comp in range(GROUPS+1-n_prime):
            n_deep = GROUPS-n_prime-n_comp
            profile = n_prime,n_comp,n_deep
            old,new = [],[]
            for p in (LOW,HIGH):
                shallow,usual,paired = data[p]
                base = sum(shallow[:n_prime])+usual*sum(composite[:n_comp])
                margin = base+usual*sum(deep[1:n_deep])+(paired*deep[0] if n_deep else 0)
                old.append(margin)
                new.append(base+joint_average(p,deep[:n_deep]))
            upper = min(max(old),max(new))
            best = max(best,(upper,profile))
            if max(old) >= RESERVE:
                print(profile,f"joint upper {ceilings(max(new))}/10^6",flush=True)
    upper,profile = best
    print(f"15 short: maximum {ceilings(upper)}/10^6 at {profile}",flush=True)
    assert upper < RESERVE


if __name__ == "__main__":
    main()
