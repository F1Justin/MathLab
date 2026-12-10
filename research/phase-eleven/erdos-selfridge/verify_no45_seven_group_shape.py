"""Force the root geometry in the seven- and eight-group ranges."""

from fractions import Fraction as F

from prepare_no45_absorbed_roots import COUNTS, ceilings
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_no45_eight_without_five import PROFILES
from verify_no45_fourteen_without_five_fifteen import price
from verify_no45_ten_without_five import rank_costs


def envelope(ranks, p, cap, groups):
    zeros = [F(0)]*3
    tail = [price(F(2, 998), zeros, zeros, s, l, p, cap) for s, l in COUNTS]
    ranked = [None]*groups
    for i in reversed(range(len(ranks))):
        w, gate, common = ranks[i]
        tail = [max(b, price(w, gate, common, s, l, p, cap))
                for b, (s, l) in zip(tail, COUNTS)]
        if i < groups:
            ranked[i] = tail
    return ranked


def matchings(mode, probability):
    if mode == "both":
        return [(s, l, F(1, 12)) for s in range(4) for l in range(4) if s != l]
    standard = [(s, l, (1-probability)/6) for s in range(3) for l in range(3) if s != l]
    extra = [(3, i, probability/3) if mode == "short" else (i, 3, probability/3) for i in range(3)]
    return standard+extra


def bounds(p, data, table):
    plain = [sum(t*(p*(s == i)+(1-p)*(l == i)) for s, l, t in data) for i in range(4)]
    marked = [sum(t*(p*(s == i)+(1-p)*(l+4 == i)) for s, l, t in data) for i in range(8)]
    placements = [tuple(COUNTS.index((int(b == s)+int(c == s), int(b == l)+int(c == l+4)))
                        for s, l, _ in data) for b in range(4) for c in range(8)]
    probabilities = [t for _, _, t in data]
    prime = [max(sum(t*row[i] for t, i in zip(probabilities, pos)) for pos in placements)
             for row in table]
    return prime, max(plain)+max(marked), max(max(plain), 2*max(marked))


def maximum(ranks, cap, groups, composite, deep, low, high, mode):
    endpoints = [low+(high-low)*i/4 for i in range(5)]
    table = {p: envelope(ranks, p, cap, groups) for p in endpoints}
    worst = F(0)
    for left, right in zip(endpoints, endpoints[1:]):
        centre = (left+right)/2
        probability = (1-centre)/(3*centre) if mode == "short" else F(1, 4)
        data = matchings(mode, probability)
        for p in (left, right):
            shallow, usual, paired = bounds(p, data, table[p])
            for n_prime in range(groups+1):
                for n_comp in range(groups-n_prime+1):
                    n_deep = groups-n_prime-n_comp
                    m = sum(shallow[:n_prime])+usual*sum(composite[:n_comp]+deep[1:n_deep])
                    if n_deep:
                        m += paired*deep[0]
                    worst = max(worst, m)
    return worst


def main():
    ranks = rank_costs()
    prime, composite = cofactor_types(12)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1, 7)), reverse=True)
    assert deep[7] > max(weights[-1]/3, weights[0]/3**7)
    assert prime[:8] == [w for w, _, _ in ranks[:8]]
    for groups in (7, 8):
        open_profiles = set()
        print("group budget", groups, flush=True)
        for (name, low, high, reserve), cap in zip(PROFILES, (F(18, 11), F(54, 29), F(2), F(2))):
            for mode in ("short", "long", "both"):
                value = maximum(ranks, cap, groups, composite, deep, low, high, mode)
                print(f"{name}, {mode}: upper {ceilings(value)}/10^6, "
                      f"reserve above {ceilings(reserve)-1}/10^6", flush=True)
                if value >= reserve:
                    open_profiles.add((name, mode))
        assert ("9 and 27 in the same branch", "short") in open_profiles
        if groups == 7:
            assert open_profiles == {("9 and 27 in the same branch", "short")}, open_profiles
        else:
            assert open_profiles <= {("9 and 27 in the same branch", "short"),
                                     ("9 and 27 in the same branch", "long"),
                                     ("9 and 27 split", "short")}, open_profiles


if __name__ == "__main__":
    main()
