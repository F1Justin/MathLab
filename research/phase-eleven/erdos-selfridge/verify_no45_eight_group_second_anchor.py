"""The shallow cofactor 11 is required at an eight-group budget."""

from fractions import Fraction as F
from pathlib import Path
from sys import argv

from prepare_no45_absorbed_roots import HIGH, LOW, RESERVE, ceilings
from prepare_no45_calibrated_roots import calibrated_costs
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_no45_seven_group_shape import bounds, envelope, matchings


GROUPS = 8
EXTRA = F(59,100)


def deep_average(p, weights):
    s,e,l = (1-EXTRA)*p/3,EXTRA*p,(1-p)/3
    ordinary = max(s+l,e)
    marked = max(s,e,l)
    mass = sum(weights)
    clear = F(3,4)*(ordinary+marked)*mass
    short_shared = (max(F(3,5)*ordinary,s+F(3,4)*l)
                    +max(F(3,5)*marked,s,F(3,4)*l))*mass
    short_extra = (max(e,F(3,5)*(s+l))+max(e,F(3,5)*max(s,l)))*mass
    h4 = min(F(3,4-k)*sum(weights[k:]) for k in range(1+min(2,len(weights))))
    long_shared = (max(l,F(3,5)*ordinary)+max(l,F(3,5)*marked,F(3,2)*s))*mass+s*h4
    return max(clear,short_shared,short_extra,long_shared)


def main():
    if len(argv) != 2:
        raise SystemExit("expected the tightened suffix-moment table")
    ranks = calibrated_costs(Path(argv[1]))
    prime,composite = cofactor_types(12)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1,7)),reverse=True)
    assert deep[GROUPS-1] > max(weights[-1]/3,weights[0]/3**7)
    assert prime[:GROUPS+1] == [w for w,_,_ in ranks[:GROUPS+1]]
    assert prime[:2] == [F(3,14),F(10,77)]
    ranks = ranks[:1]+ranks[2:]
    match = matchings("short",EXTRA)
    data = {p: bounds(p,match,envelope(ranks,p,F(2),GROUPS)) for p in (LOW,HIGH)}
    best = (F(0),None)
    for n_prime in range(GROUPS+1):
        for n_comp in range(GROUPS+1-n_prime):
            n_deep = GROUPS-n_prime-n_comp
            profile = n_prime,n_comp,n_deep
            old,new = [],[]
            for p in (LOW,HIGH):
                shallow,ordinary,paired = data[p]
                base = sum(shallow[:n_prime])+ordinary*sum(composite[:n_comp])
                deep_old = ordinary*sum(deep[1:n_deep])+(paired*deep[0] if n_deep else 0)
                old.append(base+deep_old)
                new.append(base+deep_average(p,deep[:n_deep]))
            upper = min(max(old),max(new))
            best = max(best,(upper,profile))
            if max(old) >= RESERVE:
                print(profile,f"joint upper {ceilings(max(new))}/10^6",flush=True)
    upper,profile = best
    print(f"no shallow cofactor 11: maximum {ceilings(upper)}/10^6 at {profile}",flush=True)
    assert upper < RESERVE


if __name__ == "__main__":
    main()
