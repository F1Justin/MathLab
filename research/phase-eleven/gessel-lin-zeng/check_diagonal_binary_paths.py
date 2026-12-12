"""Check the fixed-time identity and the independent-marker obstruction."""

from itertools import product
from math import comb

from verify import aggregate_rows


def path_polynomial(markers):
    """Track only |I|, |S| and the last membership bit of S."""
    totals = {(0, 0, False): 1}
    for position, marker in enumerate(markers, 1):
        updated = {}
        for (i, m, occupied), value in totals.items():
            for chosen in (0, 1):
                for selected in range(1 if occupied else 2):
                    a, b = i + chosen, m + selected
                    weight = value * (2 * position + 1 - a - b)
                    if chosen:
                        weight *= marker
                    key = a, b, bool(selected)
                    updated[key] = updated.get(key, 0) + weight
        totals = updated
    result = {}
    for (i, m, _), value in totals.items():
        result[i, m] = result.get((i, m), 0) + value
    return result


def check_diagonal():
    rows = dict(aggregate_rows(8))
    for n in range(1, 9):
        polynomial = path_polynomial([1] * (n - 1))
        for m in range(n // 2 + 1):
            coefficients = rows[n - m][n - 2 * m]
            for i in range(n):
                expected = sum(c * comb(j, i) for j, c in enumerate(coefficients))
                assert polynomial[i, m] == expected, (n, m, i)


def obstruction():
    values = {}
    for u, v in product((0, 1), repeat=2):
        polynomial = path_polynomial([1, u, v] + [-1] * 10)
        values[u, v] = sum(
            coefficient * (-27) ** m for (_, m), coefficient in polynomial.items()
        )
    assert values == {
        (0, 0): 52615805814,
        (0, 1): 105245466574,
        (1, 0): 90791203440,
        (1, 1): 181619787448,
    }
    difference = values[1, 0] * values[0, 1] - values[0, 0] * values[1, 1]
    assert difference == -708901486168808112
    return difference


if __name__ == "__main__":
    check_diagonal()
    print("Diagonal coefficients agree through time 8.")
    print("Independent-marker Rayleigh difference at time 14 =", obstruction())
