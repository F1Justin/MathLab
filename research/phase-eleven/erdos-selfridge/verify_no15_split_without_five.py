"""Joint loss when 9 and 27 use different live trits and modulus 5 is absent."""

from fractions import Fraction as F

from verify_mixed_fifteen import backwards, caps, ceil_fraction, distant_cubic, law, odd_primes_through, score


def main():
    primes = list(odd_primes_through(10**7))
    data = backwards(caps(primes), distant_cubic(primes))
    weights, moments = law(3,F(2))
    deficit = F(2,27)
    weights[0] += deficit
    weights[1] -= deficit
    for degree in range(1,len(moments)):
        moments[degree] -= deficit
    ternary = weights,moments
    for label,cap in (("no modulus 5",F(20,19)),("no modulus 5 or 25",F(100,99))):
        loss = score(data,ternary,law(5,cap))
        print(label,"and split 9/27: loss <=",ceil_fraction(loss*10**9),"/ 10^9",flush=True)
        if cap == F(100,99):
            assert loss < 1


if __name__ == "__main__":
    main()
