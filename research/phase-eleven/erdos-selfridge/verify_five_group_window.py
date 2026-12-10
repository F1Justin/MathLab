"""An exact cofactor window in the five-group no-45 case."""

from fractions import Fraction as F
from math import gcd, isqrt

from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_mixed_fifteen import caps, odd_primes_through


RESERVE = 1-F(738824658,10**9)
FOUR = F(4699,18018)
EPSILON = RESERVE-FOUR
LIMITS = (53209,12297,2842,656,151,35,8)
EXPECTED = (
    (1739,10703,5003), (554,3311,1667), (177,1001,577),
    (57,259,193), (16,77,59), (5,19,19), (1,7,7),
)


def four_group_upper_bound():
    assert EPSILON == F(1714328039,4504500000000)
    weights = cofactor_weights(12)
    primes,composites = cofactor_types(6)
    pairs = sorted((w/3**j for w in weights for j in range(1,6)),reverse=True)
    assert pairs[4] > max(weights[-1]/3,weights[0]/3**6)
    assert pairs[:5] == [w/3 for w in primes[:5]]
    b1,b2,b3,b4,b5 = pairs[:5]
    total = F(5,3)*(b1+b2+b3+b4)
    only_one = total-F(2,3)*b2
    bounds = (
        F(5,3)*(b2+b3+b4+b5),
        F(5,3)*(b1+b3+b4+b5),
        total-F(2,3)*b1,
        only_one-F(5,3)*(b4-b5),
        only_one-b2/3,
        only_one-F(2,3)*b4,
        only_one-3*b3*b4,
    )
    assert max(bounds) < FOUR

    deep_1,deep_2 = weights[0]/9,weights[1]/9
    assert deep_2 > weights[0]/27
    composite = composites[0]/3
    subtypes = ((deep_1,deep_2),(deep_1,composite),(composite,composite))
    assert all(F(5,3)*(b1+b2+x+y)<FOUR for x,y in subtypes)
    assert max(F(547,2142),F(30013,126126),F(4699,18018)) == FOUR
    assert weights[0] == F(3,14)
    return weights[0]


def cofactor_window(max_weight):
    assert 4*max_weight/3**8 < EPSILON
    parameters = caps(list(odd_primes_through(997)))
    assert all(parameters[p]**4 < p for p in (7,11,13))
    assert 2**4 < 17
    for j,upper in enumerate(LIMITS,1):
        fourth_power = (4/(3**j*EPSILON))**4
        assert upper**3 <= fourth_power < (upper+1)**3

    maximum = LIMITS[0]
    smallest_prime = list(range(maximum+1))
    for p in range(2,isqrt(maximum)+1):
        if smallest_prime[p] != p:
            continue
        for d in range(p*p,maximum+1,p):
            if smallest_prime[d] == d:
                smallest_prime[d] = p

    counts = [0]*len(LIMITS)
    largest_d = [0]*len(LIMITS)
    largest_p = [0]*len(LIMITS)
    for d in range(7,maximum+1):
        if gcd(d,30) != 1:
            continue
        value = F(1,d)
        rest = d
        while rest > 1:
            p = smallest_prime[rest]
            value *= parameters.get(p,F(10,7))
            while rest % p == 0:
                rest //= p
        for index,upper in enumerate(LIMITS):
            if d > upper or 4*value < 3**(index+1)*EPSILON:
                break
            counts[index] += 1
            largest_d[index] = d
            largest_p[index] = max(largest_p[index],p)
    records = tuple(zip(counts,largest_d,largest_p))
    assert records == EXPECTED
    for j,(count,d,p) in enumerate(records,1):
        print(f"depth {j}: {count} cofactors, d <= {d}, P+ <= {p}")


def deepest_group_pure_shape(max_weight):
    for depth,forced in ((4,4),(5,5),(6,6),(7,10)):
        cap = 1/(F(1,2)+F(1,3**forced))
        blend = (cap-F(6,5))/F(4,5)
        loss = (1-blend)*F(459243,10**6)+blend*F(738824658,10**9)
        assert FOUR+4*max_weight/3**depth < 1-loss
        print(f"A depth-{depth} group forces {forced} mutually disjoint pure ternary classes.")


if __name__ == "__main__":
    highest = four_group_upper_bound()
    cofactor_window(highest)
    deepest_group_pure_shape(highest)
