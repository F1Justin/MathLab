"""Finite fifth-node marked rows using the reflected angular Bessel argument."""

from fractions import Fraction as F
from functools import lru_cache
import json

from check_fourth_wave_pair import bessel


U = F(1, 32)
GRID = 32
SCALE = 1 << 24
X_LO, X_HI = F("16.470"), F("16.472")
SINC = (1 - U**2 / 6, F(1))
COSINE = (1 - U**2 / 2, F(1))


def plus(a, b):
    return a[0] + b[0], a[1] + b[1]


def minus(a, b):
    return a[0] - b[1], a[1] - b[0]


def times(a, b):
    values = [x*y for x in a for y in b]
    return min(values), max(values)


def by(a, scalar):
    return times(a, (scalar, scalar))


def round_out(a):
    left, right = a
    return F((left*SCALE).__floor__(), SCALE), F((right*SCALE).__ceil__(), SCALE)


@lru_cache(maxsize=None)
def value(order, x):
    return round_out(bessel(order, x))


@lru_cache(maxsize=None)
def forward(order, low, high):
    """Both endpoints include the appropriate finite Jacobi degree shifts."""
    assert 0 <= low <= high
    mid, radius = (low + high)/2, (high - low)/2
    center = value(order, mid)
    next_order = value(order + 1, mid)
    slope = mid * max(abs(v) for v in next_order) / (2*order + 2)
    debit = slope*radius + radius**2/(4*order + 4)
    debit += F(3, 10000) if order == 1 else F(1, 1900)
    return round_out((max(-1, center[0] - debit), min(1, center[1] + debit)))


@lru_cache(maxsize=None)
def first_mark(low, high):
    raised = forward(2, low, high + U/2)
    factor = times((max(F(0), low-U), high), SINC)
    return by(times(factor, raised), F(-1, 4))


@lru_cache(maxsize=None)
def marks(low, high):
    first = first_mark(low, high)
    previous_forward = forward(1, max(F(0), low-U/2), high)
    both = plus(first, times((F(0), U/4), previous_forward))
    previous_first = first_mark(max(F(0), low-U), high)
    second = by(plus(both, times(COSINE, previous_first)), F(1, 2))
    return first, second, both


def main():
    assert value(1, X_LO)[0] > 0 and value(1, F("16.471"))[1] < 0
    raised = forward(2, X_LO-U, X_HI)
    factor = times((X_LO-5*U/2, X_HI), SINC)
    d_abs = by(times(factor, raised), F(1, 4))
    assert d_abs[0] > 0
    drift = d_abs[0]*(1-5*U**2/4)
    floors = [None]*3
    locations = [None]*3
    cells = 0
    for ti in range(460, 464):
        t0, t1 = F(ti, GRID), F(ti+1, GRID)
        late = marks(t0, t1)
        reflected_late = forward(1, X_LO-t1, X_HI-t0)
        for si in range(ti+1):
            s0, s1 = F(si, GRID), F(si+1, GRID)
            reflected_first = forward(1, X_LO-s1, X_HI-s0)
            gap = forward(1, max(F(0), t0-s1), t1-s0+3*U/2)
            difference = minus(reflected_first, times(gap, reflected_late))
            for index, (first, last) in enumerate(zip(marks(s0, s1), late)):
                merged = plus(times(first, difference), times(last, reflected_late))[0]
                split = plus(times(first, reflected_first),
                             times(minus(last, times(first, gap)), reflected_late))[0]
                floor = ((drift + max(merged, split))*SCALE).__floor__()
                if floors[index] is None or floor < floors[index]:
                    floors[index] = floor
                    locations[index] = [si, ti]
            cells += 1
    print(json.dumps({"cells": cells, "grid": GRID, "floor_denominator": SCALE,
                      "lower_numerators": floors, "lower_cells": locations,
                      "absolute_node_derivative_lower": str(d_abs[0])}, sort_keys=True))
    return int(min(floors) <= 0)


if __name__ == "__main__":
    raise SystemExit(main())
