"""Check old endpoint inequalities in every second-layer low-degree wedge."""

import argparse
from collections import defaultdict
import gzip
import json
from pathlib import Path
from runpy import run_path
import sys
from time import perf_counter


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
helper = run_path(str(HERE / "verify-reduced-terminal-distances.py"))
seed, extension, old = helper["seed"], helper["extension"], helper["old"]
pack, unpack, union = helper["pack"], helper["unpack"], helper["union"]
three = helper["three_points"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    started = perf_counter()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        placed = next(row["placements"] for row in json.load(file)["amalgams"] if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placed)
    positions = {pack(a): i for i, a in enumerate(points)}
    n = len(points)
    edges = seed.edge_set(points, 3, 2)
    assert (n, len(edges)) == (1693, 10182)
    steps = set(extension.all_steps())
    level2 = seed.power_of_pi(2)
    step2 = {s for s in steps if all(t % 343 == 0 for t in seed.multiply(unpack(s),level2))}
    assert len(step2) == 210
    contacts = defaultdict(list)
    for x, i in positions.items():
        for step in steps:
            if x+step not in positions:
                contacts[x+step].append(i)
    # Keep only the second-layer neighbours of H with precisely one old contact.
    one = {}
    for x, i in positions.items():
        for step in step2:
            y = x+step
            if y in contacts and len(contacts[y]) == 1:
                one[y] = i
    dirs = {s for s in old["double_new"].added.length_two_directions()
            if all(t % 343 == 0 for t in seed.multiply(unpack(s),level2))}
    assert len(dirs) == 630
    wedges = defaultdict(set)
    for z, j in positions.items():
        for s in dirs:
            x = z+s
            if x in one:
                w = one[x]
                pair = (min(w, j), max(w, j))
                if pair not in edges:
                    wedges[pair].add(x)
    assert (len(wedges), sum(map(len, wedges.values()))) == (7409, 9052)
    bank = old["read_bank"]()
    extra = json.loads((HERE/"adjacent-attachment-inequality-colouring.json").read_text())
    bank.append(extra["colours"][:n])
    assert len(set(bank)) == 700
    masks = old["double_new"].old_color_masks(points, edges, bank)
    full = (1 << len(bank))-1
    required = {full ^ union(a & b for a, b in zip(masks[i], masks[j])) for i, j in wedges}
    req_min = three.inclusion_minima(required)
    addable = [three.list_masks(row, masks, full).nonempty
               for row in contacts.values() if len(row) >= 5]
    attach_min = three.inclusion_minima(addable)
    assert (len(addable), len(req_min), len(attach_min)) == (2744, 7109, 2082)

    # For each model store the attachment options it excludes.
    excluded = [0]*len(bank)
    for i, w in enumerate(attach_min):
        for j in range(len(bank)):
            if not w & (1<<j):
                excluded[j] |= 1 << i
    full_sites = (1<<len(attach_min))-1
    for req in req_min:
        usable = [req & w for w in attach_min]
        smallest = min(w.bit_count() for w in usable)
        assert smallest > 0
        later = full_sites
        for i, sub in enumerate(usable):
            later ^= 1<<i
            if smallest+sub.bit_count() > req.bit_count():
                continue
            rest = later
            while rest and sub:
                b = sub&-sub
                rest &= excluded[b.bit_length()-1]
                sub ^= b
            assert not rest
    print("9,052 exact second-layer wedges yield 7,409 old endpoint pairs. "
          "All are distinguishable with every relevant independent attachment.")
    print(f"Verified {len(req_min):,} minimal target sets and {len(attach_min):,} "
          f"minimal attachment sets in {perf_counter()-started:.2f}s.")


if __name__ == "__main__":
    main()
