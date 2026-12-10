"""Exact arithmetic for smooth-support.md. Run with Python 3.8+."""

from fractions import Fraction as F
from itertools import combinations
from math import factorial, isqrt, prod


def exp_bounds(x):
    """Enclose exp(x) for nonnegative small rational x."""
    assert 0 <= x < 26
    lower = sum(x**i / factorial(i) for i in range(25))
    first = x**25 / factorial(25)
    return lower, lower + first / (1 - x / 26)


def check_anchor():
    primes = [p for p in range(2, 1001)
              if all(p % d for d in range(2, isqrt(p) + 1))]
    small_product = prod(F(p, p - 1) for p in primes)
    assert small_product > F(12350, 1000)
    lo, hi = F(230258, 100000), F(230259, 100000)
    assert exp_bounds(lo)[1] < 10 < exp_bounds(hi)[0]
    gamma_upper = sum(F(1, j) for j in range(1, 1001)) - 3 * lo
    assert gamma_upper < F(578, 1000)
    assert exp_bounds(F(578, 1000))[1] < F(1783, 1000)
    return lo, hi


def restricted_charge(delta):
    # Schroeder, Table 2 (upward-rounded numerators in units of 10^-24).
    early = F(911526588327781710324674 + 18325457568679109084577
              + 7049461894318239645850, 10**24)
    assert early < F(936902, 10**6)
    ratio = F(1, 2) / (1 - delta) * (F(1000 - 12) / (2 * delta * (1000 - 2) - 10))**5
    return F(936902, 10**6) + ratio * F(174, 10**6)


def smooth_reserve(power, log_ten, delta, degree):
    cutoff = 10**power
    lo, hi = (power * x for x in log_ten)
    return smooth_reserve_at(cutoff, lo, hi, delta, degree)


def smooth_reserve_at(cutoff, lo, hi, delta, degree):
    """Use certified lower/upper bounds lo, hi for log(cutoff)."""
    assert delta <= F(1, 2) and degree * (1 - delta) > 3
    assert 3 * 1000 - 1 <= degree * (1 - delta) * (1000 - 2)
    i4 = sum(F(factorial(4), factorial(4 - j)) / lo**j for j in range(5))
    prime_sum_factor = (1 + F(3, 2) / lo) * (2 + 4 * i4 / lo) - 1 - F(1, 2) / hi
    tail = (28851 * F(1783, 12350)**degree
            * (1 + F(1, 2) / lo**2)**6 / (1 - F(1, 2) / lo**2)**(6 - degree)
            * F(cutoff, cutoff - 2)**2 * hi**(degree - 1) * prime_sum_factor / cutoff)
    return 1 - restricted_charge(delta) - tail


def small_prime_caps():
    primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61)
    deltas = (0, 0, F(1, 5), F(1, 3), F(6, 11), F(29, 50), F(11, 17),
              F(16, 25), F(19, 27), F(18, 25), F(37, 50), F(29, 39),
              F(31, 41), F(34, 45), F(19, 25), F(37, 50), F(37, 50))
    return {p: F(p - 1, p - 2) / (1 - delta) for p, delta in zip(primes, deltas)}


def largest_weights(group_by_support, count):
    caps = small_prime_caps()
    offset = int(group_by_support)
    singles = sorted((c / (p - offset) for p, c in caps.items()), reverse=True)
    later = F(2 * 66, 65 * (67 - offset))
    assert later < singles[4] and singles[0] <= 1
    ranked = sorted((prod(v) for v in combinations(singles, 4)), reverse=True)
    last = ranked[count - 1]
    assert later * prod(singles[:3]) < last
    assert prod(singles[:5]) < last
    if not group_by_support:
        assert ranked[0] / 3 < last
    return ranked[:count]


def main():
    bounds = check_anchor()
    million = smooth_reserve(6, bounds, F(6, 25), 4)
    ten_million = smooth_reserve(7, bounds, F(6, 25), 4)
    hundred_million = smooth_reserve(8, bounds, F(199, 500), 5)
    billion = smooth_reserve(9, bounds, F(199, 500), 5)
    assert million > F(36, 10000)
    assert ten_million > F(503, 10000)
    assert hundred_million > F(596, 10000)
    assert billion > F(6217, 100000)
    full = F(62924, 10**6)
    moduli = largest_weights(False, 12)
    supports = largest_weights(True, 4)
    assert sum(moduli[:9]) < ten_million and sum(supports[:3]) < ten_million
    assert sum(moduli[:11]) < hundred_million and sum(supports) < hundred_million
    assert sum(moduli) < billion and sum(supports) < billion
    assert sum(moduli) < full and sum(supports) < full
    print("P+ <= 10^6: reserve > 0.0036")
    print("P+ <= 10^7: reserve > 0.0503, at least 10 moduli and 4 radicals")
    print("P+ <= 10^8: reserve > 0.0596, at least 12 moduli and 5 radicals")
    print("P+ <= 10^9: reserve > 0.06217, at least 13 moduli and 5 radicals")
    print("Unrestricted P+: reserve > 0.062924, at least 13 moduli and 5 radicals")


if __name__ == "__main__":
    main()
