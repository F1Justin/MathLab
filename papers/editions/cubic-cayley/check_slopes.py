"""Reproduce the finite slope checks for the cubic Cayley colouring report."""

from itertools import product


def common_slopes(values, prime):
    common = set(range(prime))
    for step in range(1, (prime + 1) // 2):
        inverse = pow(step, -1, prime)
        slopes = {
            (values[(x + step) % prime] - values[x]) * inverse % prime
            for x in range(prime)
        }
        common.intersection_update(slopes)
    return common


def check_frobenius(characteristic, modulus):
    degree = len(modulus) - 1
    assert degree in (2, 3) and modulus[-1] == 1
    # A quadratic or cubic is irreducible precisely when it has no root.
    for value in range(characteristic):
        evaluation = sum(coefficient * value**i for i, coefficient in enumerate(modulus))
        assert evaluation % characteristic != 0

    # Reduce X^p - X, the slope at increment X minus the required slope 1,
    # multiplied by X. A nonzero remainder rules out the common slope.
    coefficients = [0] * (characteristic + 1)
    coefficients[1] = -1
    coefficients[-1] = 1
    for power in range(characteristic, degree - 1, -1):
        leading = coefficients[power] % characteristic
        for offset, coefficient in enumerate(modulus):
            coefficients[power - degree + offset] -= leading * coefficient
    remainder = [coefficient % characteristic for coefficient in coefficients[:degree]]
    assert any(remainder)
    print(f"F_{characteristic**degree}: remainder of X^{characteristic} - X = {remainder}")


def main():
    minimum = min(len(common_slopes(values, 5)) for values in product(range(5), repeat=5))
    assert minimum == 1
    print("F_5: all 3125 functions have a common slope, and the minimum count is 1.")

    for prime in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        slopes = common_slopes([pow(x, 3, prime) for x in range(prime)], prime)
        assert bool(slopes) == (prime == 5 or prime % 3 == 1)
        assert (0 in slopes) == (prime % 3 == 1)
        print(f"F_{prime}: common slopes of X^3 = {sorted(slopes)}")

    check_frobenius(2, (1, 1, 1))
    check_frobenius(2, (1, 1, 0, 1))
    check_frobenius(3, (1, 0, 1))


if __name__ == "__main__":
    main()
