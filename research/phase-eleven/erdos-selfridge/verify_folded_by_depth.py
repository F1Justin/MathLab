"""Exact pair counts for depth-dependent forbidden five-adic prefixes."""

from fractions import Fraction as F

from verify_mixed_fifteen import caps, odd_primes_through


def cofactor_weights(count):
    parameters = caps(list(odd_primes_through(997)))
    ranked = [F(1)]
    for p, cap in parameters.items():
        factors = [F(1)] + [cap/p**e for e in range(1,5)]
        ranked = sorted((w*f for w in ranked for f in factors), reverse=True)[:count+1]
    assert ranked[-1] > max(F(2,998), F(2,7**5))
    assert ranked[:2] == [F(1), F(3,14)]
    return ranked[1:]


def upper_bound(weights, budget, skipped_powers):
    cutoff = 8
    best = [F(0)]*(budget+1)
    for j in range(1,cutoff+1):
        deletes = 2 if j in skipped_powers else 1
        prefixes = 5**j - (2-deletes)
        prefix_sum = F(0)
        retained_sum = F(0)
        layer = [F(0)]
        for used, weight in enumerate(weights[:budget], 1):
            prefix_sum += weight
            if used > deletes:
                retained_sum += weight
            layer.append(min(retained_sum, prefix_sum*(prefixes-deletes)/prefixes)/3**j)
        best = [max(best[n-m]+layer[m] for m in range(n+1)) for n in range(budget+1)]
    return best[budget]+budget*weights[0]/3**(cutoff+1)


def main():
    weights = cofactor_weights(27)
    for missing, budget in (((),16), ((1,),24), ((2,),18), ((1,2),27)):
        bound = upper_bound(weights, budget, missing)
        assert bound < F(261,1000)
        print('missing pure exponents', missing, 'pair budget', budget, 'mass <=', bound)


if __name__ == '__main__':
    main()
