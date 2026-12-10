"""Prime and modulus windows for a multiple of five in an odd distinct covering."""

from fractions import Fraction

from verify_modulus_window import odd_primes_through

SCALE = 10**30
MAX_MULTIPLIER = 10
LAST_STAGE = 10_000
PAPER_CUTOFF = 10**7


def ceiling(numerator, denominator):
    return -(-numerator // denominator)


def small_multipliers(p, numerator, denominator):
    """Distribution of 1+T after mapping multipliers larger than 10 to 1."""
    total = denominator * p**MAX_MULTIPLIER
    masses = [total - numerator * p**(MAX_MULTIPLIER - 1) + numerator]
    masses.extend(numerator * (p-1) * p**(MAX_MULTIPLIER - d)
                  for d in range(2, MAX_MULTIPLIER + 1))
    assert sum(masses) == total
    return masses, total


def starting_masses(include_five):
    threes, den3 = small_multipliers(3, 2, 1)
    fives, den5 = small_multipliers(5, 1, 1) if include_five else ([1], 1)
    masses = {}
    for d3, w3 in enumerate(threes, 1):
        for d5, w5 in enumerate(fives, 1):
            x = d3 * d5
            masses[x] = masses.get(x, 0) + w3 * w5
    return {x: ceiling(v*SCALE, den3*den5) for x, v in masses.items()}


def advance_moments(p, second, third):
    q = p-1
    return (ceiling(second * (7*q*q + 10*(3*p-1)), 7*q*q),
            ceiling(third * (7*q**3 + 10*(7*p*p-2*p+1)), 7*q**3))


def finite_stages(primes, masses, mean, second, third):
    """Bound the hinge from the full mean and a downwards-truncated multiplier."""
    cutoff = 3*LAST_STAGE//10 + 2
    losses = {}
    for p in primes:
        if p < 7:
            continue
        if p > LAST_STAGE:
            break
        q = p-1
        shortfall = sum((3*q - 10*x)*v for x, v in masses.items() if 10*x < 3*q)
        losses[p] = ceiling(10*mean - 3*q*SCALE + shortfall, 7*q)
        distribution, den = small_multipliers(p, 10, 7)
        following = {}
        for x, weight in masses.items():
            for d in range(1, min(MAX_MULTIPLIER, (cutoff-1)//x) + 1):
                state = x*d
                following[state] = following.get(state, 0) + weight*distribution[d-1]
        masses = {x: ceiling(weight, den) for x, weight in following.items()}
        mean = ceiling(mean*(7*q + 10), 7*q)
        second, third = advance_moments(p, second, third)
    return losses, second, third


def distant_stages(primes, second, third, third_moment_ratio):
    # Section 4.3 of Dai–Li–Li–Yi gives the last cubic bound for an initial D3.
    tail = Fraction(8082310506662, 10**18) * third_moment_ratio
    total = ceiling(tail.numerator*SCALE, tail.denominator)
    for p in primes:
        if p <= LAST_STAGE:
            continue
        q = p-1
        total += min(ceiling(25*second, 21*q*q), ceiling(4000*third, 1701*q**3))
        second, third = advance_moments(p, second, third)
    return total


def remaining_weights(primes, cutoffs, maximum, resolution=128, later_caps=None):
    """Upper masses for smooth five-multiples strictly above maximum."""
    bins = (maximum**resolution).bit_length() - 1
    weights = [SCALE] + [0]*bins
    total = SCALE
    tails = {}
    for p in primes:
        if p > max(cutoffs):
            break
        num, den = (2, 1) if p == 3 else (1, 1) if p == 5 else (10, 7)
        if p >= 7 and later_caps is not None:
            cap = later_caps[p]
            num, den = cap.numerator, cap.denominator
        step = (p**resolution - 1).bit_length()
        positive = [0]*(bins+1)
        for i in range(step, bins+1):
            positive[i] = (weights[i-step] + positive[i-step])//p
        weights = [(old if p != 5 else 0) + num*pos//den
                   for old, pos in zip(weights, positive)]
        bottom = (p-1)*den
        top = num + (bottom if p != 5 else 0)
        total = ceiling(total*top, bottom)
        if p in cutoffs:
            tails[p] = total - sum(weights)
    return tails


def main():
    primes = list(odd_primes_through(PAPER_CUTOFF))
    base, _, _ = finite_stages(primes, starting_masses(False), 2*SCALE,
                               5*SCALE, 31*SCALE//2)
    full, second, third = finite_stages(primes, starting_masses(True), 5*SCALE//2,
                                        75*SCALE//8, 31*115*SCALE//64)
    tail = distant_stages(primes, second, third, Fraction(115, 32))
    cutoffs = (197, 199, 251, 281, 307, 331, 347, 373, 397, 421, 499)
    reserve = {b: SCALE-tail-sum(base[p] if p <= b else full[p] for p in base)
               for b in cutoffs}
    assert reserve[197] > 64*SCALE//10_000
    print('P+ <= 197: surviving mass >=', Fraction(reserve[197], SCALE))
    for maximum in (200_000_000, 300_000_000, 500_000_000, 1_000_000_000, 10_000_000_000):
        weights = remaining_weights(primes, cutoffs, maximum)
        successful = [p for p in cutoffs if weights[p] < reserve[p]]
        if successful:
            p = min(successful)
            print('m <=', maximum, 'P+ <=', p, 'margin >=', Fraction(reserve[p]-weights[p], SCALE))
        if maximum == 1_000_000_000:
            assert weights[499] < reserve[499]


if __name__ == '__main__':
    main()
