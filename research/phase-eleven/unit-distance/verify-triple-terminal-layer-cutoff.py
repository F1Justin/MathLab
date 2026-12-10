"""Check that no relevant fourth-layer length-two terminal has two unit neighbours."""

import argparse
from collections import defaultdict
import gzip
import importlib.util
import json
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("extension", HERE / "verify-one-point-extension.py")
extension = importlib.util.module_from_spec(spec)
spec.loader.exec_module(extension)
seed = extension.seed
pack = extension.packed


def verify_wedges(points, high_three, high_four, steps):
    eta = tuple(sum(seed.power(6*j)[i] for j in (1, 2, 4)) for i in range(12))
    conjugate = tuple(sum(seed.power(-6*j)[i] for j in (1, 2, 4)) for i in range(12))
    multipliers = ((2,) + seed.ZERO[1:], seed.multiply(eta, eta), seed.multiply(conjugate, conjugate))
    old_wedges = 0
    for exponent in (-4, 4):
        root = 28 if exponent > 0 else 14
        delta = seed.delta_power_numerator(exponent)
        for j in range(42):
            unit = seed.multiply(delta, seed.power(j))
            unit_value = pack(unit)
            lower_displacements = [unit_value - pack(seed.multiply(unit, seed.power(6*r)))
                                   for r in range(1, 7)]
            for a in multipliers:
                two_from_old_unit = unit_value - pack(seed.multiply(seed.multiply(unit, seed.power(-root)), a))
                two = pack(seed.multiply(unit, a))
                neighbours_from_old_two = [two - pack(seed.multiply(unit, seed.power(root+6*r)))
                                           for r in range(7)]
                for point in points:
                    if point+two_from_old_unit in points:
                        old_wedges += 1
                        assert not any(point+offset in high_three for offset in lower_displacements)
                    assert sum(point+offset in high_four for offset in neighbours_from_old_two) < 2

            # The other endpoint is new. Its length-two vector has the same
            # denominator exponent and root quotient lambda times a seventh root.
            other_terminal = [unit_value - pack(seed.multiply(
                seed.multiply(unit, seed.power(-root-6*r)), a
            )) for r in range(7) for a in multipliers]
            for point in points:
                for offset in lower_displacements:
                    y = point+offset
                    if y not in high_three:
                        continue
                    for partner_offset in other_terminal:
                        z = point+partner_offset
                        if z not in points:
                            assert y not in high_four and z-y not in steps
    assert old_wedges == 136
    print("Verified 136 old wedges and excluded all fourth-layer two-neighbour terminal configurations.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as source:
        placement = next(row["placements"] for row in json.load(source)["amalgams"] if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placement)
    assert len(points) == 1693
    old = {pack(point) for point in points}
    steps = set(extension.all_steps())
    assert len(steps) == 294
    contacts = defaultdict(int)
    for point in old:
        for step in steps:
            candidate = point+step
            if candidate not in old:
                contacts[candidate] += 1
    # All identities in the wedge check use denominator 2401.
    high_three = {7*x for x, degree in contacts.items() if degree >= 3}
    high_four = {7*x for x, degree in contacts.items() if degree >= 4}
    assert (len(high_three), len(high_four)) == (11832, 5426)
    verify_wedges({7*x for x in old}, high_three, high_four, {7*step for step in steps})


if __name__ == "__main__":
    main()
