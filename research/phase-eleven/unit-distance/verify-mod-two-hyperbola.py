"""Check the binary quotient of the heptagon unit steps and its exact spectrum."""

from collections import Counter
import importlib.util
from itertools import product
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
from verify import power

spec = importlib.util.spec_from_file_location("direction_intervals", HERE / "verify-direction-intervals.py")
intervals = importlib.util.module_from_spec(spec)
spec.loader.exec_module(intervals)

SIZE = 64
NONZERO = range(1, SIZE)


def times(x, y):
    """Multiply binary polynomials modulo X^6+X+1."""
    value = 0
    while y:
        if y & 1:
            value ^= x
        y >>= 1
        x <<= 1
        if x & SIZE:
            x ^= SIZE | 3
    return value


def exponent(x, n):
    value = 1
    for _ in range(n):
        value = times(value, x)
    return value


def evaluate(coefficients, x):
    value = 0
    for a in reversed(coefficients):
        value = times(x, value) ^ (a & 1)
    return value


def trace(x):
    value = 0
    for _ in range(6):
        value ^= x
        x = times(x, x)
    assert value in (0, 1)
    return value


def check_quotient(inverse):
    xi = exponent(2, 3)
    roots = (xi, inverse[xi])
    cyclotomic = (1, 1, 0, -1, -1, 0, 1, 0, -1, -1, 0, 1, 1)
    assert all(evaluate(cyclotomic, x) == 0 for x in roots)
    assert len({tuple(evaluate(row, x) for x in roots)
                for row in product((0, 1), repeat=12)}) == SIZE**2

    delta = evaluate(intervals.DELTA7, xi)
    assert evaluate(intervals.DELTA7, inverse[xi]) == inverse[delta]
    assert exponent(delta, 3) == exponent(xi, 7)
    assert len({exponent(xi, j) for j in range(21)}) == 21
    assert len({exponent(delta, j) for j in range(9)}) == 9
    representatives = (power(0), intervals.DELTA7,
                       intervals.multiply(intervals.DELTA7, intervals.DELTA7))
    assert {times(exponent(delta, k), exponent(xi, j)) for k in range(3) for j in range(21)} == set(NONZERO)
    steps = [{tuple(x & 1 for x in intervals.multiply(base, power(j))) for j in range(21)}
             for base in representatives]
    assert len(set.union(*steps)) == 63
    assert {tuple(evaluate(row, x) for x in roots) for row in set.union(*steps)} == {
        (x, inverse[x]) for x in NONZERO
    }
    assert all(any(sum(x*y for x, y in zip(row, direction)) & 1 for row in intervals.MOD_TWO)
               for direction in steps[0] | steps[1])
    # Since 1+w+w^2=0, these three nonzero root directions form a binary K4.
    assert all((a+b+c) % 2 == 0 for a, b, c in zip(power(0), power(14), power(28)))


def check_spectrum(inverse):
    trace_values = [trace(x) for x in range(SIZE)]
    kloosterman = Counter(sum(1 - 2*trace_values[x ^ times(t, inverse[x])] for x in NONZERO)
                         for t in NONZERO)
    assert kloosterman == {-13: 6, -9: 7, -5: 12, -1: 12, 3: 6, 7: 9, 11: 8, 15: 3}
    spectrum = {value: (SIZE-1)*count for value, count in kloosterman.items()}
    spectrum.update({-1: spectrum[-1]+2*(SIZE-1), SIZE-1: 1})
    assert sum(spectrum.values()) == 4096
    assert sum(value*count for value, count in spectrum.items()) == 0
    assert (4096*13)//76 == 700 and 5*700 < 4096
    print("Binary quotient: 4096 vertices, degree 63, least eigenvalue -13, alpha at most 700.")
    print("Spectrum:", sorted(spectrum.items()))


if __name__ == "__main__":
    inv = [0] + [next(y for y in NONZERO if times(x, y) == 1) for x in NONZERO]
    check_quotient(inv)
    check_spectrum(inv)
