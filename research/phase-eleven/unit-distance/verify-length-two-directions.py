"""Verify the norm-two directions, complete binary quotient, and strip edge census."""

import argparse
from hashlib import sha256
import importlib.util
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def local_module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


strip = local_module("strip", "verify-line-strip.py")
binary = local_module("binary_quotient", "verify-mod-two-hyperbola.py")


def length_two(unit_steps):
    seed = strip.seed
    eta = tuple(sum(seed.power(6*k)[i] for k in (1, 2, 4)) for i in range(12))
    conjugate = tuple(sum(seed.power(-6*k)[i] for k in (1, 2, 4)) for i in range(12))
    assert seed.multiply(eta, conjugate) == (2,) + seed.ZERO[1:]
    branches = [(2,)+seed.ZERO[1:], seed.multiply(eta, eta), seed.multiply(conjugate, conjugate)]
    steps = [{seed.multiply(a, b) for b in unit_steps} for a in branches]
    assert len(set.union(*steps)) == 630
    assert all(seed.squared_modulus(a) == (4*343**2,) + seed.ZERO[1:] for layer in steps for a in layer)
    return steps


def check_64_colors(unit_steps, extra):
    inverse = [0] + [next(y for y in binary.NONZERO if binary.times(x, y) == 1)
                     for x in binary.NONZERO]
    xi = binary.exponent(2, 3)

    def reduce(row):
        return (binary.evaluate(row, xi), binary.evaluate(row, inverse[xi]))

    universe = {(t, 0) for t in binary.NONZERO} | {(0, t) for t in binary.NONZERO}
    axes = {reduce(x) for directions in extra[1:] for x in directions}
    assert axes == universe
    hyperbola = {reduce(x) for x in unit_steps}
    assert hyperbola == {(t, inverse[t]) for t in binary.NONZERO}
    assert {reduce(x) for x in extra[0]} == {(0, 0)}
    cubes = {binary.exponent(t, 3) for t in binary.NONZERO}
    mu = next(t for t in binary.NONZERO if t not in cubes)
    assert len(cubes) == 21
    assert all(binary.times(mu, binary.times(x, x)) ^ y for x, y in axes | hyperbola)
    print(f"Loop-free binary section: two complete axes and the hyperbola; 64-color multiplier {mu}.")


def packed_edges(points, directions):
    radix = strip.seed.RADIX
    assert all(max(map(abs, row)) < radix//4 for row in points)
    assert all(max(map(abs, row)) < radix//4 for row in directions)

    def pack(row):
        return sum(x*radix**i for i, x in enumerate(row))

    ids = {pack(point): i for i, point in enumerate(points)}
    assert len(ids) == len(points)
    increments = {abs(pack(row)) for row in directions}
    return {tuple(sorted((i, ids[a+d]))) for a, i in ids.items() for d in increments
            if a+d in ids}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--write-three-cnf", type=Path)
    args = parser.parse_args()
    representatives, voltages = strip.voltage_graph(strip.seed.read_seeds(args.inputs))
    unit = tuple(strip.step_vectors())
    extra = length_two(unit)
    check_64_colors(unit, extra)
    two_steps = set.union(*extra)
    for level in (1, 2, 3):
        points = [row[:5]+(row[5]+343*k,)+row[6:] for row in representatives for k in range(level)]
        one = strip.slab_edges(voltages, level)
        two = packed_edges(points, two_steps)
        assert not one & two and len(two) == (112, 301, 1782)[level-1]
        print(f"{level} layers: {len(points)} points, {len(one)} unit pairs, {len(two)} length-two pairs.")
        if level == 1:
            raw = (HERE / "two-distance-slab-one-five.txt").read_bytes()
            assert sha256(raw).hexdigest() == "6783ce4bdb9cb1076bba7a46beef20b3b6efe82e5278564844a0e85b42ab43f1"
            strip.seed.check_colours(raw.decode().strip(), len(points), one | two)
        if level == 3 and args.write_three_cnf:
            strip.seed.candidate_cnf(len(points), one | two, 5, args.write_three_cnf)


if __name__ == "__main__":
    main()
