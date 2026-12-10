"""Five-multiple counts from the no-three, no-five comparison."""

from fractions import Fraction as F

from verify_mixed_fifteen import backwards, caps, distant_cubic, law, odd_primes_through, score


def top_weights(parameters, cap3, count):
    weights = [F(1)]
    stages = [(3,cap3), *((p,c) for p,c in parameters.items() if p <= 997)]
    for p, cap in stages:
        factors = [F(1)] + [cap/p**e for e in range(1,8)]
        weights = sorted((w*f for w in weights for f in factors), reverse=True)[:count]
    ranked = sorted((w/5**e for w in weights for e in range(1,8)), reverse=True)[:count]
    assert ranked[-1] > max(F(2,5*998), F(2,5*3**8), F(1,5**8))
    assert ranked[0] == F(1,5) > ranked[1]
    return ranked[1:]


def main():
    primes = list(odd_primes_through(10**7))
    parameters = caps(primes)
    cap3 = F(6,5)
    data = backwards(parameters, distant_cubic(primes))
    loss = score(data, law(3,cap3), law(5,0))
    assert loss < F(459,1000)
    weights = top_weights(parameters, cap3, 60)
    for has_five, budget in ((True,27),(False,56)):
        needed = F(541,1000)*(F(4,5) if has_five else F(1))
        used = sum(weights[:budget])
        assert used < needed
        print('modulus 5 present:', has_five, 'additional classes >=', budget+1,
              'gap >=', needed-used, flush=True)


if __name__ == '__main__':
    main()
