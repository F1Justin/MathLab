"""Verify the exceptional triples and the sharp first layer of fake balance."""

from itertools import combinations, combinations_with_replacement, product
import sys

sys.dont_write_bytecode = True

from verify import ZERO, multiply, power


DELTA7 = (-1, 3, 2, 0, 1, -4, 1, 3, 3, -4, -5, -2)
RADIX = 2**40
SCALE = 7**7


def packed(v):
    assert max(map(abs, v)) < RADIX//4
    return sum(a*RADIX**i for i, a in enumerate(v))


def lattice(a, b):
    return tuple(SCALE*(a*x+b*y) for x, y in zip(power(0), power(7)))


def normalized_steps():
    labels = {}
    delta_numerator = power(0)
    for k in range(8):
        divisor = 7**(7-k)
        for j in range(42):
            if k == 0 and j % 7 == 0:
                continue
            scaled = tuple(divisor*a for a in multiply(delta_numerator, power(j)))
            labels[packed(scaled)] = (k, j)
        delta_numerator = multiply(delta_numerator, DELTA7)
    assert len(labels) == 330
    return labels


def check_triples():
    labels = normalized_steps()
    shifts = {(a, b) for a, b in product(range(-3, 4), repeat=2)
              if (a-b) % 5 == 0 and 0 < a*a+a*b+b*b <= 9}
    assert shifts == {(1, 1), (-1, -1), (2, -3), (-2, 3), (3, -2), (-3, 2)}
    matches = {}
    for a, b in sorted(shifts):
        g = packed(lattice(a, b))
        tuples = {tuple(sorted((labels[s], labels[t], labels[g-s-t])))
                  for s, t in combinations_with_replacement(labels, 2) if g-s-t in labels}
        if tuples:
            matches[a, b] = tuples
    assert matches == {
        (2, -3): {((6, 28), (6, 28), (6, 35))},
        (-2, 3): {((6, 7), (6, 7), (6, 14))},
    }
    print("Both exact nonzero balanced sums occur at exponent six, and no others occur.")


def check_exceptional_hexagon():
    ordinary = {tuple(sorted((i, (i+1) % 6))) for i in range(6)}
    extra = {(1, 4), (2, 4), (1, 5)}
    graph = ordinary | extra
    assert all(e in graph for e in combinations((2, 3, 4), 2))
    assert not any(all(e in graph for e in combinations(vertices, 2))
                   for vertices in combinations(range(6), 4))
    print("The exceptional hexagon has triangles and no four-clique.")


if __name__ == "__main__":
    assert ZERO == lattice(0, 0)
    check_triples()
    check_exceptional_hexagon()
