"""Exact window refinements from the guarded upper bounds on twisting loss."""

from verify_five_window import SCALE, remaining_weights
from verify_mixed_fifteen import caps, odd_primes_through


# Each loss was rounded up with denominator 10**9 in the guarded replay.
WINDOWS = (
    (73, 987050751, 12123056, 18136),
    (89, 963603059, 2401181, 2859),
    (113, 929240776, 1382107, 83305),
    (127, 924813879, 1367219, 6802),
)


def main():
    primes = list(odd_primes_through(997))
    parameters = caps(primes)
    for prime, loss, bound, margin in WINDOWS:
        reserve = (10**9-loss)*(SCALE//10**9)
        tails = remaining_weights(primes, (prime,), bound, later_caps=parameters)
        difference = reserve-tails[prime]
        assert difference > margin*(SCALE//10**9)
        assert difference//(SCALE//10**9) == margin
        previous = remaining_weights(primes, (prime,), bound-1, later_caps=parameters)
        assert previous[prime] >= reserve
        print(f"m <= {bound}, P+ <= {prime}: strict margin > {margin}/10^9")


if __name__ == "__main__":
    main()
