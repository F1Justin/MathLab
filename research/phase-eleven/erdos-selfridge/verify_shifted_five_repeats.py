"""Exact tail products for shifted five-adic folding."""

from fractions import Fraction as F

from check_shifted_five_structures import ROWS, main as check_windows
from verify_folded_prime_cutoffs import cubic_losses
from verify_mixed_fifteen import SCALE, caps, ceil, odd_primes_through


STANDARD_CAP = F(10, 7)


def products():
    primes = list(odd_primes_through(10**7))
    parameters = caps(primes)
    losses, tail = cubic_losses(primes)
    prime_position = loss_position = 0
    divisor_product = SCALE
    result = {}
    for bound in ROWS:
        while primes[prime_position] <= bound:
            p = primes[prime_position]
            if p >= 7:
                cap = parameters.get(p, STANDARD_CAP)
                stage_denominator = cap.denominator*(p-1)
                divisor_product = ceil(
                    divisor_product*(stage_denominator+cap.numerator),
                    stage_denominator,
                )
            prime_position += 1
            if prime_position == len(primes):
                break
        while loss_position < len(losses) and losses[loss_position][0] <= bound:
            tail -= losses[loss_position][1]
            loss_position += 1
        cubic_tail = F(tail, SCALE) if bound <= 1_000_000 else F(9, 10**6)
        result[bound] = F(divisor_product, SCALE), cubic_tail
    return result


def scaled_loss(value):
    return ceil(value.numerator*10**9, value.denominator)


def main():
    for bound,(product,tail) in products().items():
        w, h = scaled_loss(product), scaled_loss(tail)
        expected_w, expected_h = ROWS[bound]
        assert (w,h) == (expected_w,expected_h)
        print(f"P+ <= {bound}: W <= {w}/10^9, H <= {h}/10^9", flush=True)
    check_windows()


if __name__ == "__main__":
    main()
