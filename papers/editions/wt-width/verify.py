"""Replay the exact algebra in wt-width.tex with the Python standard library."""

from collections import defaultdict
from fractions import Fraction
from math import comb


def add(*polynomials):
    result = defaultdict(Fraction)
    for polynomial in polynomials:
        for index, coefficient in polynomial.items():
            result[index] += coefficient
    return {index: coefficient for index, coefficient in result.items() if coefficient}


def scale(polynomial, factor):
    return {index: coefficient * factor for index, coefficient in polynomial.items()}


def multiply(left, right):
    result = defaultdict(Fraction)
    for i, a in left.items():
        for j, b in right.items():
            result[i + j] += a * b
    return {index: coefficient for index, coefficient in result.items() if coefficient}


def reflect(polynomial):
    return {-index: coefficient for index, coefficient in polynomial.items()}


def euler_derivative(polynomial):
    return {index: index * coefficient for index, coefficient in polynomial.items()}


def evaluate(polynomial, value):
    value = Fraction(value)
    return sum(coefficient * value**index for index, coefficient in polynomial.items())


def root_order(polynomial, root):
    # Shift by a monomial so the result is an ordinary polynomial.
    start = min(polynomial)
    derivative = {index - start: value for index, value in polynomial.items()}
    order = 0
    while evaluate(derivative, root) == 0:
        derivative = {
            index - 1: index * value for index, value in derivative.items() if index
        }
        assert derivative
        order += 1
    return order


def binomial_power(p, q, degree):
    return {j: comb(degree, j) * p ** (degree - j) * q**j for j in range(degree + 1)}


def check_poles():
    p, q, k = Fraction(2, 3), Fraction(1, 3), 3
    forward = binomial_power(p, q, 2 * k)
    reverse = binomial_power(q, p, 2 * k)
    compact_root = multiply(binomial_power(p, q, k), binomial_power(q, p, k))
    assert multiply(compact_root, compact_root) == multiply(forward, reverse)

    h = multiply({0: p, 1: q}, {0: q, 1: p})
    edge = multiply(h, {0: Fraction(9, 2), 1: Fraction(-7, 2)})
    assert edge == {
        0: 1,
        1: Fraction(31, 18),
        2: Fraction(-17, 18),
        3: Fraction(-7, 9),
    }
    heights = [sum(edge.get(j, 0) for j in range(i + 1)) for i in range(4)]
    assert heights == [1, Fraction(49, 18), Fraction(16, 9), 1]
    assert sum(value**2 for value in forward.values()) == Fraction(42635, 177147)
    assert 7 + 2 * sum(value**2 - 1 for value in heights) == Fraction(3911, 162)

    flat = scale(add(forward, reverse), Fraction(1, 2))
    nonflat = multiply(flat, edge)
    one_sided = multiply(flat, binomial_power(p, q, k))
    full_cancellation = multiply(flat, compact_root)
    poles = (Fraction(-2), Fraction(-1, 2))
    for polynomial, expected in (
        (flat, (3, 3)),
        (nonflat, (2, 2)),
        (one_sided, (0, 3)),
        (full_cancellation, (0, 0)),
    ):
        orders = tuple(root_order(compact_root, z) - root_order(polynomial, z) for z in poles)
        assert orders == expected
    print("Seven-cell energies: B = 42635/177147, H = 3911/162")
    print("Pole orders at -2 and -1/2: (3, 3), (2, 2), (0, 3), (0, 0)")


S = {-1: Fraction(2, 9), 0: Fraction(5, 9), 1: Fraction(2, 9)}
A = {-1: Fraction(1, 2), 0: Fraction(1, 2)}
B = {-1: Fraction(1, 2), 0: Fraction(-11, 4)}
F = {-1: Fraction(1), 0: Fraction(1, 2), 1: Fraction(-1, 2)}


