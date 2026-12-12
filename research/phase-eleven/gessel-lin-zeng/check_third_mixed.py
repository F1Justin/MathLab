#!/usr/bin/env python3
"""The remaining finite times for the third mixed Turan determinant."""

from check_diagonal_quartic import linear, product
from check_diagonal_turan import levels, remove_endpoint
from check_fourth_adjacent import check


def main():
    stats = [0, 0]
    for n, f, g in levels(240):
        if n <= 160:
            continue
        p, q = map(remove_endpoint, f[2:4])
        b, c = map(remove_endpoint, g[3:5])
        check(linear((1, product(q, b)), (-1, product(p, c))), n, "mixed", stats)
    print("161 <= n <= 240: strict mixed determinant at index 3, "
          f"subproblems={stats[0]}, depth={stats[1]}")


if __name__ == "__main__":
    main()
