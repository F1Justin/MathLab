"""Verify the 3,402-vertex partial coloring and its palette-component obstruction."""

import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
from itertools import combinations
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("strip", HERE / "verify-line-strip.py")
strip = importlib.util.module_from_spec(spec)
spec.loader.exec_module(strip)


def components(neighbours, colors, palette):
    component = {}
    for i, color in enumerate(colors):
        if color not in palette or i in component:
            continue
        component[i] = i
        pending = [i]
        for vertex in pending:
            for j in neighbours[vertex]:
                if colors[j] in palette and j not in component:
                    component[j] = i
                    pending.append(j)
    return component


def verify_saturation(neighbours, colors, missing):
    counts = Counter()
    for size in range(1, 6):
        for palette in map(set, combinations("01234", size)):
            component = components(neighbours, colors, palette)
            for i in missing:
                contact = {}
                for j in neighbours[i]:
                    if j in component:
                        contact.setdefault(component[j], set()).add(colors[j])
                assert palette in contact.values()
                counts[size] += 1
    assert counts == {1: 300, 2: 600, 3: 600, 4: 300, 5: 60}
    print("All 60 omitted points are blocked under every one-palette component permutation.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    points, voltages = strip.voltage_graph(strip.seed.read_seeds(args.inputs))
    raw = (HERE / "strip-partial-five.txt").read_bytes()
    assert sha256(raw).hexdigest() == "b3aa46bb8e245351ecd22f6f122a0c88fff81d49e1518b39310c934085e5572e"
    colors = raw.decode().strip()
    assert len(colors) == len(points)*3 and set(colors) == set("01234?")
    missing = {i for i, c in enumerate(colors) if c == "?"}
    assert Counter(i % 3 for i in missing) == {0: 11, 1: 30, 2: 19}
    edges = strip.slab_edges(voltages, 3)
    remaining = [(i, j) for i, j in edges if not ({i, j} & missing)]
    assert (len(colors)-len(missing), len(remaining)) == (3402, 21053)
    assert all(colors[i] != colors[j] for i, j in remaining)
    print("3,402 retained vertices, 21,053 exact induced unit edges, independently checked five-coloring.")
    neighbours = [set() for _ in colors]
    for i, j in edges:
        neighbours[i].add(j)
        neighbours[j].add(i)
    verify_saturation(neighbours, colors, missing)


if __name__ == "__main__":
    main()
