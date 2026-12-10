"""Exact root assignments for excluding the four-group no-45 branch."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import lcm, prod

from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types


ROOT_MATCHINGS = tuple((short,long) for short,long,_ in permutations(range(3)))
LOW = (1,3)
HIGH = (10,27)


def masks(positions, count):
    return tuple(sum(1 << i for i,v in enumerate(positions) if v == j)
                 for j in range(count))


ORDINARY = tuple(masks((0,*digits),3) for digits in product(range(3),repeat=3))
MARKED = tuple(masks(digits,6) for digits in product(range(6),repeat=4))


def line_maximum(lines):
    best_value,best_denominator = 0,1

    def evaluate(num,den):
        nonlocal best_value,best_denominator
        value = min(a*num+b*den for a,b in lines)
        if value*best_denominator > best_value*den:
            best_value,best_denominator = value,den

    evaluate(*LOW)
    evaluate(*HIGH)
    for (a,b),(c,d) in combinations(lines,2):
        den,num = a-c,d-b
        if den == 0:
            continue
        if den < 0:
            num,den = -num,-den
        if LOW[0]*den < LOW[1]*num and HIGH[1]*num < HIGH[0]*den:
            evaluate(num,den)
    return best_value,best_denominator


def worst_root_bound(weights, prime_count):
    denominator = lcm(*(w.denominator for w in weights))
    masses = tuple(int(w*denominator) for w in weights)
    scale = denominator**prime_count
    additive_scale = scale//denominator
    cell = {}
    for ordinary_mask,marked_mask in product(range(16),repeat=2):
        multiplicities = tuple(((ordinary_mask >> j) & 1)+((marked_mask >> j) & 1)
                               for j in range(4))
        totals = tuple(w*m for w,m in zip(masses,multiplicities))
        union = scale-prod(denominator-v for v in totals[:prime_count])
        cell[ordinary_mask,marked_mask] = union+additive_scale*sum(totals[prime_count:])

    best_value,best_denominator = 0,1
    for ordinary in ORDINARY:
        for marked in MARKED:
            short = tuple(cell[ordinary[y],marked[y]] for y in range(3))
            long = tuple(cell[ordinary[y],marked[y+3]] for y in range(3))
            lines = tuple((short[s]-long[l],long[l]) for s,l in ROOT_MATCHINGS)
            value,denominator_local = line_maximum(lines)
            if value*best_denominator > best_value*denominator_local:
                best_value,best_denominator = value,denominator_local
    return F(best_value,best_denominator*scale)


def main():
    primes,composites = cofactor_types(6)
    weights = cofactor_weights(8)
    assert primes[:4] == [F(3,14),F(10,77),F(4,39),F(4,51)]
    assert composites[0] == F(3,98)
    assert weights[:2] == primes[:2]
    late_first = weights[0]/9
    late_second = max(weights[1]/9,weights[0]/27)
    fixed_pair = (weights[0]+weights[1])/3

    reserve = F(261,1000)
    assert F(5,3)*(fixed_pair+late_first+late_second) < reserve
    assert F(5,3)*(fixed_pair+late_first+composites[0]/3) < reserve
    assert F(5,3)*(fixed_pair+2*composites[0]/3) < reserve
    cases = (
        (tuple(primes[:4]),4,F(256,1000),"four prime first-digit groups"),
        ((*primes[:3],composites[0]),3,F(238,1000),"one composite first-digit group"),
        ((*primes[:3],3*late_first),3,F(2608,10000),"one deeper group"),
    )
    for weights,prime_count,target,description in cases:
        bound = worst_root_bound(weights,prime_count)
        assert bound < target < reserve
        print(f"{description}: repair <= {bound} < {target}",flush=True)


if __name__ == "__main__":
    main()
