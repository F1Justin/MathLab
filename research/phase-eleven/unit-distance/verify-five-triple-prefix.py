"""Test all remaining two positions after prescribing three additions to H."""

import argparse
from collections import Counter
import gzip
import json
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

HERE = Path(__file__).resolve().parent
geo = run_path(str(HERE / "verify-five-induced-cover.py"))
frontier = run_path(str(HERE / "new-terminal-frontier.py"))
OLD = geo["OLD"]
COLOURS = range(5)


def read_data(source, inputs, extra):
    points, edges, contacts, near, _ = geo["recover_geometry"](source, inputs, 4)
    helper = run_path(str(source / "verify-reduced-terminal-distances.py"))
    reader = run_path(str(source / "verify-disconnected-triple-terminals.py"))
    bank = reader["read_bank"](source, helper["old"], [source / name for name in frontier["MORE"]])
    assert len(bank) == 984
    for path in extra:
        bank.extend(json.loads(gzip.decompress(path.read_bytes())))
    bank = list(dict.fromkeys(bank))
    old_edges = [(a, b) for a, b in edges if b < OLD]
    rows = [[0] * 5 for _ in range(OLD)]
    for j, word in enumerate(bank):
        geo["check_word"](word, OLD, old_edges, 5)
        for i, value in enumerate(word):
            rows[i][int(value)] |= 1 << j
    world = (1 << len(bank)) - 1
    masks = helper["three_points"].list_masks
    palettes = [masks(row, rows, world) for row in contacts]
    return points, edges, contacts, near, bank, rows, palettes, masks


def assign(prefix, near, rows, palettes, world):
    """Give each eligible old colouring its first permissible prefix labelling."""
    assigned = [0, 0, 0]
    fixed = list(rows) + [[0] * 5 for _ in prefix]
    left = world
    for choice in product(COLOURS, repeat=len(prefix)):
        if any(choice[i] == choice[j] and prefix[i] in near[prefix[j]]
               for i in range(len(prefix)) for j in range(i)):
            continue
        support = left
        for p, c in zip(prefix, choice):
            support &= palettes[p].allowed[c]
        if not support:
            continue
        for i, c in enumerate(choice):
            fixed[OLD + i][c] |= support
            assigned[i] |= support
        left ^= support
    assert all(row == world ^ left for row in assigned)
    return fixed, world ^ left


def test(prefix, info):
    points, edges, contacts, near, bank, rows, palettes, masks = info
    assert len(prefix) == len(geo["checked_sites"](prefix, len(contacts))) == 3
    world = (1 << len(bank)) - 1
    fixed, good = assign(prefix, near, rows, palettes, world)
    labels = {v: OLD + j for j, v in enumerate(prefix)}
    free = [i for i in range(len(near)) if i not in labels]
    allowed = {}
    attached = set()
    for i in free:
        extra = [labels[p] for p in prefix if p in near[i]]
        if extra:
            attached.add(i)
        allowed[i] = masks([*contacts[i], *extra], fixed, world) if extra else palettes[i]
    support = [allowed[i].nonempty & good if i in allowed else 0 for i in range(len(near))]
    counts = Counter()
    tight = {}
    samples = {}
    holes = []
    for a, i in enumerate(free):
        adjacent = near[i]
        u = support[i]
        plain = 0
        min_plain = len(bank) + 1
        min_j = None
        for j in free[a + 1:]:
            common = u & support[j]
            if j in adjacent:
                key = "edge"
                if common:
                    common &= frontier["edge_support"](allowed[i], allowed[j])
                count = common.bit_count()
                counts[key] += 1
                if count < tight.get(key, len(bank) + 1):
                    tight[key] = count
                    samples[key] = [i, j]
            else:
                plain += 1
                count = common.bit_count()
                if count < min_plain:
                    min_plain, min_j = count, j
            if not common:
                holes.append([i, j])
        counts["nonedge"] += plain
        if min_plain < tight.get("nonedge", len(bank) + 1):
            tight["nonedge"] = min_plain
            samples["nonedge"] = [i, min_j]
    assert sum(counts.values()) == len(free) * (len(free) - 1) // 2
    return {"sites": prefix, "scale": 343, "coordinates": [points[OLD + p] for p in prefix],
            "prefix_edges": [[a, b] for a in prefix for b in prefix if a < b and b in near[a]],
            "prefix_supported": good.bit_count(), "individual_positions": len(free),
            "touching_prefix": len(attached), "pair_counts": dict(counts),
            "minimum_witnesses": tight, "attainers": samples, "missing_pairs": holes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, default=HERE)
    parser.add_argument("--more", type=Path, action="append", default=[])
    parser.add_argument("--prefix", action="append", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--expect-closed", action="store_true")
    args = parser.parse_args()
    assert sys.flags.optimize == 0
    info = read_data(args.source, args.inputs, args.more)
    points, edges, contacts, near, bank = info[:5]
    assert (len(points), len(edges)) == (7119, 55498)
    result = {"geometry_sha256": geo["geometry_digest"](points, edges),
              "old_colourings": len(bank), "all_sites": len(contacts), "all_edges": len(edges),
              "prefixes": []}
    for raw in args.prefix:
        row = test(list(map(int, raw.split(","))), info)
        print(json.dumps({**row, "missing_pairs": len(row["missing_pairs"])}, sort_keys=True), flush=True)
        result["prefixes"].append(row)
        args.output.write_text(json.dumps(result, sort_keys=True) + "\n")
    if args.expect_closed:
        assert all(not row["missing_pairs"] for row in result["prefixes"])


if __name__ == "__main__":
    main()
