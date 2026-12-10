"""Check the two reversed series identities against the insertion recurrence."""

from math import comb

from verify import aggregate_rows, insertion


def elementary_rows(rank, size):
    coefficients = [[0] * (rank + 1) for _ in range(rank + 1)]
    coefficients[0][0] = 1
    for j in range(1, size + 1):
        for degree in range(min(j, rank), 0, -1):
            previous = coefficients[degree - 1]
            for mark in range(degree + 1):
                coefficients[degree][mark] += j * j * previous[mark]
                if mark:
                    coefficients[degree][mark] += j * previous[mark - 1]
    return coefficients[rank]


def reversed_series_coefficient(polynomial, denominator_power, index):
    return sum(
        value * comb(denominator_power + index - degree - 1, index - degree)
        for degree, value in enumerate(reversed(polynomial))
        if degree <= index
    )


def main():
    rows = dict(aggregate_rows(12))
    checked = 0
    for rank in range(1, 13):
        for index in range(9):
            numerator = elementary_rows(rank, rank + index)
            for mark, polynomial in enumerate(rows[rank]):
                actual = reversed_series_coefficient(polynomial, 3 * rank - mark + 1, index)
                assert actual == numerator[mark], (rank, index, mark)
                checked += 1
    print(f"Reversed elementary-symmetric series: {checked} exact coefficient agreements.")

    for r in range(3, 12):
        source = rows[r + 1][4]
        comparison = insertion(3 * r - 1, source)
        for index in range(11):
            actual = reversed_series_coefficient(comparison, 3 * r + 1, index)
            expected = (r + 2 + index) * reversed_series_coefficient(source, 3 * r, index)
            assert actual == expected, (r, index)
    print("Reversed four-deletion insertion: 99 exact coefficient agreements.")


if __name__ == "__main__":
    main()
