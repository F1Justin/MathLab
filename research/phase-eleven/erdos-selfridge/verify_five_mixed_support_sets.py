"""Prime supports forced by the verified five-adic residuals."""

from fractions import Fraction as F
from math import prod

from verify_five_mixed_support import ranked_weights
from verify_mixed_fifteen import caps, odd_primes_through

# Each certificate entry is (moduli, mass margin in units of 10^-9, supports, other primes).
WINDOWS = (
    (10**4,None,(32,931528,15,6),(5,419437,3,4)),
    (10**5,None,(97,488663,42,9),(32,412307,22,7)),
    (10**7,54,(100,193479,43,9),(33,614344,23,7)),
    (10**7,66,(104,122928,45,10),(35,425802,24,7)),
)


def support_weights(prime_weights, count=180):
    one,two = [],[]
    for prime in prime_weights:
        two = sorted([*two,*(a*prime for a in [*one,*two])],reverse=True)[:count]
        one = sorted([*one,prime],reverse=True)[:count]
    assert two[-1] > F(2,997)*prime_weights[0]
    return two


def main():
    parameters = caps(list(odd_primes_through(997)))
    factors = sorted((c/(p-1) for p,c in parameters.items()),reverse=True)
    weights = support_weights(factors)
    assert factors[9] > F(2,997)
    moduli = ranked_weights(parameters)
    linear_moduli = ranked_weights(parameters,max_five_exponent=1)
    for cutoff,size,full,linear in WINDOWS:
        for mode,source,multiplier,row in (
                ('all',moduli,F(1,3),full),('exact exponent one',linear_moduli,F(4,15),linear)):
            count,reported_margin,supports,primes = row
            reserve = sum(source[:count-1])+F(reported_margin,10**9)
            support_upper = multiplier*sum(weights[:supports-1])
            used = factors[:primes-1]
            union_upper = multiplier*(prod(1+x for x in used)-1-sum(used))
            assert max(support_upper,union_upper) < reserve
            print('P+ <=',cutoff,'size exponent',size,mode,
                  'supports >=',supports,'other primes >=',primes,flush=True)


if __name__ == '__main__':
    main()