def right_tail(square, knot):
    first_index = knot + 1
    return (Fraction(11, 4) * first_index - Fraction(1, 2)) * square.get(
        first_index, 0
    ) + sum(
        (Fraction(9, 4) * index - 1) * value
        for index, value in square.items()
        if index >= knot + 2
    )


def check_edge():
    assert add(multiply(A, S), multiply(B, euler_derivative(S))) == F
    for index in range(-20, 21):
        monomial = {index: Fraction(1)}
        differences = add(multiply(A, monomial), multiply(B, euler_derivative(monomial)))
        for knot in range(21):
            assert right_tail(monomial, knot) == -sum(
                value for j, value in differences.items() if j > knot
            )

    z = {-1: Fraction(1), 1: Fraction(1)}
    denominator = add({0: Fraction(5)}, scale(z, Fraction(2)))
    rational_numerator = scale(
        add(multiply(add({0: Fraction(3)}, scale(z, -1)), denominator), {0: -5}),
        Fraction(9, 4),
    )
    assert scale(multiply(F, reflect(F)), 9) == rational_numerator
    assert evaluate(S, 1) == evaluate(F, 1) == 1
    assert evaluate(euler_derivative(S), 1) == 0
    mean = evaluate(euler_derivative(F), 1) - Fraction(1, 2)
    ratio = Fraction(-1, 2)
    inverse_denominator_moment = Fraction(2, 3) * ratio / (1 - ratio) ** 2
    absolute_difference_moment = Fraction(9, 4) * (-2 - 5 * inverse_denominator_moment)
    energy = -mean - absolute_difference_moment / 2
    assert (mean, absolute_difference_moment, energy) == (-2, Fraction(-17, 6), Fraction(41, 12))
    print("Two-cell edge: exact identity and exterior tail weights")
    print("Limiting edge energy: 41/12, input edge energy: 4")


def check_completions():
    for m in range(1, 41):
        coefficient = Fraction(1)
        polynomial = {}
        for j in range(m):
            polynomial[j] = coefficient
            coefficient *= (Fraction(1, 2) - j) / (j + 1)
        polynomial.update({j: Fraction(5) for j in range(m, 2 * m)})
        square = multiply(polynomial, polynomial)
        assert all(value >= 0 for value in square.values())

        factor = {j: value / 2**j for j, value in polynomial.items()}
        normalizer = evaluate(factor, 1)
        window = scale(multiply(factor, reflect(factor)), normalizer**-2)
        assert evaluate(window, 1) == 1 and window == reflect(window)
        assert max(window) == 2 * m - 1
        auto = multiply(window, window)
        assert all(value >= 0 for value in auto.values())
        jumps = add(multiply(A, window), scale(multiply(B, euler_derivative(window)), 2))
        assert evaluate(jumps, 1) == 1
        assert multiply(window, jumps) == add(
            multiply(A, auto), multiply(B, euler_derivative(auto))
        )
        assert all(right_tail(auto, knot) >= 0 for knot in range(4 * m))
    print("Coefficient-positive completion and exact cover knots checked for m = 1 through 40")


def check_pell():
    assert 3**2 - 2 * 2**2 == 1
    # The recurrence preserves the coefficients of the norm p^2 - 2q^2.
    assert (3**2 - 2 * 2**2, 2 * 3 * 4 - 4 * 2 * 3, 4**2 - 2 * 3**2) == (1, 0, -2)
    p, q = 7, 5
    assert Fraction(22, 7) / (p + q * Fraction(7, 5)) < Fraction(1, 4)
    for _ in range(32):
        assert p % 2 == q % 2 == 1 and p * p - 2 * q * q == -1
        next_p, next_q = 3 * p + 4 * q, 2 * p + 3 * q
        assert q < next_q < 6 * q
        p, q = next_p, next_q
    print("Pell recurrence, norm identity and rational starting scale checked")


if __name__ == "__main__":
    check_poles()
    check_edge()
    check_completions()
    check_pell()
