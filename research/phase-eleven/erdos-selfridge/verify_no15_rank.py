"""A finite rank comparison with no restriction on the prime powers."""

from fractions import Fraction as F
from math import prod

from verify_mixed_fifteen import backwards, ceil_fraction, law, odd_primes_through, score

# Twice the stage breakpoints, for consecutive primes from 7 through 601.
TWICE_BREAKPOINTS = (
    4, 6, 8, 8, 12, 16, 16, 20, 24, 24, 32, 32,
    32, 40, 48, 48, 48, 48, 64, 64, 64, 72, 72, 80,
    80, 96, 96, 96, 96, 96, 108, 128, 128, 128, 128, 128,
    144, 144, 144, 160, 160, 172, 192, 192, 192, 192, 192, 192,
    192, 192, 224, 240, 252, 252, 258, 258, 258, 258, 258, 268,
    268, 268, 268, 292, 316, 332, 332, 332, 332, 332, 332, 332,
    332, 332, 332, 332, 332, 332, 364, 364, 364, 364, 364, 364,
    364, 364, 396, 396, 396, 396, 412, 460, 460, 460, 460, 460,
    460, 460, 460, 460, 460, 460, 424, 412, 400, 400, 400,
)


def main():
    primes = list(odd_primes_through(601))
    assert len(primes) == 109 and primes[:2] == [3,5] and primes[-1] == 601
    assert len(primes[2:]) == len(TWICE_BREAKPOINTS)
    # A cap stays fixed at the same ordinal position when a prime is replaced.
    parameters = {p:F(2*(p-1),2*(p-1)-t)
                  for p,t in zip(primes[2:],TWICE_BREAKPOINTS)}
    assert all(1 <= c <= 2 for c in parameters.values())
    bound = score(backwards(parameters,0),law(3,2),law(5,F(4,3)))
    assert bound < 1
    print('rank <= 109: loss <=',ceil_fraction(bound*10**9),'/ 10^9',flush=True)
    larger = list(odd_primes_through(607))
    assert len(larger) == 110 and larger[-1] == 607
    period_lower = 135*prod(larger)
    print('rank >= 110: period > 10^',len(str(period_lower))-1,sep='',flush=True)


if __name__ == '__main__':
    main()
