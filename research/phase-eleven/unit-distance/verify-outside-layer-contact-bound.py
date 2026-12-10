"""Verify the norm-43 witness for the exterior contact bound."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
helper = run_path(str(HERE / "verify-reduced-terminal-distances.py"))
seed = helper["seed"]


def scale(row, factor):
    return tuple(factor * value for value in row)


def witness():
    one = seed.power(0)
    conjugates = helper["CONJUGATES"]
    assert conjugates[0] == 1
    beta = (1, -1, 0, 1) + seed.ZERO[4:]
    beta_bar = helper["galois"](beta, -1)
    product = helper["galois_product"](beta, conjugates[1:])
    assert seed.multiply(beta, product) == scale(one, 43)
    s = scale(seed.multiply(beta_bar, product), Fraction(1, 43))
    assert seed.squared_modulus(s) == one

    root = pow(3, 31, 43)
    assert pow(root, 42, 43) == 1
    assert all(pow(root, 42 // p, 43) != 1 for p in (2, 3, 7))

    def residue(row):
        return sum(int(x) * pow(root, i, 43) for i, x in enumerate(row)) % 43

    assert residue(beta) == 0 and residue(beta_bar) != 0
    assert residue(seed.DELTA_NUMERATOR) == 7 * pow(root, 29, 43) % 43
    for layer in range(1, 5):
        pi_h = seed.power_of_pi(layer)
        assert any(x.denominator != 1 for x in seed.multiply(s, seed.power_of_pi(layer+1)))
        points = set()
        for k in range(-layer, layer+1):
            turn = seed.multiply(seed.delta_power_numerator(k), seed.power(-29*k))
            turn = scale(turn, Fraction(1, 7**abs(k)))
            point = seed.multiply(s, seed.difference(one, turn))
            assert all(x.denominator == 1 for x in seed.multiply(point, pi_h))
            assert seed.squared_modulus(seed.difference(s, point)) == one
            points.add(point)
        assert len(points) == 2 * layer + 1
        print(f"M_{layer}: verified {len(points)} unit contacts at the exterior norm-43 center.")


if __name__ == "__main__":
    witness()
