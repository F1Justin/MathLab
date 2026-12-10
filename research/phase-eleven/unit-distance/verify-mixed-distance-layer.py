"""Verify exact sharpness examples for the mixed unit and length-two denominator bounds."""

import importlib.util
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("seed", HERE / "verify-seed-amalgams.py")
seed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(seed)


def in_level(numerator, denominator, level):
    scaled = seed.multiply(numerator, seed.power_of_pi(level))
    return all(value % denominator == 0 for value in scaled)


def check_sharpness():
    eta = tuple(sum(seed.power(6*j)[i] for j in (1, 2, 4)) for i in range(12))
    conjugate = tuple(sum(seed.power(-6*j)[i] for j in (1, 2, 4)) for i in range(12))
    assert seed.multiply(eta, conjugate) == (2,) + seed.ZERO[1:]
    multipliers = (
        ((2,) + seed.ZERO[1:], 6),
        (seed.multiply(eta, eta), 3),
        (seed.multiply(conjugate, conjugate), 3),
    )
    for base in (0, 2, 3):
        for factor, excess in multipliers:
            for sign in (-1, 1):
                exponent = sign*(base+excess)
                denominator = 7**abs(exponent)
                delta = seed.delta_power_numerator(exponent)
                root = seed.power(28 if sign > 0 else 14)
                x = seed.multiply(delta, root)
                x_minus_z = seed.multiply(delta, factor)
                z = seed.difference(x, x_minus_z)
                assert seed.squared_modulus(x) == (denominator**2,) + seed.ZERO[1:]
                assert seed.squared_modulus(x_minus_z) == (4*denominator**2,) + seed.ZERO[1:]
                assert in_level(z, denominator, base)
                assert in_level(x, denominator, base+excess)
                assert not in_level(x, denominator, base+excess-1)
    print("Verified both exponent signs for the sharp +6 and +3 mixed-distance examples.")


if __name__ == "__main__":
    check_sharpness()
