"""Put the uniform 5-coordinate directly after the admissible prime cutoff."""

from fractions import Fraction as F

from verify_five_window import SCALE as WEIGHT_SCALE, remaining_weights
from verify_mixed_fifteen import (
    backwards, caps, ceil_fraction, distant_cubic, law, odd_primes_through, score,
)


def main():
    primes = list(odd_primes_through(10**7))
    original = caps(primes)
    terminal = distant_cubic(primes)
    cutoffs = (73, 89, 113, 127, 151, 197, 251)
    reserves = {}
    for b in cutoffs:
        stages = [(p,c) for p,c in original.items() if p <= b]
        stages.append((5,F(1)))
        stages.extend((p,c) for p,c in original.items() if p > b)
        bound = score(backwards(dict(stages),terminal), law(3,F(2)), law(5,0))
        reserves[b] = 1-bound
        print('P+ <=', b, 'loss <=', ceil_fraction(bound*10**9), '/ 10^9', flush=True)
    assert reserves[73] > 0
    for maximum in (1_000_000,2_000_000,3_000_000,5_000_000,10_000_000,30_000_000,
                    100_000_000,1_000_000_000,10_000_000_000):
        tails = remaining_weights(primes,cutoffs,maximum,later_caps=original)
        passed = [b for b in cutoffs if F(tails[b],WEIGHT_SCALE) < reserves[b]]
        if passed:
            b = min(passed)
            margin = reserves[b] - F(tails[b],WEIGHT_SCALE)
            print('m <=',maximum,'P+ <=',b,'positive margin >=',int(margin*10**9),'/ 10^9',flush=True)


if __name__ == '__main__':
    main()
