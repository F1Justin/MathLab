"""Exact ranking in the five-coordinate folding argument."""

from fractions import Fraction as F

from verify_mixed_fifteen import caps, odd_primes_through


def main():
    parameters = caps(list(odd_primes_through(997)))
    candidates = [F(1)]
    for p,c in parameters.items():
        factors = [F(1)] + [c/p**e for e in range(1,5)]
        candidates = sorted((x*y for x in candidates for y in factors),reverse=True)[:32]
    assert candidates[-1] > max(F(2,998), F(2,7**5))
    assert candidates[:2] == [F(1), F(3,14)]
    # The first term is d=1. In the extremal list, discard the heaviest positive cofactor.
    rest = candidates[2:]
    other_supports = sum(rest[:6])/2
    pairs = sorted((v/3**j for v in rest for j in range(1,6)),reverse=True)
    assert pairs[13] > max(candidates[-1]/3, rest[0]/3**6)
    other_pairs = sum(pairs[:14])
    triple_groups = F(5,9)*sum(candidates[1:4])
    assert candidates[3] > candidates[1]/3
    assert other_supports < F(246,1000)
    assert other_pairs < F(259163,10**6)
    assert triple_groups < F(249,1000)
    print('six further supports <=',other_supports)
    print('fourteen further pairs <=',other_pairs)
    print('three triple-label groups <=',triple_groups)


if __name__ == '__main__':
    main()
