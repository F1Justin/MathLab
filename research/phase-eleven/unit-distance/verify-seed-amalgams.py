"""Rebuild the actual seed amalgams and check their five-coloring witnesses."""

import argparse
import gzip
import hashlib
import itertools
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True

from verify import ZERO, difference, multiply, power, squared_modulus


INPUTS = {
    440: "ec96c3a0a527cbe0ee184fc6b1e7b9b6654f363f0ebb485ba36595beedaa6b52",
    442: "4f3b3a55ea559825ddcae760e56bb6ed69889ed2cd86e3596931a6bd3372a379",
    449: "58a45c4e653ff63e0218e1dec988e0a532905969dda3fc7bf84a3c83874a3848",
}
DELTA_NUMERATOR = (-1, 3, 2, 0, 1, -4, 1, 3, 3, -4, -5, -2)
PI_7 = difference(power(0), power(6))
RADIX = 2**40


def read_seeds(directory):
    seeds = {}
    for order, digest in INPUTS.items():
        raw = (directory / f"G{order}.k21").read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest
        header, *rows = raw.splitlines()
        assert header.split() == [b"K21", b"42", b"12", b"49", str(order).encode()]
        entries = [tuple(map(int, row.split())) for row in rows]
        assert all(len(row) == 13 for row in entries)
        vertices = {row[:12] for row in entries}
        assert len(vertices) == len(entries) == order
        seeds[order] = vertices
    return seeds


def delta_power_numerator(exponent):
    numerator = DELTA_NUMERATOR
    if exponent < 0:
        numerator = tuple(sum(a * power(-i)[j] for i, a in enumerate(numerator))
                          for j in range(12))
    value = power(0)
    for _ in range(abs(exponent)):
        value = multiply(numerator, value)
    return value


def point_set(seeds, exponent, placements=()):
    points = {tuple(7**(exponent-2)*a for a in v)
              for vertices in seeds.values() for v in vertices}
    for order, delta_turn, xi_turn, shift in placements:
        assert exponent >= abs(delta_turn) + 2
        angle = multiply(delta_power_numerator(delta_turn), power(xi_turn))
        factor = 7**(exponent-2-abs(delta_turn))
        for point in seeds[order]:
            rotated = multiply(point, angle)
            points.add(tuple(factor*a+b for a, b in zip(rotated, shift)))
    return sorted(points)


def power_of_pi(radius):
    value = power(0)
    for _ in range(radius):
        value = multiply(value, PI_7)
    return value


