"""Sturm check at the small times for the second diagonal inequalities."""

from check_diagonal_turan import levels, remove_endpoint, strictly_positive
from verify import add, multiply, scale, trim


def check(n, title, main, cross):
    polynomial = trim(add(main, scale(cross, -1)))
    quotient = remove_endpoint(remove_endpoint(polynomial))
    if not strictly_positive(quotient):
        raise ArithmeticError((n, title, quotient))
    return len(quotient) - 1


def main():
    for n, f, g in levels(20):
        if n < 5:
            continue
        h = check(n, "mixed", multiply(f[2], g[2]), multiply(f[1], g[3]))
        u = check(n, "Newton", scale(multiply(g[2], g[2]), 2),
                  scale(multiply(g[1], g[3]), 3))
        print(f"n={n}: strict mixed degree {h}, strict Newton degree {u}")


if __name__ == "__main__":
    main()
