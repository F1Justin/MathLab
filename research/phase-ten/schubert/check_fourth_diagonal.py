"""Enclose the three signed terminal primitives of the fourth Bessel diagonal."""

from fractions import Fraction as F
from math import ceil, floor

from check_fourth_wave_pair import g, gp


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def multiply(a, b):
    values = [x*y for x in a for y in b]
    return min(values), max(values)


def scale(a, factor):
    return multiply(a, (factor, factor))


def widen(a, radius):
    return a[0] - radius, a[1] + radius


def rounded(a):
    unit = 10**9
    return F(floor(unit*a[0]), unit), F(ceil(unit*a[1]), unit)


def terminal_rates(midpoint, center, root_radius):
    x = center - midpoint
    value, first = rounded(g(x)), rounded(gp(x))
    second = add(scale(value, -1), scale(first, -3/x))
    short = rounded(g(midpoint))
    return [multiply(widen(long, root_radius), short)
            for long in (value, first, second)]


def main():
    c = F("13.323695")
    eps = F("0.000005")
    left, right = c-eps, c+eps
    assert g(left)[1] < 0 < g(right)[0]
    d = widen(rounded(gp(c)), eps)
    base = [scale(d, 4),
            multiply(d, (-12/left, -12/right)),
            multiply(d, (48/right**2-3, 48/left**2-3))]
    h = F(1, 16)
    sums = [(F(0), F(0)) for _ in range(3)]
    floors = [F(100), F(100)]
    for index in range(63):
        rates = terminal_rates((index+F(1, 2))*h, c, eps)
        y = (left-(index+1)*h, right-index*h)
        enclosed = []
        for p, rate in enumerate(rates):
            # Composite midpoint on completed panels, first derivative
            # bound two on any prefix of this partially traversed panel.
            whole = widen(sums[p], index*h**3/6)
            partial = multiply((0, h), widen(rate, h))
            enclosed.append(add(base[p], add(whole, partial)))
            sums[p] = add(sums[p], scale(rate, h))
        S, T, R = enclosed
        empty = add(multiply(y, S), scale(T, 4))
        marked = add(scale(multiply(d, multiply(y, y)), F(1, 2)),
                     add(multiply(y, T), add(scale(R, 4), S)))
        floors = [min(floors[0], empty[0]), min(floors[1], marked[0])]
    result = [floor(1_000_000*f) for f in floors]
    print("fourth Bessel diagonal: 63 terminal panels; lower numerators",
          *result, "over 1000000")
    assert floors[0] > F("0.40") and floors[1] > F("0.70")


if __name__ == "__main__":
    main()
