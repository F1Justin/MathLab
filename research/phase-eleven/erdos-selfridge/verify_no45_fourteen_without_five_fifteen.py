"""Uniform use of all five root digits if both literal moduli are absent."""

from fractions import Fraction as F

from prepare_no45_absorbed_roots import COUNTS, ceilings
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_no45_eight_without_five import PROFILES
from verify_no45_ten_without_five import rank_costs


def price(weight, gate, common, s, l, p, ternary_cap):
    cutoff = ternary_cap/9
    central = ternary_cap*common[s+l]/2
    if not s:
        return (1-p)*l*weight-(1-p-cutoff)*gate[l]-central
    if not l:
        return p*s*weight-(p-cutoff)*gate[s]-central
    return weight-(p-cutoff)*gate[2]-(1-2*p)*gate[1]-central


def weighted_prime_envelope(ranks, p, ternary_cap, groups):
    zeros = [F(0)]*3
    tail = [price(F(2, 998), zeros, zeros, s, l, p, ternary_cap) for s, l in COUNTS]
    top = [None]*groups
    for i in reversed(range(len(ranks))):
        w, gate, common = ranks[i]
        tail = [max(b, price(w, gate, common, s, l, p, ternary_cap))
                for b, (s,l) in zip(tail, COUNTS)]
        if i < groups:
            _, short, long, double_short, mixed, double_long = tail
            top[i] = max((double_short+long)/5, (double_long+short)/5,
                         (7*short+3*long+mixed)/20, (7*long+3*short+mixed)/20)
    return top


def main():
    groups = 14
    prime, composite = cofactor_types(16)
    weights = cofactor_weights(30)
    deep = sorted((w/3**j for w in weights for j in range(1, 7)), reverse=True)
    assert deep[groups-1] > max(weights[-1]/3, weights[0]/3**7)
    ranks = rank_costs()
    assert prime[:groups] == [w for w, _, _ in ranks[:groups]]
    for (name, low, high, reserve), cap in zip(PROFILES, (F(18, 11), F(54, 29), F(2), F(2))):
        best = (F(0), None)
        for p in (low, high):
            shallow = weighted_prime_envelope(ranks, p, cap, groups)
            usual, paired = (2-p)/5, 2*(1-p)/5
            for n_prime in range(groups+1):
                for n_comp in range(groups-n_prime+1):
                    n_deep = groups-n_prime-n_comp
                    mass = sum(shallow[:n_prime])+usual*sum(composite[:n_comp]+deep[1:n_deep])
                    if n_deep:
                        mass += paired*deep[0]
                    best = max(best, (mass, (n_prime, n_comp, n_deep)))
        mass, shape = best
        print(f"{name}: {ceilings(mass)}/10^6 at {shape}, reserve above {ceilings(reserve)-1}/10^6", flush=True)
        assert mass < reserve


if __name__ == "__main__":
    main()
