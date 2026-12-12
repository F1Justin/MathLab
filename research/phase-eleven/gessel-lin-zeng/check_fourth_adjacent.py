#!/usr/bin/env python3
"""Finite certificates for the adjacent diagonals through four retained letters."""

from check_diagonal_quartic import linear, positive_axis, product, shifted
from check_diagonal_turan import levels, remove_endpoint


def check(p, n, name, stats):
    if len(p) % 2 == 0 or not p or p[0] <= 0 or p[-1] <= 0:
        raise ArithmeticError((n, name, "degree or sign at an endpoint"))
    for part in ([(-1) ** j * c for j, c in enumerate(p)], shifted(p), shifted(p[::-1])):
        if part[0] <= 0 or not positive_axis(part, stats):
            raise ArithmeticError((n, name, "positive-axis subdivision"))


def main():
    stats = [0, 0]
    for n, f, g in levels(160):
        if n < 7:
            continue
        p, q = map(remove_endpoint, f[2:4])
        a, b, c = map(remove_endpoint, g[2:5])
        check(linear((1, product(q, b)), (-1, product(p, c))), n, "mixed", stats)
        check(linear((3, product(b, b)), (-4, product(a, c))), n, "Newton", stats)
    print("7 <= n <= 160: strict mixed and Newton determinants at index 3, "
          f"subproblems={stats[0]}, depth={stats[1]}")


if __name__ == "__main__":
    main()
