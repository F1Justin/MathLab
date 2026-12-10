"""Use the full-cap prefix products to retain several divisor-count discounts."""

from fractions import Fraction as F

from prepare_no45_absorbed_roots import COUNTS, HEAD, HIGH, LOW, RESERVE, ceilings, cost
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_mixed_fifteen import caps, odd_primes_through
from verify_no45_eight_without_five import bounds


LAST_COUNT = 12
TERNARY = [F(0), F(1, 3)] + [F(4, 3**d) for d in range(2, 2*LAST_COUNT)]


def extend(weights, q, cap):
    stop = len(weights)
    multiplier = [F(0), 1-cap/q] + [cap*(q-1)/q**d for d in range(2, stop)]
    result = [F(0)]*stop
    for x, probability in enumerate(weights[1:], 1):
        if probability:
            for d in range(1, (stop-1)//x+1):
                result[x*d] += probability*multiplier[d]
    return result


def initial_product_mass(value, product):
    return sum(TERNARY[d]*product[value//d] for d in range(1, value+1) if value % d == 0)


def rank_costs():
    full = [F(0), F(1)] + [F(0)]*(LAST_COUNT-1)
    uniform = [F(0), F(1)] + [F(0)]*(2*LAST_COUNT-2)
    uniform_mean = F(1)
    early_loss = F(0)
    result = []
    for q, cap in caps(list(odd_primes_through(997))).items():
        delta = 1-1/cap
        threshold = (q-1)*delta
        assert threshold.denominator == 1 and threshold >= 1
        threshold = threshold.numerator
        if threshold < len(uniform):
            end = sum((threshold-i)*initial_product_mass(i, uniform) for i in range(1, threshold))
            early = 2*uniform_mean-threshold+end
        else:
            early = F(3)**(1-threshold)
        early_loss += cap*early/(q-1)
        assert early_loss < HEAD
        uniform = extend(uniform, q, F(1))
        uniform_mean *= F(q, q-1)
        nonzero = 1-uniform[1]
        whole_tail = F(1)
        losses = [[F(0)]*3 for _ in range(LAST_COUNT+1)]
        weight = cap/q
        for x in range(2, LAST_COUNT+1):
            whole_tail -= initial_product_mass(2*x-3, uniform)+initial_product_mass(2*x-2, uniform)
            tail_at_twice = whole_tail-initial_product_mass(2*x-1, uniform)
            future = 1/cap
            if q >= 3**((x+1)//2):
                ratio = max(F(1, q)/tail_at_twice, F(3**((3*x+1)//2-1), 2*q*q)/nonzero)
                future = min(future, (HEAD-early_loss)*ratio)
            a = F(x, q-1)
            density = lambda z: cap if z >= delta else 1/(1-z)
            for m in (1, 2):
                b = a+F(m, q)
                stage = cap*(max(F(0), b-delta)-max(F(0), a-delta))
                saving = m*weight-stage-(density(b)-density(a))*future
                assert 0 <= saving <= m*weight
                losses[x][m] = saving if x == 2 else min(losses[x-1][m], saving)
        gate = [sum(full[k]*losses[2*k][m] for k in range(1, LAST_COUNT//2+1))
                for m in range(3)]
        common = [sum(TERNARY[t]*full[k]*losses[t*k][m]
                      for t in range(3, LAST_COUNT+1) for k in range(1, LAST_COUNT//t+1))
                  for m in range(3)]
        result.append((weight, gate, common))
        full = extend(full, q, cap)
    return sorted(result, reverse=True)


def prime_envelope(ranks, p, groups):
    tail = [cost(F(2, 998), [F(0)]*3, s, l, p) for s, l in COUNTS]
    top = [None]*groups
    for i in reversed(range(len(ranks))):
        weight, gate, common = ranks[i]
        tail = [max(z, cost(weight, gate, s, l, p)-common[s+l]) for z, (s,l) in zip(tail, COUNTS)]
        if i < len(top):
            top[i] = tail
    return top


def main():
    groups = 10
    prime, composite = cofactor_types(12)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1, 7)), reverse=True)
    assert deep[groups-1] > max(weights[-1]/3, weights[0]/3**7)
    ranks = rank_costs()
    assert prime[:groups] == [w for w, _, _ in ranks[:groups]]
    endpoints = [LOW+(HIGH-LOW)*i/4 for i in range(5)]
    probabilities = [F(i, 100) for i in (40, 42, 44, 46, 48, 50)]
    table = {p: prime_envelope(ranks, p, groups) for p in endpoints}
    geometry = {(p, probability): bounds(p, probability, "short", table[p])
                for p in endpoints for probability in probabilities}
    best = (F(0), None)
    for left, right in zip(endpoints, endpoints[1:]):
        for n_prime in range(groups+1):
            for n_comp in range(groups-n_prime+1):
                n_deep = groups-n_prime-n_comp
                leftover = sum(composite[:n_comp]+deep[1:n_deep])
                candidates = []
                for probability in probabilities:
                    costs = []
                    for p in (left, right):
                        shallow, normal, paired = geometry[p, probability]
                        mass = sum(shallow[:n_prime])+normal*leftover
                        if n_deep:
                            mass += paired*deep[0]
                        costs.append(mass)
                    candidates.append(max(costs))
                best = max(best, (min(candidates), (n_prime, n_comp, n_deep)))
    upper, shape = best
    print("ten-group budget, modulus 5 missing:", ceilings(upper), "/ 10^6 at", shape)
    assert upper < RESERVE


if __name__ == "__main__":
    main()
