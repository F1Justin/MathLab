"""Count negative roots in the finite complements of the ordered strip proofs."""

import argparse
import json
from math import comb, gcd


def primitive(polynomial):
    while polynomial and polynomial[-1] == 0:
        polynomial.pop()
    content = 0
    for coefficient in polynomial:
        content = gcd(content, coefficient)
    return [coefficient // content for coefficient in polynomial]


def negative_remainder(dividend, divisor):
    remainder = dividend.copy()
    leading = divisor[-1]
    sign = 1 if leading > 0 else -1
    while len(remainder) >= len(divisor):
        shift = len(remainder) - len(divisor)
        factor = sign * remainder[-1]
        remainder = [abs(leading) * value for value in remainder]
        for index, value in enumerate(divisor):
            remainder[shift + index] -= factor * value
        remainder = primitive(remainder)
    return [-coefficient for coefficient in remainder]


def variations(values):
    signs = [value > 0 for value in values if value]
    return sum(a != b for a, b in zip(signs, signs[1:]))


def check_row(polynomial):
    sequence = [primitive(polynomial.copy()),
                primitive([i * polynomial[i] for i in range(1, len(polynomial))])]
    while len(sequence[-1]) > 1:
        remainder = negative_remainder(sequence[-2], sequence[-1])
        if not remainder:
            raise ArithmeticError("the polynomial has a repeated zero")
        sequence.append(remainder)
    infinity = [p[-1] * (-1) ** (len(p) - 1) for p in sequence]
    origin = [p[0] for p in sequence]
    return variations(infinity) - variations(origin)


def ordered_rows(cutoff, degree):
    rows = [[1]]
    for size in range(1, (degree + 1) * cutoff):
        row = [0] * (1 + size // cutoff)
        for length in range(1, size + 1):
            count = comb(size, length)
            mark = int(length >= cutoff)
            for k, coefficient in enumerate(rows[size - length]):
                row[k + mark] += count * coefficient
        rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degree", type=int, choices=[4, 5], default=4)
    degree = parser.parse_args().degree
    analytic_start = {4: 12, 5: 32}[degree]
    counts = {}
    for cutoff in range(5, analytic_start):
        rows = ordered_rows(cutoff, degree)
        for size in range(degree * cutoff, (degree + 1) * cutoff):
            row = rows[size]
            if len(row) != degree + 1 or row[0] <= 0 or check_row(row) != degree:
                raise ArithmeticError(f"failed at cutoff={cutoff}, size={size}")
        counts[cutoff] = cutoff
    print(json.dumps({"cutoff_counts": counts, "rows": sum(counts.values()),
                      "maximum_rank": (degree + 1) * (analytic_start - 1) - 1,
                      "simple_negative_zeros_per_row": degree},
                     sort_keys=True))


if __name__ == "__main__":
    main()
