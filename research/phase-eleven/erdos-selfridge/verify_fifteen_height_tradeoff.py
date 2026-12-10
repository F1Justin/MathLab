"""Five-adic height and pure-power alternatives without a multiple of 15."""

from fractions import Fraction as F

from verify_mixed_fifteen import (
    HEIGHT_BREAKPOINTS, SCALE, backwards, caps, ceil, ceil_fraction, law, odd_primes_through, score,
)

LAST = 60_000


def tail_coefficient(primes):
    moment, tail = SCALE, 0
    for p in primes:
        if p <= LAST:
            continue
        q = p-1
        tail += ceil(4000*moment, 1701*q**3)
        moment = ceil(moment*(7*q**3+10*(7*p*p-2*p+1)), 7*q**3)
    b = len(primes)
    assert b == 664578 and 11**13 < b*4**13
    return tail+ceil(4000*moment, 1701*b*b*13**2*14)


def main():
    primes = list(odd_primes_through(10**7))
    parameters = caps(primes)
    parameters.update({p:F(p-1,p-1-t) for p,t in HEIGHT_BREAKPOINTS.items()})
    last_base = max(parameters)
    parameters.update({p:F(10,7) for p in primes if last_base < p <= LAST})
    data = backwards(parameters, tail_coefficient(primes))
    height_two_five = law(5,0,(F(5,19),F(1,19)))
    cases = (
        ('v5(Q) <= 1', law(3,2), law(5,0,(F(1,4),))),
        ('higher pure 3 covered; 5 or 25 missing or nested', law(3,F(9,5)), law(5,F(100,79))),
        ('higher pure 3 covered; v5(Q) <= 2', law(3,F(9,5)), height_two_five),
        ('v3(Q) = 4, v5(Q) = 2, 27 removed in the larger branch',
         law(3,0,(F(24,41),F(9,41),F(3,41),F(1,41))), height_two_five),
    )
    for case, three, five in cases:
        bound = score(data,three,five)
        assert bound < 1
        print(case, 'loss <=', ceil_fraction(bound*10**9), '/ 10^9', flush=True)


if __name__ == '__main__':
    main()
