"""Exact weight budgets for the three-label folding branch without 45."""

from fractions import Fraction as F

from verify_folded_by_depth import cofactor_weights
from verify_mixed_fifteen import caps, odd_primes_through


def main():
    reserve = F(261,1000)
    caps_by_prime = caps(list(odd_primes_through(997)))
    weights = cofactor_weights(25)
    groups = sorted((w/3**j for w in weights for j in range(1,6)),reverse=True)
    assert groups[7] > max(weights[-1]/3, weights[0]/3**6)
    assert groups[:5] == [caps_by_prime[p]/(3*p) for p in (7,11,13,17,19)]
    assert all(a > b for a,b in zip(groups,groups[1:]) if b >= groups[4])

    for number, triples in ((3,3),(4,2),(5,1),(8,0)):
        bound = sum(groups[:number])+F(2,3)*sum(groups[:triples])
        assert bound < reserve
        print(f"at most {number} groups and {triples} triples: mass <= {bound}")

    b1,b2,b3,b4,b5 = groups[:5]
    full = F(5,3)*(b1+b2+b3+b4)
    assert F(5,3)*(b2+b3+b4+b5) < reserve
    assert F(5,3)*(b1+b3+b4+b5) < reserve
    assert full-F(2,3)*b1 < reserve

    second_pair = full-F(2,3)*b2
    assert second_pair-F(5,3)*(b4-b5) < reserve
    assert second_pair-b2/3 < reserve
    assert second_pair-b4 < reserve

    after_overlap = second_pair-3*b3*b4
    assert after_overlap < reserve
    print(f"four groups with a pair at (11,1): mass <= {after_overlap}")


if __name__ == "__main__":
    main()
