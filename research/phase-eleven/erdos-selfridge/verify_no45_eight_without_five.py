"""Root matching averages without modulus five for each pure-ternary geometry."""

from fractions import Fraction as F

from prepare_no45_absorbed_roots import COUNTS, RESERVE, ceilings, cost
from prepare_no45_final_deep_case import rank_bounds
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_folded_pure_three_shape import TAIL, head


PROFILES = (
    ("missing effective 9", F(5, 11), F(1, 2), 1-head(F(18, 11))-TAIL),
    ("missing effective 27", F(11, 29), F(12, 29), 1-head(F(54, 29))-TAIL),
    ("9 and 27 split", F(11, 27), F(4, 9), F(36354107, 125000000)),
    ("9 and 27 in the same branch", F(1, 3), F(10, 27), RESERVE),
)


def prime_envelope(ranks, p, count):
    tail = [cost(F(2, 998), [F(0)]*3, s, l, p) for s, l in COUNTS]
    top = [None]*count
    for i in reversed(range(len(ranks))):
        weight, gain = ranks[i]
        tail = [max(z, cost(weight, gain, s, l, p)) for z, (s, l) in zip(tail, COUNTS)]
        if i < count:
            top[i] = tail
    return top


def bounds(p, probability, compatibility, table):
    matchings = [(s, l, (1-probability)/12) for s in range(4) for l in range(4) if s != l]
    matchings += [(4, i, probability/4) if compatibility == "short" else (i, 4, probability/4)
                  for i in range(4)]
    ordinary = [sum(t*(p*(s == i)+(1-p)*(l == i)) for s, l, t in matchings)
                for i in range(5)]
    marked = [sum(t*(p*(s == i)+(1-p)*(l+5 == i)) for s, l, t in matchings)
              for i in range(10)]
    positions = [tuple(COUNTS.index((int(b == s)+int(c == s), int(b == l)+int(c == l+5)))
                       for s, l, _ in matchings) for b in range(5) for c in range(10)]
    weights = [t for _, _, t in matchings]
    prime = [max(sum(t*row[i] for t, i in zip(weights, vector)) for vector in positions)
             for row in table]
    return prime, max(ordinary)+max(marked), max(max(ordinary), 2*max(marked))


def maximum(low, high, compatibility, groups, ranks, composite, deep):
    endpoints = [low+(high-low)*i/4 for i in range(5)]
    tables = {p: prime_envelope(ranks, p, groups) for p in endpoints}
    best = (F(0), None)
    for left, right in zip(endpoints, endpoints[1:]):
        midpoint = (left+right)/2
        allowed_mass = midpoint if compatibility == "short" else 1-midpoint
        extra_mass = max((1-allowed_mass)/4, allowed_mass/5)
        for p in (left, right):
            shallow, usual, paired = bounds(p, extra_mass/allowed_mass, compatibility, tables[p])
            for n_prime in range(groups+1):
                for n_comp in range(groups-n_prime+1):
                    n_deep = groups-n_prime-n_comp
                    payment = sum(shallow[:n_prime])+usual*sum(composite[:n_comp]+deep[1:n_deep])
                    if n_deep:
                        payment += paired*deep[0]
                    best = max(best, (payment, (n_prime, n_comp, n_deep)))
    return best


def main():
    prime, composite = cofactor_types(12)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1, 7)), reverse=True)
    assert deep[9] > max(weights[-1]/3, weights[0]/3**7)
    ranks = rank_bounds()
    assert prime[:10] == [w for w, _ in ranks[:10]]
    for groups in (8, 10):
        survives = []
        print("group budget", groups)
        for label, low, high, reserve in PROFILES:
            for compatibility in ("short", "long"):
                mass, shape = maximum(low, high, compatibility, groups, ranks, composite, deep)
                print(f"{label}, extra on {compatibility}: {ceilings(mass)}/10^6, "
                      f"reserve above {ceilings(reserve)-1}/10^6, shape {shape}")
                if mass >= reserve:
                    survives.append((label, compatibility))
        expected = [] if groups == 8 else [("9 and 27 in the same branch", "short")]
        assert survives == expected, (groups, survives)


if __name__ == "__main__":
    main()
