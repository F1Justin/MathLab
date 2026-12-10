"""Exact mass comparisons before the six-group root check."""

from fractions import Fraction as F

from verify_folded_by_depth import cofactor_weights
from verify_folded_pure_three_shape import TAIL, head
from verify_mixed_fifteen import caps, odd_primes_through


def mixture(regular, compatible_mass):
    assert compatible_mass >= F(1, regular + 1)
    balanced = max((1 - compatible_mass) / regular, compatible_mass / (regular + 1))
    ordinary = max(balanced, (1 - balanced) / regular)
    marked = max(balanced, (compatible_mass - balanced) / regular,
                 (1 - compatible_mass) / regular)
    return ordinary + marked


def main():
    factors = cofactor_weights(25)
    weights = sorted((w / 3**j for w in factors for j in range(6)), reverse=True)
    assert weights[7] > max(factors[-1], factors[0] / 3**6)
    assert weights[:8] == [
        F(3, 14), F(10, 77), F(4, 39), F(4, 51),
        F(18, 247), F(1, 14), F(11, 184), F(7, 145),
    ]
    by_prime = caps(list(odd_primes_through(997)))
    leading_labels = ((7, 1), (11, 1), (13, 1), (17, 1),
                      (19, 1), (7, 2), (23, 1), (29, 1))
    assert weights[:8] == [by_prime[p] / (p * 3**(j - 1)) for p, j in leading_labels]
    w6 = sum(weights[:6])
    reserve = 1 - head(F(54, 29)) - TAIL
    assert reserve == F(70093459, 226562500) > F(309378, 10**6)

    # Four uniformly available roots, or the fifth digit of 15 open to the
    # long branch, give contradictions before considering label positions.
    assert F(47, 116) * w6 < reserve
    assert max(mixture(3, F(17, 29)), mixture(3, F(18, 29))) == F(38, 87)
    assert F(38, 87) * w6 < reserve

    # If only the short branch can use the extra digit, its biased mixture
    # of root matchings limits each complete group to this share of its weight.
    multiplier = max(mixture(3, F(11, 29)), mixture(3, F(12, 29)))
    assert multiplier == F(41, 87)
    assert reserve / multiplier == F(210280377, 320312500)
    assert multiplier * (sum(weights[:5]) + weights[7]) < reserve
    assert multiplier * (sum(weights[:7]) - weights[4]) < reserve

    slack = multiplier * w6 - reserve
    assert slack < F(23, 87) * weights[6]  # Every ordinary label is present and live.
    shallow_slack = multiplier * (sum(weights[:5]) + weights[6]) - reserve
    assert 0 < shallow_slack < F(5, 87) * weights[6]
    assert shallow_slack < F(23, 87) * weights[6]**2
    deep_slack = slack - F(5, 87) * weights[5]  # The second-level adaptive deletion.
    assert 0 < deep_slack < F(5, 87) * weights[4]
    assert deep_slack < 2 * F(23, 87) * weights[4]**2
    print(f"missing effective 27, pure-prime slack: {shallow_slack}, eliminated by overlap")
    print(f"missing effective 27, deep slack after adaptive deletion: {deep_slack}, also eliminated")

    base_reserve = F(261175342, 10**9)
    w7 = sum(weights[:7])
    assert max(mixture(4, F(1, 3)), mixture(4, F(2, 3))) == F(3, 8)
    assert F(3, 8) * w6 < base_reserve
    assert max(mixture(4, F(5, 9)), mixture(4, F(2, 3))) == F(7, 20)
    assert F(7, 20) * w7 < base_reserve
    assert sum(weights[:8]) / 3 < base_reserve
    print("no 5: at least seven groups; at least eight unless 15 forbids the long branch")
    print("no 5 or 15 classes: at least nine groups")

    split_reserve = 1 - F(708924144, 10**9) - TAIL
    assert F(43, 108) * w6 < split_reserve
    assert max(mixture(3, F(5, 9)), mixture(3, F(16, 27))) == F(35, 81)
    assert F(35, 81) * w6 < split_reserve
    assert F(3, 8) * w7 < min(reserve, split_reserve)
    print("split 9 and 27 with six groups: effective distinct 5 and 15, and 15 on the long branch")
    print("no 5 with seven groups: pure 27 present and in the same live branch as pure 9")


if __name__ == "__main__":
    main()
