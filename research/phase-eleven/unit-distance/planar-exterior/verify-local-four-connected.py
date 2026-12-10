"""Verify connected local four-point additions whose old degrees are at least three."""

from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
attachment = run_path(str(HERE / "verify-exterior-four-attachments.py"))
VERTEX_PAIRS = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))


def star_shapes(neighbours, old_degree):
    for centre, row in enumerate(neighbours):
        for a, b, c in combinations(sorted(row), 3):
            ab, ac, bc = (a in neighbours[b], a in neighbours[c], b in neighbours[c])
            if (old_degree[a] + ab + ac < 4 or old_degree[b] + ab + bc < 4
                    or old_degree[c] + ac + bc < 4):
                continue
            if (a < centre and ab and ac or b < centre and ab and bc
                    or c < centre and ac and bc):
                continue
            yield (centre, a, b, c)


def degree_two_shapes(neighbours, old_degree):
    for b, adjacent_b in enumerate(neighbours):
        for c in sorted(x for x in adjacent_b if b < x):
            adjacent_c = neighbours[c]
            leaves_b = adjacent_b - adjacent_c - {c}
            leaves_c = adjacent_c - adjacent_b - {b}
            for a in leaves_b:
                for d in leaves_c:
                    if d in neighbours[a]:
                        cycle = (tuple(sorted((a, b))), tuple(sorted((c, d))),
                                 tuple(sorted((d, a))))
                        if (b, c) > min(cycle):
                            continue
                    elif old_degree[a] < 4 or old_degree[d] < 4:
                        continue
                    yield (a, b, c, d)


def audit(geo):
    sites = sorted(geo.third)
    ids = {site: i for i, site in enumerate(sites)}
    neighbours = [{ids[x] for step in geo.unit if (x := site + step) in ids} for site in sites]
    contacts = [geo.contacts[site] for site in sites]
    old_degree = [len(row) for row in contacts]
    palettes = [geo.palette(site) for site in sites]
    counts = Counter()
    failures = []
    for shapes in (star_shapes(neighbours, old_degree), degree_two_shapes(neighbours, old_degree)):
        for quartet in shapes:
            links = [(a, b) for a, b in VERTEX_PAIRS if quartet[b] in neighbours[quartet[a]]]
            degrees = tuple(sorted(sum(i in edge for edge in links) for i in range(4)))
            counts[str(degrees)] += 1
            if not attachment["support"]([palettes[i] for i in quartet], links, geo.full):
                failures.append({"scale": 343, "points": [geo.unpack(sites[i]) for i in quartet],
                                 "old_neighbors": [contacts[i] for i in quartet], "new_edges": links})
    return {"sites": len(sites), "base_models": len(geo.bank),
            "connected_shape_counts": dict(counts), "failures": failures}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--expect-closed", action="store_true")
    args = parser.parse_args()
    frontier = run_path(str(args.source / "new-terminal-frontier.py"))
    result = audit(frontier["Geometry"](args.source, args.inputs, []))
    args.output.write_text(json.dumps(result, sort_keys=True)+"\n")
    print(json.dumps({**result,"failures":len(result["failures"])}, sort_keys=True), flush=True)
    if args.expect_closed:
        assert not result["failures"]


if __name__ == "__main__":
    main()
