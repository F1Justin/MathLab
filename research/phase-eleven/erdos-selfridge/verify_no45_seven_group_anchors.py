"""Necessary shallow labels in the seven-group root geometry."""

from fractions import Fraction as F

from prepare_no45_absorbed_roots import HIGH, LOW, RESERVE, ceilings
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_no45_seven_group_shape import bounds, envelope, matchings
from verify_no45_ten_without_five import rank_costs


def max_budget(shallow, usual, paired, composite, deep, groups):
    best = F(0)
    for n_prime in range(groups+1):
        for n_comp in range(groups-n_prime+1):
            n_deep = groups-n_prime-n_comp
            paid = sum(shallow[:n_prime]) + usual*sum(composite[:n_comp]+deep[1:n_deep])
            if n_deep:
                paid += paired*deep[0]
            best = max(best, paid)
    return best


def main():
    ranks = rank_costs()
    prime, composite = cofactor_types(11)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1, 7)), reverse=True)
    assert deep[6] > max(weights[-1]/3, weights[0]/3**7)
    assert prime[:8] == [w for w, _, _ in ranks[:8]]
    assert prime[:2] == [F(3, 14), F(10, 77)]
    omit7 = ranks[1:]
    omit11 = ranks[:1]+ranks[2:]
    endpoints = [LOW+(HIGH-LOW)*i/4 for i in range(5)]
    table7 = {p: envelope(omit7, p, F(2), 7) for p in endpoints}
    table11 = {p: envelope(omit11, p, F(2), 7) for p in endpoints}
    maxima = [F(0)]*4
    for left, right in zip(endpoints, endpoints[1:]):
        midpoint = (left+right)/2
        extra = (1-midpoint)/(3*midpoint)
        fixed = matchings("short", extra)
        for p in (left, right):
            shallow, usual, paired = bounds(p, fixed, table7[p])
            absent = max_budget(shallow, usual, paired, composite, deep, 7)
            six_rest = max_budget(shallow, usual, paired, composite, deep, 6)
            ordinary = max(p*extra, (1-p*extra)/3)
            marked = max(p*extra, (1-p)/3, p*(1-extra)/3)
            only_ordinary = six_rest + ordinary*prime[0]
            only_marked = six_rest + marked*prime[0]
            other_primes, _, _ = bounds(p, fixed, table11[p])
            absent11 = max_budget(other_primes, usual, paired, composite, deep, 7)
            maxima = [max(a,b) for a,b in zip(maxima, (absent, only_ordinary, only_marked, absent11))]

    for description, upper in zip(("no shallow 7", "shallow 7 has only the ordinary label",
                                   "shallow 7 has only the marked label", "no shallow 11"), maxima):
        print(f"{description}: upper {ceilings(upper)}/10^6", flush=True)
        assert upper < RESERVE


if __name__ == "__main__":
    main()
