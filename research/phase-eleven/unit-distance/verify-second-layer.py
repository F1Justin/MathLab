"""Replay the additional exact checks for the second-layer transfer proof."""

import sys
from fractions import Fraction
from itertools import product
from math import ceil

sys.dont_write_bytecode = True

from verify import eisenstein_distance, multiply, power, unit_steps


def check_trace_eight_functional():
    steps = unit_steps()
    weights = (36, 36, 23, 29, 32, 17, 21, 24, 18, 10, 16, 4)
    score = {s: sum(a * b for a, b in zip(weights, s)) for s in steps}
    assert sum(a * b for a, b in zip(weights, power(0))) == 36
    assert max(score.values()) == 30
    for exponent in (7, -7):
        assert max(score[s] + score[multiply(s, power(exponent))] for s in steps) == 54
    print("The trace-eight displacement functional has step and pair ceilings 1 and 9/5.")


def check_seven_point_neighborhood():
    origin = (0, 0)
    witness = (1, -1)
    moves = {v for v in product(range(-1, 2), repeat=2)
             if eisenstein_distance(v, origin) == 1}
    neighbors = {(witness[0] + a, witness[1] + b) for a, b in moves}
    arc = {(-3, 0), (-2, 0), (-1, 0), origin, (0, 1), (1, 1), (2, 1)}
    assert neighbors & arc == {origin}
    exterior = {y for y in neighbors - arc
                if any(eisenstein_distance(y, v) == 1 for v in arc)}
    assert exterior == {(1, 0), (0, -1)}
    print("The lattice witness has exactly two exterior neighbors that touch the seven-point arc.")


def check_boundaries():
    for m, minimum in ((10, 28), (11, 31), (12, 34)):
        assert ceil(Fraction(20 * m, 7) - 1) == minimum
        assert ceil(Fraction(26 * m - 10, 9)) == minimum
    print("The two transfer bounds have identical integer thresholds at m = 10, 11, 12.")


if __name__ == "__main__":
    check_trace_eight_functional()
    check_seven_point_neighborhood()
    check_boundaries()
