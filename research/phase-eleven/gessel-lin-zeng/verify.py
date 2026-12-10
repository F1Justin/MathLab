#!/usr/bin/env python3
"""Exact certificates for Jacobi–Stirling descent polynomials."""

from argparse import ArgumentParser
from math import gcd


def add(left, right):
    result = [0] * max(len(left), len(right))
    for index, coefficient in enumerate(left):
        result[index] += coefficient
    for index, coefficient in enumerate(right):
        result[index] += coefficient
    return result


def scale(coefficients, factor):
    return [factor * coefficient for coefficient in coefficients]


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for left_degree, left_coefficient in enumerate(left):
        for right_degree, right_coefficient in enumerate(right):
            result[left_degree + right_degree] += left_coefficient * right_coefficient
    return result


def derivative(coefficients):
    return [degree * coefficients[degree] for degree in range(1, len(coefficients))]


def insertion(length, coefficients):
    if not coefficients:
        return []
    result = [0] * (len(coefficients) + 1)
    for degree, coefficient in enumerate(coefficients):
        result[degree] += (degree + 1) * coefficient
        result[degree + 1] += (length - degree) * coefficient
    return trim(result)


def aggregate_rows(maximum):
    previous = [[1]]
    for size in range(1, maximum + 1):
        current = []
        for deleted in range(size + 1):
            length = 3 * size - deleted
            remove = previous[deleted - 1] if deleted else []
            retain = insertion(length - 3, previous[deleted]) if deleted < size else []
            current.append(insertion(length - 2, add(remove, retain)))
        yield size, current
        previous = current


def fixed_pattern(size, removed):
    coefficients = [1]
    length = 0
    for label in range(1, size + 1):
        if label not in removed:
            coefficients = insertion(length, coefficients)
            length += 1
        coefficients = insertion(length, coefficients)
        length += 2
    return coefficients


def trim(coefficients):
    while coefficients and coefficients[-1] == 0:
        coefficients.pop()
    return coefficients


def primitive(coefficients):
    divisor = gcd(*coefficients)
    return [coefficient // divisor for coefficient in coefficients] if divisor > 1 else coefficients


def opposite_remainder(dividend, divisor):
    """A positive multiple of minus the ordinary Euclidean remainder."""
    remainder = dividend.copy()
    leading = divisor[-1]
    sign = 1 if leading > 0 else -1
    while len(remainder) >= len(divisor):
        offset = len(remainder) - len(divisor)
        factor = sign * remainder[-1]
        remainder = [abs(leading) * coefficient for coefficient in remainder]
        for index, coefficient in enumerate(divisor, offset):
            remainder[index] -= factor * coefficient
        remainder = primitive(trim(remainder))
    return [-coefficient for coefficient in remainder]


def chain(first, second):
    first, second = primitive(first), primitive(second)
    yield first
    while second:
        yield second
        first, second = second, opposite_remainder(first, second)


def interlaces(smaller, larger):
    if len(larger) != len(smaller) + 1 or not smaller:
        return False
    next_length = len(larger)
    for polynomial in chain(larger, smaller):
        if len(polynomial) != next_length or polynomial[-1] <= 0:
            return False
        next_length -= 1
    return next_length == 0


def extrema_interlace(earliest, latest):
    if len(earliest) != len(latest):
        raise ValueError("The extreme deletion patterns must have the same degree")
    if len(earliest) == 1:
        return True
    reduced = trim([
        earliest[-1] * late - latest[-1] * early
        for early, late in zip(earliest, latest)
    ])
    return interlaces(reduced, earliest)


def variations(values):
    signs = [1 if value > 0 else -1 for value in values if value]
    return sum(left != right for left, right in zip(signs, signs[1:]))


def endpoint_variations(sequence):
    at_negative_infinity = variations([
        item[-1] * (-1) ** (len(item) - 1) for item in sequence
    ])
    at_zero = variations([item[0] for item in sequence])
    return at_negative_infinity, at_zero, len(sequence[-1]) - 1


def sturm_counts(polynomial):
    return endpoint_variations(list(chain(polynomial, derivative(polynomial))))


def tarski_counts(polynomial, sign_test):
    derivative_product = multiply(derivative(polynomial), sign_test)
    remainder = scale(opposite_remainder(derivative_product, polynomial), -1)
    return endpoint_variations(list(chain(polynomial, remainder)))


def extremes(size, deleted):
    earliest = fixed_pattern(size, set(range(1, deleted + 1)))
    latest = fixed_pattern(size, set(range(size - deleted + 1, size + 1)))
    return earliest, latest


def verify_rows(maximum):
    adjacent_count = 0
    comparison_count = 0
    middle_count = 0
    for size, row in aggregate_rows(maximum):
        for deleted, larger in enumerate(row):
            degree = 2 * size - deleted - 1
            assert len(larger) == degree + 1 and min(larger) > 0
            if 4 <= deleted <= size - 3:
                middle_count += 1
            if deleted < size:
                assert interlaces(row[deleted + 1], larger), (size, deleted)
                adjacent_count += 1
            if deleted < size - 1:
                smaller = insertion(3 * size - deleted - 2, row[deleted + 2])
                assert interlaces(smaller, larger), (size, deleted, "D")
                comparison_count += 1
    print(f"k <= {maximum}: {adjacent_count} adjacent, {comparison_count} D-comparisons, "
          f"{middle_count} open-range polynomials certified")


def verify_weighted_obstruction():
    for size in range(6, 16):
        assert extrema_interlace(*extremes(size, 5)), size
    early, late = extremes(16, 5)
    assert not extrema_interlace(early, late)
    assert sturm_counts(early) == sturm_counts(late) == (26, 0, 0)
    assert min(early) > 0 and min(late) > 0

    critical = trim(add(multiply(derivative(early), late),
                        scale(multiply(early, derivative(late)), -1)))
    assert len(critical) == 51 and critical[0] != 0
    assert sturm_counts(critical) == (27, 23, 0)
    for weight, expected in ((241, -4), (242, -2), (272, -2), (273, 0),
                             (463, 0), (464, 2), (632, 2), (633, 4)):
        mixed = add(early, scale(late, weight))
        at_infinity, at_zero, gcd_degree = tarski_counts(critical, multiply(mixed, late))
        assert gcd_degree == 0 and at_infinity - at_zero == expected
        print(f"weight {weight}: Tarski variations {at_infinity}, {at_zero}")
    for weight, expected in ((0, (26, 0, 0)), (250, (25, 1, 0)), (300, (26, 0, 0)),
                             (500, (25, 1, 0)), (650, (26, 0, 0))):
        assert sturm_counts(add(early, scale(late, weight))) == expected
        print(f"weight {weight}: Sturm variations {expected[0]}, {expected[1]}")


def verify_four_deletion_obstruction():
    rows = dict(aggregate_rows(9))
    for size in range(5, 11):
        early, _ = extremes(size - 1, 4)
        target = rows[size - 2][0]
        single = insertion(3 * size - 7, early)
        average = insertion(3 * size - 7, rows[size - 1][4])
        assert interlaces(single, target) == (size < 10)
        assert interlaces(average, target)
    first_bad = next(polynomial for polynomial in chain(target, single) if polynomial[-1] < 0)
    assert len(first_bad) == 12
    print("Ma–Wang Remark 1: k = 10 aggregate passes, earliest four-deletion term fails")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--maximum", type=int, default=25)
    parser.add_argument("--weighted-only", action="store_true")
    arguments = parser.parse_args()
    if not arguments.weighted_only:
        verify_rows(arguments.maximum)
    verify_four_deletion_obstruction()
    verify_weighted_obstruction()
