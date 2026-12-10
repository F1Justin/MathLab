"""Check the three lists of upper weights used by the integer root verifier."""

from fractions import Fraction as F

from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types


def main():
    primes,composite = cofactor_types(7)
    weights = cofactor_weights(20)
    depth = sorted((w/3**(j-1) for w in weights for j in range(2,6)),reverse=True)
    assert depth[3] > max(weights[-1]/3,weights[0]/3**5)
    assert primes[:5] == [F(3,14),F(10,77),F(4,39),F(4,51),F(18,247)]
    assert composite[:4] == [F(3,98),F(15,539),F(2,91),F(2,119)]
    assert depth[:4] == [F(1,14),F(10,231),F(4,117),F(4,153)]
    print("Prime, composite and deeper effective weights verified.")


if __name__ == "__main__":
    main()
