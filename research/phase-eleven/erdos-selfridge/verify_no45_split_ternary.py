"""Joint-loss check when the pure 9 and 27 cylinders lie in different trits."""

from fractions import Fraction as F

from verify_folded_by_depth import cofactor_weights
from verify_mixed_fifteen import backwards, caps, ceil_fraction, distant_cubic, law, odd_primes_through, score


def main():
    primes = list(odd_primes_through(10**7))
    data = backwards(caps(primes), distant_cubic(primes))
    weights, moments = law(3, F(2))
    deficit = F(2, 27)
    weights[0] += deficit
    weights[1] -= deficit
    for degree in range(1, len(moments)):
        moments[degree] -= deficit
    assert weights[1] > 0
    loss = score(data, (weights,moments), law(5, F(0)))
    weights = cofactor_weights(12)
    ranked = sorted((w/3**depth for w in weights for depth in range(1,5)),reverse=True)
    assert ranked[3] > max(weights[-1]/3, weights[0]/3**5)
    repair = (1+F(16,27))*sum(ranked[:4])
    tail = F(243,10**6)
    print("no-five loss <=",ceil_fraction(loss*10**9),"/ 10^9",flush=True)
    print("split-case loss including repair and tail <=",
          ceil_fraction((loss+repair+tail)*10**9),"/ 10^9",flush=True)
    assert loss+repair+tail < 1


if __name__ == "__main__":
    main()
