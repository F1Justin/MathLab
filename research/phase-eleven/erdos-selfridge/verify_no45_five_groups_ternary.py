"""Exact root assignments for ternary restrictions with five folded groups."""

from fractions import Fraction as F
from itertools import product
from math import lcm, prod

from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_folded_pure_three_shape import head, TAIL
from verify_no45_four_groups_impossible import ROOT_MATCHINGS, line_maximum, masks


ORDINARY = tuple(masks((0,*digits),3) for digits in product(range(3),repeat=4))
MARKED = tuple(masks(digits,6) for digits in product(range(6),repeat=5))


def affine_map(low, high):
    slope = 27*(high-low)
    intercept = low-slope/3
    denominator = lcm(slope.denominator,intercept.denominator)
    return int(slope*denominator), int(intercept*denominator), denominator


def worst_root_bounds(weights, prime_count, intervals):
    denominator = lcm(*(w.denominator for w in weights))
    masses = tuple(int(w*denominator) for w in weights)
    scale = denominator**prime_count
    additive_scale = scale//denominator
    cell = {}
    for ordinary_mask,marked_mask in product(range(32),repeat=2):
        totals = [w*(((ordinary_mask >> j) & 1)+((marked_mask >> j) & 1))
                  for j,w in enumerate(masses)]
        union = scale-prod(denominator-v for v in totals[:prime_count])
        cell[ordinary_mask,marked_mask] = union+additive_scale*sum(totals[prime_count:])

    maps = tuple(affine_map(low,high) for low,high in intervals)
    maxima = [(0,1)]*len(maps)
    for ordinary in ORDINARY:
        for marked in MARKED:
            short = tuple(cell[ordinary[y],marked[y]] for y in range(3))
            long = tuple(cell[ordinary[y],marked[y+3]] for y in range(3))
            lines = tuple((short[s]-long[l],long[l]) for s,l in ROOT_MATCHINGS)
            for i,(slope,intercept,map_denominator) in enumerate(maps):
                mapped = tuple((a*slope,a*intercept+b*map_denominator) for a,b in lines)
                value,denominator_local = line_maximum(mapped)
                old_value,old_denominator = maxima[i]
                if value*old_denominator > old_value*denominator_local:
                    maxima[i] = value,denominator_local
    return tuple(F(v,d*scale*den) for (v,d),(_,_,den) in zip(maxima,maps))


def main():
    primes,composites = cofactor_types(7)
    weights = cofactor_weights(20)
    pairs = sorted((w/3**e for w in weights for e in range(1,6)),reverse=True)
    assert pairs[5] > max(weights[-1]/3,weights[0]/3**6)
    assert pairs[:5] == [w/3 for w in primes[:5]]
    assert weights[:3] == primes[:3]
    assert composites[0] < primes[1]/3

    reserve = F(261,1000)
    fixed = pairs[0]+pairs[1]
    assert F(5,3)*sum(pairs[1:6]) < reserve
    assert F(5,3)*sum(pairs[:5])-pairs[0] < reserve

    no_27_cap = F(54,29)
    no_27 = 1-head(no_27_cap)-TAIL
    split_cap = F(16,27)
    split = 1-F(708924144,10**9)-TAIL
    for cap,remaining in ((no_27_cap/3,no_27),(split_cap,split)):
        assert (1+cap)*(sum(pairs[:6])-pairs[0]) < remaining
        assert (1+cap)*(sum(pairs[:6])-pairs[1]) < remaining

    late_1,late_2,late_3 = (w/9 for w in primes[:3])
    assert late_3 > primes[0]/27
    composite = composites[0]/3
    assert (1+no_27_cap/3)*(fixed+pairs[2]+late_1+late_2) < no_27
    assert (1+no_27_cap/3)*(fixed+pairs[2]+pairs[3]+composite) < no_27
    assert (1+split_cap)*(fixed+late_1+late_2+late_3) < split
    assert (1+split_cap)*(fixed+pairs[2]+2*composite) < split
    assert (1+split_cap)*(fixed+late_1+late_2+composite) < split

    no_27_interval = (F(11,29),F(12,29))
    split_interval = (F(11,27),F(4,9))
    cases = (
        (tuple(primes[:5]),5,(no_27_interval,split_interval),"five first-digit groups"),
        ((*primes[:4],3*late_1),4,(no_27_interval,split_interval),"one deeper group"),
        ((*primes[:3],3*late_1,3*late_2),3,(split_interval,), "two deeper groups"),
    )
    for assignment,prime_count,intervals,label in cases:
        maxima = worst_root_bounds(assignment,prime_count,intervals)
        bounds = (no_27,split) if len(intervals) == 2 else (split,)
        assert all(maximum < limit for maximum,limit in zip(maxima,bounds))
        print(f"{label}: exact repair bounds {', '.join(str(v) for v in maxima)}",flush=True)


if __name__ == "__main__":
    main()
