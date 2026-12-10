"""Prime cutoffs for the depth-dependent paired moduli."""

from fractions import Fraction as F

from verify_folded_by_depth import cofactor_weights, upper_bound
from verify_mixed_fifteen import SCALE, caps, ceil, odd_primes_through


def cubic_losses(primes):
    parameters = caps(primes)
    moment = 31*SCALE//2
    losses = []
    total = 0
    standard = F(10,7)
    for p in primes:
        if p < 7:
            continue
        q = p-1
        if p > 997:
            loss = ceil(4000*moment, 1701*q**3)
            total += loss
            if p <= 10**6:
                losses.append((p,loss))
        cap = parameters.get(p, standard)
        a, b = cap.numerator, cap.denominator
        moment = ceil(moment*(b*q**3+a*(7*p*p-2*p+1)), b*q**3)
    assert len(primes)+1 == 664579
    b = len(primes)
    assert 11**13 < b*4**13
    total += ceil(4000*moment, 1701*b*b*13**2*14)
    return losses, total


def first_cutoff(losses, tail, required_reserve):
    # The original caps give this loss bound through all distinct-modulus stages.
    margin = 1-F(738582927,10**9)-required_reserve
    assert margin > 0
    for p, loss in losses:
        tail -= loss
        if 8*tail*margin.denominator < margin.numerator*SCALE:
            return p, margin-F(8*tail,SCALE)
    raise ArithmeticError('no cutoff certified')


def main():
    primes = list(odd_primes_through(10**7))
    losses, tail = cubic_losses(primes)
    weights = cofactor_weights(27)
    cases = (((),0,10433), ((),16,265841), ((1,),24,389621),
             ((2,),18,550169), ((1,2),27,300953))
    for missing, budget, target in cases:
        reserve = upper_bound(weights, budget, missing)
        cutoff, gap = first_cutoff(losses, tail, reserve)
        assert cutoff <= target
        print('missing pure exponents', missing, 'pairs >=', budget+1,
              'P+ <=', cutoff, 'margin >=', gap)


if __name__ == '__main__':
    main()
