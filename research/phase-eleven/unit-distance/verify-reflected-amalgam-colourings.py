"""Rebuild both reflected unit graphs and check their archived six-colourings."""

from argparse import ArgumentParser
import gzip
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
RECEIPTS = HERE / "verification"


def old_graph(inputs, seed):
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        archive = json.load(file)["amalgams"]
    placements = next(row["placements"] for row in archive if row["points"] == 1693)
    return seed.point_set(seed.read_seeds(inputs), 3, placements)


def reflect(old, a, b, scale, seed, conjugate):
    direction = seed.difference(b, a)
    norm = 4 * scale**2
    assert seed.squared_modulus(direction) == (norm,) + seed.ZERO[1:]
    direction_squared = seed.multiply(direction, direction)
    image = set()
    for point in old:
        offset = seed.multiply(direction_squared, conjugate(seed.difference(point, a)))
        assert all(value % norm == 0 for value in offset)
        image.add(tuple(value + term // norm for value, term in zip(a, offset)))
    assert len(image) == len(old)
    return image


def unit_edges(points, scale, seed, arcs):
    target = (scale**2,) + seed.ZERO[1:]
    residues, _, first, second = arcs["modular_inputs"](points, {target})
    residue, = residues
    prime = arcs["PRIME"]
    edges = set()
    for i, (point, p, q) in enumerate(zip(points, first, second)):
        for j in range(i + 1, len(points)):
            if (p - first[j]) * (q - second[j]) % prime != residue:
                continue
            if seed.squared_modulus(seed.difference(point, points[j])) == target:
                edges.add((i, j))
    return edges


def check(case, old, helper, arcs):
    stem = RECEIPTS / f"reflected-{case}"
    with gzip.open(stem.with_suffix(".json.gz"), "rt") as file:
        geometry = json.load(file)
    seed = helper["seed"]
    scale = geometry["scale"]
    points = [tuple(p) for p in geometry["vertices"]]
    assert len(points) == len(set(points))
    assert scale % 343 == 0
    assert points[:len(old)] == [tuple(x * (scale // 343) for x in p) for p in old]
    u, v, distance, motion = geometry["summary"]["terminal_constraint"]
    assert (distance, motion) == ("two", "line")
    image = reflect(points[:len(old)], points[u], points[v], scale, seed,
                    lambda p: helper["galois"](p, -1))
    assert set(points) == set(points[:len(old)]) | image

    edges = unit_edges(points, scale, seed, arcs)
    assert edges == {tuple(edge) for edge in geometry["unit_edges"]}
    colours = tuple(map(int, stem.with_suffix(".six.txt").read_text().strip()))
    assert len(colours) == len(points) and set(colours) == set(range(6))
    assert all(colours[a] != colours[b] for a, b in edges)
    print(f"{case}: {len(points)} vertices, {len(edges)} exact unit edges, six-colouring verified.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    helper = run_path(str(HERE / "verify-reduced-terminal-distances.py"))
    arcs = run_path(str(HERE / "planar-exterior" / "verify-exterior-contact-arcs.py"))
    old = old_graph(args.inputs, helper["seed"])
    for case in ("001", "002"):
        check(case, old, helper, arcs)


if __name__ == "__main__":
    main()
