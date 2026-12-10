"""Replay two exact unit-distance augmentation trajectories without a solver."""

import argparse
import gzip
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent


def replay(seed, base, initial, rows, *, status, field, terminals=None):
    points, colours = initial
    full = points + [tuple(row["point"]) for row in rows]
    assert len(full) == len(set(full)) == 1729
    edges = seed["edge_set"](full, 3, 3)
    assert sum(v < len(base) for u, v in edges) == 10182

    neighbours = [set() for _ in full]
    for u, v in edges:
        neighbours[v].add(u)
    prefix_edges = {(u, v) for u, v in edges if v < len(points)}
    seed["check_colours"](colours, len(points), prefix_edges)
    if terminals is not None:
        u, v = terminals
        modulus = seed["squared_modulus"]
        distance = modulus(seed["difference"](base[u], base[v]))
        assert distance == (4 * 343 ** 2,) + seed["ZERO"][1:]
        assert colours[u] == colours[v]

    for vertex, row in enumerate(rows, start=len(points)):
        assert row["status"] == status and row["selection"] == "all-five-neighbour-colours"
        old_neighbours = neighbours[vertex]
        assert len(old_neighbours) == row["new_edges"]
        assert {colours[neighbour] for neighbour in old_neighbours} == set("01234")
        prefix_edges.update((neighbour, vertex) for neighbour in old_neighbours)
        colours = row[field]
        seed["check_colours"](colours, vertex + 1, prefix_edges)
        if terminals is not None:
            assert colours[u] == colours[v]
    assert prefix_edges == edges
    return len(edges)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    seed = run_path(str(HERE / "verify-seed-amalgams.py"))
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as archive:
        base = next(row for row in json.load(archive)["amalgams"] if row["points"] == 1693)
    points = seed["point_set"](seed["read_seeds"](args.inputs), 3, base["placements"])
    assert len(points) == 1693
    with gzip.open(HERE / "augmentation-trajectories.json.gz", "rt") as archive:
        runs = json.load(archive)

    ordinary = runs["ordinary"]
    assert len(ordinary) == 36
    ordinary_edges = replay(seed, points, (points, base["colours"]), ordinary,
                            status="SAT", field="five_colours")
    assert ordinary_edges == 10509
    print(f"Ordinary run: {len(ordinary)} exact five-colour witnesses, {ordinary_edges} final edges.")

    seed_row, *locked = runs["equal"]
    assert seed_row["terminals"] == [864, 1644]
    assert len(seed_row["start"]) == 3 and len(locked) == 33
    warm_points = points + list(map(tuple, seed_row["start"]))
    locked_edges = replay(seed, points, (warm_points, seed_row["initial_equal_colours"]), locked,
                          status="SAT_EQUAL", field="equal_colours", terminals=seed_row["terminals"])
    assert locked_edges == 10506
    print(f"Equal-terminal run: initial witness and {len(locked)} exact five-colour witnesses, "
          f"{locked_edges} final edges and one old length-two terminal pair.")


if __name__ == "__main__":
    main()
