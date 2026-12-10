"""Use the union bound for distinct prime cofactors within one prefix."""

from fractions import Fraction as F
from math import prod

from verify_mixed_fifteen import caps, odd_primes_through


def cofactor_types(count):
    parameters = caps(list(odd_primes_through(997)))
    prime = []
    composite = []
    for p, cap in parameters.items():
        factors = [cap/p**e for e in range(1,5)]
        composite = sorted([*composite, *factors[1:],
                            *(w*f for w in [*prime, *composite] for f in factors)],
                           reverse=True)[:count]
        prime = sorted([*prime, factors[0]], reverse=True)[:count]
    assert min(prime[-1], composite[-1]) > max(F(2,998), F(2,7**5))
    assert prime[0] == F(3,14) > composite[0]
    return prime, composite


def lower_root(value, degree):
    scale = 10**12
    target = value.numerator*scale**degree
    low, high = 0, scale
    while low < high:
        mid = (low+high+1)//2
        if value.denominator*mid**degree <= target:
            low = mid
        else:
            high = mid-1
    return F(low,scale)


def first_layer(prime, composite, count, deletes):
    groups = 3+deletes
    largest = F(0)
    for prime_count in range(count+1):
        p = prime[:prime_count]
        c = composite[:count-prime_count]
        product = prod(1-w for w in p)
        root = lower_root(F(product), groups)
        grouped = 3*(1-root + sum(c,F(0))/groups)
        by_items = sum(sorted([*p, *c], reverse=True)[deletes:],F(0))
        largest = max(largest, min(grouped, by_items))
    return largest/3


def upper_bound(prime, composite, budget, missing):
    weights = sorted([*prime, *composite], reverse=True)
    deletes = 2 if 1 in missing else 1
    best = [first_layer(prime, composite, m, deletes) for m in range(budget+1)]
    for j in range(2,9):
        deletes = 2 if j in missing else 1
        prefixes = 5**j-(2-deletes)
        layer = [min(sum(weights[deletes:m],F(0)),
                     sum(weights[:m],F(0))*(prefixes-deletes)/prefixes)/3**j
                 for m in range(budget+1)]
        best = [max(best[n-m]+layer[m] for m in range(n+1)) for n in range(budget+1)]
    return best[budget]+budget*weights[0]/3**9


def main():
    prime, composite = cofactor_types(30)
    for missing, budget in (((),18), ((1,),26), ((2,),20), ((1,2),30)):
        bound = upper_bound(prime, composite, budget, missing)
        assert bound < F(261,1000)
        print('missing pure exponents', missing, 'pair budget', budget, 'mass <=', bound)


if __name__ == '__main__':
    main()
