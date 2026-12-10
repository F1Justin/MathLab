"""Replay degree-two length-two terminal wedges with two old neighbours."""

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
pack, union, three = helper["pack"], helper["union"], helper["three_points"]


def collect_wedges(near, contacts, old_points, length_two, masks, full):
    required_old = set()
    terminals_new = defaultdict(set)
    old_count = 0
    for x, (u, v) in near.items():
        for direction in length_two:
            z = x+direction
            if z in old_points:
                old_count += 1
                allowed = full ^ union(c & (a | b)
                                       for a, b, c in zip(masks[u], masks[v], masks[old_points[z]]))
                required_old.add(allowed)
            elif z in contacts:
                terminals_new[z].add(x)
    assert (old_count, len(required_old)) == (4596, 4072)
    assert (len(terminals_new), sum(map(len, terminals_new.values()))) == (92193, 136053)
    return required_old, terminals_new


def check_old_terminals(required, options, fourth, fifth, steps, full):
    adjacent = {three.pair_models(options[x], options[x+d])
                for x in fourth for d in steps if d > 0 and x+d in fourth}
    target = three.inclusion_minima(required)
    adjacent = three.inclusion_minima(adjacent)
    independent = three.inclusion_minima(fifth.values())
    assert (len(target), len(adjacent), len(independent)) == (3996, 9966, 2082)
    for req in target:
        upto = full.bit_count()-req.bit_count()
        for mask in adjacent:
            if mask.bit_count() > upto:
                break
            assert mask & req

    excluded = [0] * full.bit_count()
    for i, mask in enumerate(independent):
        for k in range(len(excluded)):
            if not mask & (1 << k):
                excluded[k] |= 1 << i
    universe = (1 << len(independent))-1
    for req in target:
        available = [a & req for a in independent]
        minimum = min(m.bit_count() for m in available)
        assert minimum > 0
        later = universe
        for i, mask in enumerate(available):
            later ^= 1 << i
            if mask.bit_count()+minimum > req.bit_count():
                continue
            remaining = later
            while remaining and mask:
                bit = mask & -mask
                remaining &= excluded[bit.bit_length()-1]
                mask ^= bit
            assert not remaining
    print("All 4,596 old-terminal wedges are compatible with every relevant pair of attachments.")


def check_new_terminals(terminals, contacts, near, options, fourth, fifth, masks, steps, full):
    other_than = {x: [union(m for j, m in enumerate(options[x].allowed) if i != j)
                      for i in range(5)] for x in fourth}
    minima = three.inclusion_minima(fifth.values())
    count_adjacent = count_independent = 0
    for z, xs in terminals.items():
        adjacent = {z+d for d in steps if z+d in fourth}
        for x in xs:
            w1, w2 = near[x]
            allowed = [a & ~(b | c) for a, b, c in zip(options[z].allowed, masks[w1], masks[w2])]
            for y in adjacent:
                if y-x in steps:
                    continue
                count_adjacent += 1
                assert any(a & b for a, b in zip(allowed, other_than[y]))
            if len(contacts[z]) < 2:
                continue
            count_independent += 1
            available = union(allowed)
            upto = full.bit_count()-available.bit_count()
            for small in minima:
                if small.bit_count() > upto:
                    break
                if available & small:
                    continue
                assert all(available & w for y, w in fifth.items()
                           if y != z and y not in adjacent and y-x not in steps)
                break
    assert (count_adjacent, count_independent) == (284398, 44498)
    print(f"New terminals checked in {count_adjacent:,} adjacent attachment cases and "
          f"{count_independent:,} nonadjacent-attachment endpoint pairs.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    start = perf_counter()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as source:
        placements = next(row["placements"] for row in json.load(source)["amalgams"]
                          if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placements)
    old_points = {pack(point): i for i, point in enumerate(points)}
    edges = seed.edge_set(points, 3, 2)
    assert (len(points), len(edges)) == (1693, 10182)
    steps = set(extension.all_steps())
    length_two = set(old["double_new"].added.length_two_directions())
    assert (len(steps), len(length_two)) == (294, 882)
    contacts = defaultdict(list)
    for x, i in old_points.items():
        for d in steps:
            if x+d not in old_points:
                contacts[x+d].append(i)
    near = {x: row for x, row in contacts.items() if len(row) == 2}
    fourth = {x for x, row in contacts.items() if len(row) >= 4}
    assert (len(near), len(fourth)) == (19845, 5426)

    bank = old["read_bank"]()
    extra = json.loads((HERE / "adjacent-attachment-inequality-colouring.json").read_text())
    bank.append(extra["colours"][:1693])
    masks = old["double_new"].old_color_masks(points, edges, bank)
    assert len(set(bank)) == 700
    full = (1 << len(bank))-1
    required_old, terminals_new = collect_wedges(near, contacts, old_points, length_two, masks, full)
    options = {x: three.list_masks(contacts[x], masks, full)
               for x in fourth | terminals_new.keys()}
    fifth = {x: options[x].nonempty for x in fourth if len(contacts[x]) >= 5}
    assert len(fifth) == 2744
    check_old_terminals(required_old, options, fourth, fifth, steps, full)
    check_new_terminals(terminals_new, contacts, near, options, fourth, fifth, masks, steps, full)
    print(f"Finished in {perf_counter()-start:.2f}s.")


if __name__ == "__main__":
    main()
