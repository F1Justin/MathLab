"""Unbounded-rank prime and height tests in the branch without a multiple of 15."""

from fractions import Fraction as F

from verify_mixed_fifteen import (
    backwards, caps, ceil_fraction, distant_cubic, law, odd_primes_through, score,
)

HEIGHT_POINTS = (
    2,3,4,4,6,6,8,8,12,12,12,16,16,16,18,24,24,24,24,24,32,32,32,32,32,
    32,36,48,48,48,48,48,48,48,48,58,64,64,64,64,64,64,64,72,72,72,72,80,
    80,80,95,96,
)


def main():
    primes = list(odd_primes_through(10**7))
    original = caps(primes)
    tail = distant_cubic(primes)
    all_three, all_five = law(3,F(2)), law(5,F(4,3))
    for missing in (31,37):
        parameters = {p:c for p,c in original.items() if p != missing}
        bound = score(backwards(parameters,tail), all_three, all_five)
        print('no prime', missing, 'loss <=', ceil_fraction(bound*10**9), '/ 10^9', flush=True)
        if missing == 31:
            assert bound < 1
    small = [p for p in original if p <= 257]
    assert len(small) == len(HEIGHT_POINTS)
    breakpoints = dict(zip(small,HEIGHT_POINTS))
    parameters = {p:F(p-1,p-1-breakpoints[p]) if p <= 257 else F(100,67) for p in original}
    profile = [F(9,14), F(3,14), F(1,14)]
    height = score(backwards(parameters,tail),law(3,0,profile),all_five)
    print('3-height <= 3, loss <=', ceil_fraction(height*10**9), '/ 10^9', flush=True)
    assert height < 1
    eligible = [p for p in original if p <= 499]
    low, high = 0, len(eligible)
    while high-low > 1:
        trial = (high+low)//2
        ps = eligible[:trial]
        loss = score(backwards({p:original[p] for p in ps},0),all_three,all_five)
        if loss < 1:
            low = trial
        else:
            high = trial
    ps = eligible[:low]
    loss = score(backwards({p:original[p] for p in ps},0),all_three,all_five)
    assert loss < 1
    print('primes through',ps[-1],'rank at most',low+2,'loss <=',
          ceil_fraction(loss*10**9),'/ 10^9; hence rank >=',low+3,flush=True)


if __name__ == '__main__':
    main()
