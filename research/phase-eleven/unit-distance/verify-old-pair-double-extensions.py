"""Check all old length-two terminal relations under both two-point attachments."""

import argparse
import gzip
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("double_new", HERE / "verify-double-new-terminals.py")
double_new = importlib.util.module_from_spec(spec)
spec.loader.exec_module(double_new)
seed, extension = double_new.seed, double_new.extension
two_points = double_new.two_points
length_two = two_points.old_pairs.terminals.length_two


def read_bank():
    bank = double_new.bank_from_files()
    for file in ("one-extension-all-distinct-colourings.json.gz", "single-new-double-extension-colourings.json.gz"):
        with gzip.open(HERE / file, "rt") as source:
            bank.extend(json.load(source))
    assert len(bank) == 289
    extra = (HERE / "old-pair-double-extension-colourings.json.gz").read_bytes()
    assert sha256(extra).hexdigest() == "cbf3cef6164d1e6a8431a904317ee4ac21384ffb168825fbdc813980aeb7a395"
    bank.extend(json.loads(gzip.decompress(extra)))
    assert len(set(bank)) == len(bank) == 699
    return bank


def terminal_model_sets(pairs, old_colors, all_models):
    for i, j in pairs:
        same = 0
        for a, b in zip(old_colors[i], old_colors[j]):
            same |= a & b
        yield same
        yield all_models ^ same


def check_adjacent(options, unit_steps, relations):
    count = 0
    positive = [step for step in unit_steps if step > 0]
    for x, (left, single_left) in options.items():
        for step in positive:
            y = x+step
            if y not in options:
                continue
            right, single_right = options[y]
            conflict = 0
            for a, b in zip(single_left, single_right):
                conflict |= a & b
            compatible = left & right & ~conflict
            assert all(compatible & required for required in relations)
            count += 1
    assert count == 18432
    print("Verified both old terminal relations for all 18,432 adjacent attachments.")


def check_coextendible(options, relations, count):
    excluded = []
    for model in range(count):
        bit = 1 << model
        excluded.append(sum(1 << i for i, colours in enumerate(options) if not colours & bit))
    full = (1 << len(options))-1
    later = [full ^ ((1 << (i+1))-1) for i in range(len(options))]
    for required in relations:
        available = [choices & required for choices in options]
        minimum = min(choices.bit_count() for choices in available)
        assert minimum > 0
        size = required.bit_count()
        if 2*minimum > size:
            continue
        for i, remaining in enumerate(available):
            if remaining.bit_count()+minimum > size:
                continue
            candidates = later[i]
            while candidates and remaining:
                first = remaining & -remaining
                remaining ^= first
                candidates &= excluded[first.bit_length()-1]
            assert not candidates
    print("Verified simultaneous extendibility for all 3,763,396 high-neighbour pairs and 474 old relations.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as source:
        placed = next(row["placements"] for row in json.load(source)["amalgams"] if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placed)
    unit = seed.edge_set(points, 3, 2)
    direction_groups = length_two.length_two(tuple(length_two.strip.step_vectors()))
    pairs = length_two.packed_edges(points, set.union(*direction_groups))
    assert (len(points), len(unit), len(pairs)) == (1693, 10182, 237)

    bank = read_bank()
    masks = double_new.old_color_masks(points, unit, bank)
    full = (1 << len(bank))-1
    contacts = double_new.contacts_from_points(points)
    options = {x: two_points.allowed_and_singletons(row, masks, full)
               for x, row in contacts.items() if len(row) >= 4}
    high = [options[x][0] for x in sorted(options) if len(contacts[x]) >= 5]
    assert (len(options), len(high)) == (5426, 2744)
    relations = list(terminal_model_sets(sorted(pairs), masks, full))
    check_adjacent(options, set(extension.all_steps()), relations)
    check_coextendible(high, relations, len(bank))


if __name__ == "__main__":
    main()
