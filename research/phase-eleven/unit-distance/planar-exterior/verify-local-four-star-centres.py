"""Check local four-point extensions with an added vertex of old degree two."""

from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
attachment = run_path(str(HERE / "verify-exterior-four-attachments.py"))


def audit(geo):
    contacts = {x: row for x, row in geo.contacts.items() if len(row) >= 2}
    degree = {x: len(row) for x, row in contacts.items()}
    centres = sorted(x for x, n in degree.items() if n == 2)
    counts = Counter()
    failures = []
    for centre in centres:
        neighbours = sorted(y for d in geo.unit if (y := centre + d) in contacts)
        for a, b, c in combinations(neighbours, 3):
            counts["star_choices"] += 1
            leaves = (a, b, c)
            if any(x < centre and degree[x] == 2 for x in leaves):
                continue
            ab, ac, bc = (a-b in geo.unit, a-c in geo.unit, b-c in geo.unit)
            if (degree[a] + ab + ac < 4 or degree[b] + ab + bc < 4
                    or degree[c] + ac + bc < 4):
                continue
            sites = (centre, *leaves)
            links = [(0, 1), (0, 2), (0, 3)]
            links.extend(edge for present, edge in ((ab, (1, 2)), (ac, (1, 3)), (bc, (2, 3)))
                         if present)
            counts["minimum_degree_five"] += 1
            counts[f"induced_new_edges_{len(links)}"] += 1
            witness = attachment["support"]([geo.palette(x) for x in sites], links, geo.full)
            if not witness:
                failures.append({"scale": 343, "points": [geo.unpack(x) for x in sites],
                                 "old_neighbors": [contacts[x] for x in sites], "new_edges": links})
    return {"centres": len(centres), "local_sites": len(contacts), "base_models": len(geo.bank),
            "counts": dict(counts), "failures": failures}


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
    print(json.dumps({**result, "failures": len(result["failures"])}, sort_keys=True))
    if args.expect_closed:
        assert not result["failures"]


if __name__ == "__main__":
    main()
