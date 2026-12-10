"""Exact matching average for seven groups when no modulus equals five."""

from fractions import Fraction as F

from prepare_no45_absorbed_roots import COUNTS, HIGH, LOW, RESERVE, ceilings, cost
from prepare_no45_final_deep_case import rank_bounds
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types


def seven_prime_weights(ranks, p):
    tail = [cost(F(2, 998), [F(0)]*3, s, l, p) for s, l in COUNTS]
    top = [None]*7
    for index in reversed(range(len(ranks))):
        weight, gain = ranks[index]
        tail = [max(z, cost(weight, gain, s, l, p)) for z, (s, l) in zip(tail, COUNTS)]
        if index < len(top):
            top[index] = tail
    return top


def bounds(p, probability, table):
    matchings = [(s, l, (1-probability)/12) for s in range(4) for l in range(4) if s != l]
    matchings += [(4, l, probability/4) for l in range(4)]
    ordinary = [sum(t*(p*(s == i)+(1-p)*(l == i)) for s, l, t in matchings)
                for i in range(5)]
    marked = [sum(t*(p*(s == i)+(1-p)*(l+5 == i)) for s, l, t in matchings)
              for i in range(9)]
    types = [tuple(COUNTS.index((int(b == s)+int(c == s), int(b == l)+int(c == l+5)))
                   for s, l, _ in matchings) for b in range(5) for c in range(9)]
    probabilities = [t for _, _, t in matchings]
    prime = [max(sum(t*row[i] for t, i in zip(probabilities, vector)) for vector in types)
             for row in table]
    return prime, max(ordinary)+max(marked), max(max(ordinary), 2*max(marked))


def main():
    prime, composite = cofactor_types(9)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1, 7)), reverse=True)
    assert deep[6] > max(weights[-1]/3, weights[0]/3**7)
    ranks = rank_bounds()
    assert prime[:7] == [w for w, _ in ranks[:7]]
    endpoints = [LOW+(HIGH-LOW)*i/4 for i in range(5)]
    tables = {p: seven_prime_weights(ranks, p) for p in endpoints}
    maximum = (F(0), None)
    for low, high in zip(endpoints, endpoints[1:]):
        midpoint = (low+high)/2
        probability = (1-midpoint)/(4*midpoint)
        for p in (low, high):
            shallow, normal, paired = bounds(p, probability, tables[p])
            for n_prime in range(8):
                for n_comp in range(8-n_prime):
                    n_deep = 7-n_prime-n_comp
                    mass = sum(shallow[:n_prime])+normal*sum(composite[:n_comp]+deep[1:n_deep])
                    if n_deep:
                        mass += paired*deep[0]
                    maximum = max(maximum, (mass, (n_prime, n_comp, n_deep)))
    mass, shape = maximum
    print("seven groups without modulus 5: upper", ceilings(mass), "/ 10^6 at", shape,
          "exact", mass, flush=True)
    assert mass < RESERVE


if __name__ == "__main__":
    main()
