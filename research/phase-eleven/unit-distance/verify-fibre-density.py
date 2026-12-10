"""Check that phase-balanced inter-fibre triangles have zero displacement."""

import sys
from itertools import combinations, product

sys.dont_write_bytecode = True

from verify import difference, eisenstein_distance, linear_combination, multiply, power, unit_steps


def verify():
    steps = unit_steps()
    z0 = difference(power(0), power(6))
    roots = {difference(power(j), power(j + 6)) for j in range(42)}
    lattice_coefficients = tuple(product(range(-3, 4), repeat=2))
    kernel_coefficients = {v for v in lattice_coefficients
                           if (v[0] - v[1]) % 5 == 0 and eisenstein_distance(v, (0, 0)) <= 9}
    assert kernel_coefficients == {(0, 0), (1, 1), (-1, -1), (3, -2), (-3, 2), (2, -3), (-2, 3)}

    for z in (z0, min(steps - roots)):
        triangular_basis = (z, multiply(z, power(7)))
        internal_steps = {linear_combination(pair, triangular_basis)
                          for pair in lattice_coefficients if eisenstein_distance(pair, (0, 0)) == 1}
        outer_steps = sorted(steps - internal_steps)
        assert internal_steps <= steps and len(outer_steps) == 120

        shifts = [linear_combination(pair, triangular_basis) for pair in kernel_coefficients]
        congruent_steps = {tuple(a + b for a, b in zip(s, shift))
                           for s in steps for shift in shifts}
        total = 0
        for s, t in combinations(outer_steps, 2):
            delta = difference(t, s)
            if delta in congruent_steps:
                assert delta in steps
                total += 1
        assert total == 120
    print("Both representative fibre directions have 120 balanced pairs, all actual unit edges.")


if __name__ == "__main__":
    verify()