def edge_set(points, exponent, radius):
    # Numerators represent coordinates after multiplication by 7^exponent.
    assert radius <= exponent
    pi = power_of_pi(radius)
    assert all(all(c % 7**exponent == 0 for c in multiply(p, pi)) for p in points)
    directions = set()
    for turn in range(-radius, radius+1):
        factor = 7**(exponent-abs(turn))
        base = tuple(factor*a for a in delta_power_numerator(turn))
        for j in range(42):
            directions.add(multiply(base, power(j)))
    assert len(directions) == 42*(2*radius+1)
    assert all(squared_modulus(s) == (7**(2*exponent),) + ZERO[1:] for s in directions)

    # Each coordinate of x+s-y has absolute value < RADIX. Packing and
    # equality of the packed sums then agree by successive radix reduction.
    assert all(RADIX//4 > max(map(abs, v)) for v in itertools.chain(points, directions))
    def packed(v):
        return sum(a*RADIX**i for i, a in enumerate(v))

    indices = {packed(v):i for i, v in enumerate(points)}
    assert len(indices) == len(points)
    pairs = set()
    for step in map(packed, directions):
        if step > 0:
            for a, i in indices.items():
                if a + step in indices:
                    j = indices[a+step]
                    pairs.add((min(i, j), max(i, j)))
    return pairs


def check_colours(model, order, pairs, colours=5):
    assert len(model) == order and set(model) <= set(map(str, range(colours)))
    assert all(model[i] != model[j] for i, j in pairs)


def canonical(word):
    names = {}
    return tuple(names.setdefault(c, len(names)+1) for c in word)


def check_base(seeds, cert):
    points = point_set(seeds, 2)
    pairs = edge_set(points, 2, 1)
    n = len(points)
    assert (n, len(pairs)) == (535, 2756)

    # Cover both terminal relations for every nonedge using integer bitsets.
    all_bits = (1 << n)-1
    equal = [all_bits ^ (1 << i) for i in range(n)]
    different = equal[:]
    for i, j in pairs:
        equal[i] ^= 1 << j
        equal[j] ^= 1 << i
    assert len(cert["pair_models"]) == 70
    for model in cert["pair_models"]:
        check_colours(model, n, pairs)
        colour_sets = {label:0 for label in "01234"}
        for i, c in enumerate(model):
            colour_sets[c] |= 1 << i
        for i, c in enumerate(model):
            equal[i] &= ~colour_sets[c]
            different[i] &= colour_sets[c]
    assert not any(equal) and not any(different)
    print("535 points, 2,756 unit edges; all nonedges are flexible in the 70 verified models.")

    origin = points.index(ZERO)
    adjacent = [j if i == origin else i for i, j in pairs if origin in (i, j)]
    lead = min(points[j] for j in adjacent)
    spokes = [points.index(multiply(lead, power(6*j))) for j in range(7)]
    assert set(spokes) == set(adjacent)
    patterns = {canonical(word) for word in itertools.product(range(4), repeat=7)}
    assert len(patterns) == len(cert["star_models"]) == 715
    for model in cert["star_models"]:
        check_colours(model, n, pairs)
        assert all(model[origin] != model[j] for j in spokes)
        patterns.remove(canonical(model[j] for j in spokes))
    assert not patterns
    print("All 715 permitted seven-spoke partitions extend to verified five-colorings.")


def check_amalgams(seeds, cert):
    confirmed = {}
    for sample in cert["amalgams"]:
        points = point_set(seeds, sample["scale_exponent"], sample["placements"])
        pairs = edge_set(points, sample["scale_exponent"], sample["level"])
        assert (len(points), len(pairs)) == (sample["points"], sample["edges"])
        if "colours" in sample:
            labels = sample.get("colour_limit", 5)
            check_colours(sample["colours"], len(points), pairs, labels)
            print(f"{len(points)} points, {len(pairs)} unit edges; verified {labels}-coloring.")
            if "six_colour_witness" in sample:
                check_colours(sample["six_colour_witness"], len(points), pairs, 6)
        else:
            print(f"{len(points)} points, {len(pairs)} unit edges; exact candidate, no color verdict.")
        confirmed[len(points)] = pairs
    return confirmed


def candidate_cnf(order, pairs, colours, path):
    def var(vertex, colour):
        return colours*vertex + colour + 1

    neighbours = [set() for _ in range(order)]
    for i, j in pairs:
        neighbours[i].add(j)
        neighbours[j].add(i)
    triangles = ((i, j, k) for i, j in pairs for k in neighbours[i] & neighbours[j] if j < k)
    triangle = min(triangles, key=lambda t: (-sum(len(neighbours[i]) for i in t), t))
    clauses = order*(1 + colours*(colours-1)//2) + len(pairs)*colours + 3
    with path.open("w") as output:
        print(f"p cnf {order*colours} {clauses}", file=output)
        for i in range(order):
            print(*(var(i, c) for c in range(colours)), 0, file=output)
            for c, d in itertools.combinations(range(colours), 2):
                print(-var(i, c), -var(i, d), 0, file=output)
        for i, j in sorted(pairs):
            for c in range(colours):
                print(-var(i, c), -var(j, c), 0, file=output)
        # A global color permutation makes the three labels of this triangle
        # equal to 0, 1, 2 in the specified order.
        for c, i in enumerate(triangle):
            print(var(i, c), 0, file=output)
    print(f"{colours}-color CNF, {order*colours} variables and {clauses} clauses.")


def check_solver_assignment(log, order, pairs, colours):
    selected = {int(token) for line in log.read_text().splitlines() if line.startswith("v ")
                for token in line.split()[1:] if int(token) > 0}
    result = []
    for vertex in range(order):
        matching = [c for c in range(colours) if colours*vertex+c+1 in selected]
        assert len(matching) == 1
        result.append(str(matching[0]))
    check_colours("".join(result), order, pairs, colours)
    print(f"Solver model gives a verified {colours}-coloring of all {len(pairs)} unit edges.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, help="Directory with G440.k21, G442.k21 and G449.k21")
    parser.add_argument("--write-cnf", type=Path, help="Write a coloring CNF of the 1,693-point candidate")
    parser.add_argument("--check-model", type=Path, help="Check the DIMACS v-lines of a solver output")
    parser.add_argument("--colours", type=int, choices=(5, 6), default=5)
    args = parser.parse_args()
    seeds = read_seeds(args.inputs)
    with gzip.open(Path(__file__).with_name("seed-amalgam-colourings.json.gz"), "rt") as source:
        cert = json.load(source)
    assert squared_modulus(DELTA_NUMERATOR) == (49,) + ZERO[1:]
    assert any(x % 7 for x in DELTA_NUMERATOR)
    assert all(x % 7 == 0 for x in multiply(PI_7, DELTA_NUMERATOR))
    check_base(seeds, cert)
    confirmed = check_amalgams(seeds, cert)
    if args.write_cnf:
        candidate_cnf(1693, confirmed[1693], args.colours, args.write_cnf)
    if args.check_model:
        check_solver_assignment(args.check_model, 1693, confirmed[1693], args.colours)


if __name__ == "__main__":
    main()
