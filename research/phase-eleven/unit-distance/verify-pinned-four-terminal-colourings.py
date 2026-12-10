"""Verify the fixed triple and all independent fourth attachments without SAT."""

from argparse import ArgumentParser
import gzip
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
TERMINALS = (980, 1006)


def can_extend(geometry, colours, point):
    return len({colours[i] for i in geometry.contacts.get(point, ())}) < 5


def audit(geometry, shortlist, candidate_models):
    assert shortlist["terminal_ids"] == list(TERMINALS) and shortlist["scale"] == 343
    u, v = TERMINALS
    fixed = [geometry.ext.packed(tuple(x)) for x in shortlist["fixed"]]
    assert len(fixed) == len(set(fixed)) == 3 and set(fixed) <= geometry.fifth
    assert all(x-y not in geometry.unit for i, x in enumerate(fixed) for y in fixed[i+1:])
    assert geometry.ext.packed(geometry.points[u])-geometry.ext.packed(geometry.points[v]) in geometry.two
    acceptable = [row for row in geometry.bank if row[u] == row[v]
                  and all(can_extend(geometry, row, p) for p in fixed)]
    known, = acceptable
    needed = {p for p in geometry.fifth if not can_extend(geometry, known, p)
              and all(x != p and x-p not in geometry.unit for x in fixed)}
    assert needed == {geometry.ext.packed(tuple(p)) for p in shortlist["fourth"]}
    assert len(needed) == len(shortlist["fourth"]) == 285

    old_edges = geometry.seed.edge_set(geometry.points, 3, 2)
    rows = sorted(set(candidate_models))
    for row in rows:
        geometry.seed.check_colours(row, len(geometry.points), old_edges)
        assert row[u] == row[v]
        assert all(can_extend(geometry, row, point) for point in fixed)
    gaps = sorted(point for point in needed
                  if not any(can_extend(geometry, row, point) for row in rows))
    return {"candidate_sites": len(needed), "verified_distinct_models": len(rows),
            "covered_sites": len(needed) - len(gaps),
            "uncovered_scaled_coordinates": [geometry.unpack(point) for point in gaps]}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--shortlist", type=Path, required=True)
    parser.add_argument("--models", type=Path, action="append", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--expect-closed", action="store_true")
    args = parser.parse_args()
    models = []
    for path in args.models:
        with gzip.open(path, "rt") as handle:
            models.extend(json.load(handle))
    frontier = run_path(str(args.source / "new-terminal-frontier.py"))
    geo = frontier["Geometry"](args.source, args.inputs, [])
    result = audit(geo, json.loads(args.shortlist.read_text()), models)
    args.output.write_text(json.dumps(result, sort_keys=True)+"\n")
    print(json.dumps({**result, "uncovered_scaled_coordinates":
                      len(result["uncovered_scaled_coordinates"])}, sort_keys=True))
    if args.expect_closed:
        assert not result["uncovered_scaled_coordinates"]


if __name__ == "__main__":
    main()
