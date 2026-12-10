"""Exact root matches for the two anchors in the five-group case."""

from fractions import Fraction as F
from itertools import product
from math import lcm, prod

from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_no45_four_groups_impossible import ROOT_MATCHINGS, line_maximum, masks


RESERVE = F(261,1000)
ORDINARY = tuple(masks((0,*digits),3) for digits in product(range(3),repeat=4))


def marker_profiles(inactive):
    choices = [range(6) if i not in inactive else (-1,) for i in range(5)]
    return tuple(masks(digits,6) for digits in product(*choices))


def worst_match(weights, prime_count, inactive):
    denominator = lcm(*(w.denominator for w in weights))
    masses = tuple(int(w*denominator) for w in weights)
    scale = denominator**prime_count
    additive_scale = scale//denominator
    cell = {}
    for ordinary,marked in product(range(32),repeat=2):
        totals = [w*(((ordinary>>j)&1)+((marked>>j)&1))
                  for j,w in enumerate(masses)]
        union = scale-prod(denominator-v for v in totals[:prime_count])
        cell[ordinary,marked] = union+additive_scale*sum(totals[prime_count:])
    best_num,best_den = 0,1
    profiles = marker_profiles(inactive)
    for ordinary in ORDINARY:
        for marked in profiles:
            short = tuple(cell[ordinary[y],marked[y]] for y in range(3))
            long = tuple(cell[ordinary[y],marked[y+3]] for y in range(3))
            lines = tuple((short[s]-long[l],long[l]) for s,l in ROOT_MATCHINGS)
            num,den = line_maximum(lines)
            if num*best_den > best_num*den:
                best_num,best_den = num,den
    return F(best_num,best_den*scale)


def check_profiles(label, prime_anchor, extra_primes, composite, deep,
                   known_deep_pair=False, inactive_prime=False):
    seen = 0
    worst = F(0)
    if known_deep_pair:
        known = (prime_anchor, prime_anchor/3)
    else:
        known = (prime_anchor,)
    places = 5-len(known)
    for deep_count in range(places+1):
        for composite_count in range(places-deep_count+1):
            prime_count = places-deep_count-composite_count
            prime_part = (prime_anchor,*extra_primes[:prime_count])
            weights = (*prime_part,*composite[:composite_count],*deep[:deep_count])
            inactive = tuple(i for i,condition in ((0,inactive_prime),(4,known_deep_pair))
                             if condition)
            if known_deep_pair:
                weights = (*weights,known[-1])
            simple_bound = F(5,9)*sum(weights)-F(2,9)*sum(weights[i] for i in inactive)
            if simple_bound < RESERVE:
                continue
            bound = worst_match(weights,len(prime_part),inactive)
            assert bound < RESERVE, (label,prime_count,composite_count,deep_count,bound)
            print(f"{label}: P={prime_count}, C={composite_count}, D={deep_count},"
                  f" repair <= {bound}",flush=True)
            seen += 1
            worst = max(worst,bound)
    print(f"{label}: {seen} profiles checked with maximal repair {worst}",flush=True)


def main():
    primes,composites = cofactor_types(10)
    weights = cofactor_weights(20)
    all_deep = sorted(((w*F(1,3**(j-1)),i,j)
                       for i,w in enumerate(weights) for j in range(2,7)),reverse=True)
    assert all_deep[4][0] > max(weights[-1]/3,weights[0]/3**6)
    assert all_deep[0] == (primes[0]/3,0,2)
    assert primes[0] == F(3,14)
    deep = [row[0] for row in all_deep]

    check_profiles("ineffective 105",primes[0],primes[1:],composites,deep,
                   inactive_prime=True)
    check_profiles("missing (11,1) and (7,2)",primes[0],primes[2:],composites,deep[1:])
    check_profiles("missing (11,1) with ineffective (7,2) tag",primes[0],primes[2:],
                   composites,deep[1:],known_deep_pair=True)


if __name__ == "__main__":
    main()
