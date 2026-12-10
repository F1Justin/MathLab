"""Check the additive six-color exclusion and the localized binary triple."""

from collections import Counter
from itertools import product
from math import gcd
import sys

sys.dont_write_bytecode = True

from verify import ZERO, difference, multiply, power, squared_modulus


N = 12
DELTA7 = (-1, 3, 2, 0, 1, -4, 1, 3, 3, -4, -5, -2)
BINARY_TRIPLE = (
    (0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0),
    (0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1, 0),
    (1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1),
)


def dot(left, right):
    return sum(a*b for a, b in zip(left, right))


def mod(row, p):
    return tuple(a % p for a in row)


def conjugate(row):
    return tuple(sum(a*power(-i)[j] for i, a in enumerate(row)) for j in range(N))


def directions(height, modulus):
    steps = set()
    roots = {mod(power(i), modulus) for i in range(42)}
    for scaled in (DELTA7, conjugate(DELTA7)):
        step = mod((pow(7, -1, modulus)*a for a in scaled), modulus)
        multiple = power(0)
        for _ in range(height+1):
            steps.update(mod(multiply(root, multiple), modulus) for root in roots)
            multiple = mod(multiply(multiple, step), modulus)
    return sorted(steps)


def binary_orbits():
    remaining = set(product(range(2), repeat=N))
    exponents = [i for i in range(42) if gcd(i, 42) == 1]
    orbits = []
    while remaining:
        char = min(remaining)
        values = [dot(char, power(j)) % 2 for j in range(42)]
        orbit = {tuple(values[(i*k+j) % 42] for i in range(N))
                 for k in exponents for j in range(42)}
        assert orbit <= remaining
        orbits.append((char, len(orbit)))
        remaining.difference_update(orbit)
    assert len(orbits) == 29
    return orbits


def inverse_mod_three(matrix):
    n = len(matrix)
    augmented = [list(row) + [int(i == j) for i in range(n)] for j, row in enumerate(matrix)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if augmented[j][i])
        augmented[i], augmented[pivot] = augmented[pivot], augmented[i]
        augmented[i] = list(mod((augmented[i][i]*a for a in augmented[i]), 3))
        for j in range(n):
            if i != j and augmented[j][i]:
                augmented[j] = list(mod((a-augmented[j][i]*b
                                         for a, b in zip(augmented[j], augmented[i])), 3))
    assert all(row[:n] == [int(i == j) for i in range(n)] for j, row in enumerate(augmented))
    return [row[n:] for row in augmented]


def basis_coordinates(rows):
    """Express each row in a basis chosen from the actual constrained rows."""
    pivots, echelon, basis = [], [], []
    for row in rows:
        remainder = row
        for i, previous in zip(pivots, echelon):
            remainder = mod((a-remainder[i]*b for a, b in zip(remainder, previous)), 3)
        pivot = next((i for i, a in enumerate(remainder) if a), None)
        if pivot is not None:
            pivots.append(pivot)
            echelon.append(mod((a*remainder[pivot] for a in remainder), 3))
            basis.append(row)

    inverse = inverse_mod_three([[row[i] for i in pivots] for row in basis])
    columns = list(zip(*inverse))
    expressed = []
    for row in rows:
        projected = [row[i] for i in pivots]
        values = mod((dot(projected, column) for column in columns), 3)
        assert mod((dot(values, column) for column in zip(*basis)), 3) == row
        expressed.append(values)
    return len(basis), expressed


def ternary_extensions(steps, binary):
    rows = sorted({mod(v, 3) for v in steps if dot(v, binary) % 2 == 0})
    if ZERO in rows:
        return 0
    if not rows:
        return 3**N
    rank, constraints = basis_coordinates(rows)
    possible = list(range(2**rank))
    for row in constraints:
        ones = sum(1 << i for i, a in enumerate(row) if a == 1)
        twos = sum(1 << i for i, a in enumerate(row) if a == 2)
        constant = sum(row)
        possible = [b for b in possible
                    if (constant + (b & ones).bit_count() + 2*(b & twos).bit_count()) % 3]
        if not possible:
            return 0
    return len(possible)*3**(N-rank)


def check_six():
    orbits = binary_orbits()
    for height, size, kept, total in ((1, 126, 6, 8568), (2, 210, 0, 0)):
        steps = directions(height, 6)
        assert len(steps) == size
        counts = [(ternary_extensions(steps, binary), length) for binary, length in orbits]
        assert sum(count > 0 for count, _ in counts) == kept
        assert sum(count*length for count, length in counts) == total
        print(f"M_{height}: {size} directions, {kept} supporting binary orbits, {total} six-characters.")


def check_eight():
    delta = mod(DELTA7, 2)
    square = mod(multiply(delta, delta), 2)
    cube = mod(multiply(square, delta), 2)
    roots = {mod(power(j), 2) for j in range(42)}
    assert delta not in roots and square not in roots
    assert cube == mod(power(7), 2)
    steps = directions(1, 2)
    images = Counter(tuple(dot(row, s) % 2 for row in BINARY_TRIPLE) for s in steps)
    assert len(steps) == 63
    assert set(images) == set(product(range(2), repeat=3)) - {(0, 0, 0)}
    print("The modulo-two delta orbit has length three and all 63 step residues separate.")


if __name__ == "__main__":
    pi = difference(power(0), power(6))
    assert squared_modulus(DELTA7) == (49,) + ZERO[1:]
    assert any(a % 7 for a in DELTA7)
    assert all(a % 7 == 0 for a in multiply(DELTA7, pi))
    check_six()
    check_eight()
