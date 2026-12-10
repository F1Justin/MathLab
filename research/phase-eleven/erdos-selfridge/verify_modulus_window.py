"""Absolute size bounds for moduli with at least four different prime factors."""

from fractions import Fraction
from itertools import chain
from math import isqrt

from verify_smooth_support import (
    check_anchor, exp_bounds, largest_weights, small_prime_caps, smooth_reserve_at,
)

SCALE = 10**10


def odd_primes_through(limit):
    sieve = bytearray([1]) * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit - p*p)//p + 1)
    return (p for p in range(3, limit + 1, 2) if sieve[p])


def upper_scaled_root(p, degree):
    """Smallest integer at least SCALE * p**(1/degree)."""
    target = p * SCALE**degree
    value = 1 << ((target.bit_length() + degree - 1)//degree)
    while True:
        following = ((degree - 1)*value + target//value**(degree - 1))//degree
        if following >= value:
            upper = value + int(value**degree < target)
            if not (upper - 1)**degree < target <= upper**degree:
                raise ArithmeticError("integer root did not bracket its target")
            return upper
        value = following


def euler_products(cutoffs, degree):
    early = small_prime_caps()
    scaled_product = SCALE
    answer = {}
    checkpoints = iter(sorted(cutoffs))
    checkpoint = next(checkpoints)
    # The sentinel flushes the last checkpoint even when its endpoint is prime.
    for p in chain(odd_primes_through(max(cutoffs)), [max(cutoffs) + 1]):
        while p > checkpoint:
            answer[checkpoint] = Fraction(scaled_product, SCALE)
            checkpoint = next(checkpoints, None)
            if checkpoint is None:
                return answer
        root = upper_scaled_root(p, degree)
        if p in early:
            num, den = early[p].as_integer_ratio()
        elif p <= 1000:
            num, den = 2*(p - 1), p - 2
        else:
            num, den = 25*(p - 1), 19*(p - 2)
        # C_p/(p**(1-1/degree)-1) <= (num/den) * root/(p*SCALE - root).
        bottom = den*(p*SCALE - root)
        top = bottom + num*root
        scaled_product = (scaled_product*top + bottom - 1)//bottom
    raise ArithmeticError("unreached checkpoint")


def main():
    lo, hi = check_anchor()
    log2_lo, log2_hi = Fraction(69314, 100000), Fraction(69315, 100000)
    assert exp_bounds(log2_lo)[1] < 2 < exp_bounds(log2_hi)[0]
    cutoffs = (2_000_000, 10_000_000)
    products = euler_products(cutoffs, 6)
    margin = smooth_reserve_at(cutoffs[0], 6*lo + log2_lo, 6*hi + log2_hi,
                               Fraction(6, 25), 4)
    assert margin > Fraction(275, 10_000) and products[cutoffs[0]] < 247134
    assert margin > products[cutoffs[0]] / 10**7
    weights = largest_weights(False, 9)
    supports = largest_weights(True, 3)
    assert margin - products[cutoffs[0]]/10**8 > max(sum(weights[:4]), supports[0])
    margin = smooth_reserve_at(cutoffs[1], 7*lo, 7*hi, Fraction(6, 25), 4)
    assert margin > Fraction(503, 10_000) and products[cutoffs[1]] < 1461297
    # No floating point sixth root of 10**55 is needed.
    assert 146_000**6 < 10**31
    tail = products[cutoffs[1]] / (146_000 * 10**4)
    assert margin - tail > max(sum(weights), sum(supports))
    for b, upper in products.items():
        print(f"B={b}: scaled Euler product <= {upper}")
    print("m <= 10^42: at least 1 modulus with four or more different primes")
    print("m <= 10^48: at least 5 such moduli on at least 2 supports")
    print("m <= 10^55: at least 10 such moduli on at least 4 supports")


if __name__ == "__main__":
    main()
