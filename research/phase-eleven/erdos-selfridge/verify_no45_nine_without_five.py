"""Absorbed-stage comparison at both divisor counts two and three."""

from fractions import Fraction as F

from prepare_no45_absorbed_roots import COUNTS, HEAD, HIGH, LOW, RESERVE, ceilings, cost
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_mixed_fifteen import caps, odd_primes_through
from verify_no45_eight_without_five import bounds


def rank_costs():
    full_empty = uniform_empty = F(1)
    power_sums = [F(0)]*4
    early_loss = F(0)
    result = []
    for q, cap in caps(list(odd_primes_through(997))).items():
        uniform_empty *= 1-F(1, q)
        for j in range(4):
            power_sums[j] += F(1, q**(j+1))
        s1, s2, s3, s4 = power_sums
        pair_sum = (s1*s1-s2)/2
        tail_four = 1-uniform_empty*(F(25, 27)+(s1+s2)/3)
        tail_six = 1-uniform_empty*((1+s1+s2+s3+pair_sum+s4)/3+F(4, 9)*(1+s1)+F(52, 243))
        nonzero = 1-uniform_empty
        delta = 1-1/cap
        threshold = (q-1)*delta
        assert threshold.denominator == 1 and threshold >= 1
        early_loss += cap*F(3)**(1-threshold.numerator)/(q-1)
        assert early_loss < HEAD
        twos = (HEAD-early_loss)*max(F(1, q)/tail_four, F(9, 2*q*q)/nonzero)
        threes = ((HEAD-early_loss)*max(F(1, q)/tail_six, F(81, 2*q*q)/nonzero)
                  if q >= 11 else 1/cap)
        density = lambda a: cap if a >= delta else 1/(1-a)
        losses = [[F(0)], [F(0)]]
        weight = cap/q
        for i, (x, future) in enumerate(((2, twos), (3, threes))):
            future = min(future, 1/cap)
            a = F(x, q-1)
            for count in (1, 2):
                b = a+F(count, q)
                stage = cap*(max(F(0), b-delta)-max(F(0), a-delta))
                saving = count*weight-stage-(density(b)-density(a))*future
                assert 0 <= saving <= count*weight
                losses[i].append(saving)
        g2 = [full_empty*z for z in losses[0]]
        g3 = [F(4, 27)*full_empty*min(a, b) for a, b in zip(*losses)]
        result.append((weight, g2, g3))
        full_empty *= 1-weight
    return sorted(result, reverse=True)


def prime_envelope(ranks, p):
    tail = [cost(F(2, 998), [F(0)]*3, s, l, p) for s, l in COUNTS]
    top = [None]*9
    for i in reversed(range(len(ranks))):
        weight, g2, g3 = ranks[i]
        tail = [max(z, cost(weight, g2, s, l, p)-g3[s+l]) for z, (s,l) in zip(tail, COUNTS)]
        if i < len(top):
            top[i] = tail
    return top


def main():
    prime, composite = cofactor_types(12)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1, 7)), reverse=True)
    assert deep[8] > max(weights[-1]/3, weights[0]/3**7)
    ranks = rank_costs()
    assert prime[:9] == [w for w, _, _ in ranks[:9]]
    endpoints = [LOW+(HIGH-LOW)*i/4 for i in range(5)]
    probabilities = [F(i, 100) for i in (34, 36, 38, 40, 42, 44, 46, 48, 50)]
    geometry = {(p, probability): bounds(p, probability, "short", prime_envelope(ranks, p))
                for p in endpoints for probability in probabilities}
    best = (F(0), None)
    for left, right in zip(endpoints, endpoints[1:]):
        for n_prime in range(10):
            for n_comp in range(10-n_prime):
                n_deep = 9-n_prime-n_comp
                leftover = sum(composite[:n_comp]+deep[1:n_deep])
                candidates = []
                for probability in probabilities:
                    endpoint_costs = []
                    for p in (left, right):
                        shallow, normal, paired = geometry[p, probability]
                        mass = sum(shallow[:n_prime])+normal*leftover
                        if n_deep:
                            mass += paired*deep[0]
                        endpoint_costs.append(mass)
                    candidates.append(max(endpoint_costs))
                best = max(best, (min(candidates), (n_prime, n_comp, n_deep)))
    upper, shape = best
    print("nine-group budget, modulus 5 missing:", ceilings(upper), "/ 10^6 at", shape)
    assert upper < RESERVE


if __name__ == "__main__":
    main()
