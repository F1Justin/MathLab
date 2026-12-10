"""Upper bounds on intersections of groups of distinct cofactor residue classes."""

from fractions import Fraction
from functools import lru_cache
from math import gcd

from verify_mixed_fifteen import caps, odd_primes_through

SCALE = 10**9
PRIMES = (3,7,11,13,17,19,23,29,31,37,41,43,47)


def prime_rates():
    parameters = caps(list(odd_primes_through(997)))
    parameters[3] = Fraction(2)
    return {q:max([Fraction(2,998), *(c/p for p,c in parameters.items() if p >= q)])
            for q in PRIMES}


RATES = prime_rates()


@lru_cache(None)
def weight(modulus):
    bound = Fraction(1)
    for p in PRIMES:
        if modulus % p:
            continue
        bound *= RATES[p]
        modulus //= p
        while modulus % p == 0:
            bound /= p
            modulus //= p
    assert modulus == 1
    return -(-bound.numerator*SCALE // bound.denominator)


def divisor_closed_sets(size):
    current = {(1,)}
    for _ in range(1,size):
        following = set()
        for divisors in current:
            used = set(divisors)
            rank = next(i for i,p in enumerate(PRIMES) if p not in used)
            possible = {PRIMES[rank]}
            possible.update(d*p for d in divisors for p in PRIMES[:rank] if d*p not in used)
            for m in possible:
                if all(m//p in used for p in PRIMES[:rank+1] if m%p == 0):
                    following.add(tuple(sorted((*divisors,m))))
        current = following
    return sorted(current)


@lru_cache(None)
def intersection_bound(modulus, groups):
    """Upper bound after fixing one congruence class modulo modulus."""
    result = weight(modulus)
    for j, group in enumerate(groups):
        others = groups[:j] + groups[j+1:]
        with_group = sum(intersection_bound(modulus//gcd(modulus,d)*d, others) for d in group)
        result = min(result, with_group)
    return result


def possible_partitions(divisors, count, threshold):
    # The group containing cofactor 1 already contains the whole space.
    candidates = divisors[1:]
    size = 1 << len(candidates)
    sums = [0]*size
    subsets = [()]*size
    for mask in range(1,size):
        bit = mask & -mask
        d = candidates[bit.bit_length()-1]
        sums[mask] = sums[mask^bit] + weight(d)
        subsets[mask] = (d, *subsets[mask^bit])

    def partitions(remaining, groups_left):
        if sums[remaining] < groups_left*threshold:
            return
        if groups_left == 1:
            yield (subsets[remaining],)
            return
        first = remaining & -remaining
        chosen = remaining
        while chosen:
            if chosen & first and sums[chosen] >= threshold:
                for others in partitions(remaining^chosen, groups_left-1):
                    yield (subsets[chosen], *others)
            chosen = (chosen-1) & remaining

    yield from partitions(size-1, count-1)


def check_groups(size, count, threshold):
    ideals = divisor_closed_sets(size)
    tested = 0
    for i, divisors in enumerate(ideals):
        if i%64 == 0:
            intersection_bound.cache_clear()
        for groups in possible_partitions(divisors, count, threshold):
            tested += 1
            bound = intersection_bound(1,groups)
            if bound >= threshold:
                raise AssertionError((divisors,groups,bound,threshold))
    print(f'{count} groups, {size} cofactors: {len(ideals)} divisor-closed sets; '
          f'{tested} partitions reach every separate group bound; all intersections < {threshold}/{SCALE}',
          flush=True)


def main():
    check_groups(10,5,SCALE//4)


if __name__ == '__main__':
    main()
