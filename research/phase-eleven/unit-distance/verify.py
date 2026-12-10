"""Replay the exact finite steps in the reflected-heptagon transfer proof."""

import sys
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-six" / "notes" / "evidence"))

from transfer import (ZERO, difference, linear_combination, power,
                      reduce_polynomial, squared_modulus, unit_steps)


def multiply(left, right):
    coefficients = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            coefficients[i + j] += a * b
    return reduce_polynomial(coefficients)


def power_traces():
    embeddings = [k for k in range(42) if gcd(k, 42) == 1]
    traces = []
    for exponent in range(12):
        trace = linear_combination([1] * len(embeddings),
                                   [power(k * exponent) for k in embeddings])
        assert trace[1:] == ZERO[1:]
        traces.append(trace[0])
    return traces


def verify_traces():
    steps = unit_steps()
    denominator = difference(power(0), power(6))
    numerator = linear_combination(range(6, 0, -1), [power(6 * i) for i in range(6)])
    assert multiply(denominator, numerator) == (7,) + ZERO[1:]
    traces = power_traces()

    @cache
    def trace_form(scaled_step):
        # scaled_step represents (1-zeta)*x, and the product represents 7*x.
        squared = squared_modulus(multiply(scaled_step, numerator))
        result, remainder = divmod(sum(a * b for a, b in zip(squared, traces)), 49)
        assert remainder == 0
        return result

    turn = {s: tuple(multiply(s, power(k)) for k in (7, -7)) for s in steps}
    expected = dict(zip((0, 12, 14, 16, 20, 22, 24, 26, 28, 32, 34, 36, 48),
                        (1, 2, 12, 12, 6, 24, 12, 24, 6, 12, 12, 2, 1)))
    for z in steps:
        cost = {s: trace_form(difference(s, z)) for s in steps}
        assert Counter(cost.values()) == expected
        assert all(cost[s] == 12 for s in turn[z])
        assert min(cost[s] + cost[t]
                   for s in steps if s != z for t in turn[s] if t != z) == 30
    print("Every main step has the stated trace-difference histogram.")
    print("Every main step has minimum non-main 60-degree pair cost 30.")


def eisenstein_distance(left, right):
    a = left[0] - right[0]
    b = left[1] - right[1]
    return a * a + a * b + b * b


def verify_local_witness():
    origin = (0, 0)
    neighbors = {v for v in product(range(-1, 2), repeat=2)
                 if eisenstein_distance(v, origin) == 1}
    cardinality = {1: 2, 3: 2, 4: 1}
    for t in product(range(-3, 4), repeat=2):
        norm = eisenstein_distance(t, origin)
        if 0 < norm <= 4:
            local = {v for v in neighbors if eisenstein_distance(v, t) == 1}
            assert len(local) == cardinality[norm]

    local_cycle = {(-2, 0), (-1, 0), (0, 1), (1, 1)}
    outside_high = {u for u in neighbors - local_cycle
                    if any(eisenstein_distance(u, v) == 1 for v in local_cycle)}
    assert outside_high == {(-1, 1), (1, 0), (0, -1)}
    assert neighbors - local_cycle - outside_high == {(1, -1)}
    completions = (((-3, 1), (-2, -1)), ((-2, 1), (-1, -1)), ((1, 2), (2, 0)))
    measured = tuple(tuple(eisenstein_distance((1, -1), v) for v in pair)
                     for pair in completions)
    assert measured == ((12, 9), (7, 4), (9, 3))
    print("The isolated-turn witness and all six protected-completion distances agree.")


if __name__ == "__main__":
    verify_traces()
    verify_local_witness()
