"""Replay ordinary five-colour coverage for all fifth points of fixed quadruples."""

import argparse
from functools import reduce
from gzip import decompress
import json
from operator import and_
from pathlib import Path
from runpy import run_path
import sys


HERE = Path(__file__).resolve().parent
geometry = run_path(str(HERE / "verify-five-induced-cover.py"))
shortest = run_path(str(HERE / "verify-five-shortest-cover.py"))
OLD = geometry["OLD"]


def coverage(prefix, support):
    shared = reduce(and_, (support[i] for i in prefix))
    result = []
    for i, mask in enumerate(support):
        possible = mask & shared
        result.append(-2 if i in prefix else (possible & -possible).bit_length() - 1)
    return result


def selected_word(row, sites):
    labels = dict(zip(row["sites"], row["colours"][OLD:]))
    return row["colours"][:OLD] + "".join(labels[i] for i in sites)


def candidate(path, prefix, x, points, edges, anchor, drat, seconds):
    record = json.loads(decompress((path / "geometry.json.gz").read_bytes()))
    sites = [*prefix, x]
    assert record["sites"] == sites and record["scale"] == geometry["SCALE"]
    coords, links = geometry["induced_geometry"](sites, points, edges)
    assert record["points"] == list(map(list, coords)) and record["edges"] == list(map(list, links))
    ordinary = {}
    for k in (5, 6):
        cnf = path / f"ordinary-{k}.cnf"
        word = path / f"witness-{k}.txt"
        proof = cnf.with_suffix(".drat")
        if cnf.is_file():
            geometry["check_cnf"](cnf, len(coords) * k, geometry["colouring_rows"](len(coords), links, anchor, k))
        if word.is_file():
            assert cnf.is_file() and not proof.is_file()
            geometry["check_word"](word.read_text().strip(), len(coords), links, k)
            ordinary[str(k)] = "SAT_VERIFIED"
        if proof.is_file():
            assert cnf.is_file()
            ordinary[str(k)] = geometry["replay_drat"](cnf, drat, seconds)
    return {"site": x, "edges": len(links), "ordinary": ordinary,
            "chromatic_six": ordinary == {"5": "UNSAT_DRAT_VERIFIED", "6": "SAT_VERIFIED"}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--drat-trim", type=Path)
    parser.add_argument("--check-seconds", type=float, default=35)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    assert args.check_seconds > 0 and sys.flags.optimize == 0

    points, edges, contacts, near, anchor = geometry["recover_geometry"](args.source, args.inputs, 4)
    pool = json.loads(decompress((args.work / "pool-sites.json.gz").read_bytes()))
    assert pool == {"scale": geometry["SCALE"], "sites": list(map(list, points[OLD:])),
                    "geometry_sha256": geometry["geometry_digest"](points, edges)}
    bank = json.loads(decompress((args.work / "true-coloured-coverings.json.gz").read_bytes()))
    geometry["check_coverings"](bank, len(contacts), edges)
    initial = json.loads((args.work / "initial-bank.json").read_text())
    base = initial["cover_count"]
    assert 0 < base <= len(bank) and shortest["records_digest"](bank[:base]) == initial["records_sha256"]
    start = shortest["support_masks"](bank[:base], len(contacts))
    final = shortest["support_masks"](bank, len(contacts))
    result = {"site_count": len(contacts), "edges": len(edges), "initial_coverings": base,
              "checked_coverings": len(bank), "prefixes": {}}
    for folder in sorted(args.work.glob("prefix-*")):
        meta = json.loads((folder / "prefix.json").read_text())
        prefix = meta["sites"]
        assert len(geometry["checked_sites"](prefix, len(contacts))) == 4 and prefix == sorted(prefix)
        assert meta["coordinates"] == [pool["sites"][i] for i in prefix]
        first = coverage(prefix, start)
        last = coverage(prefix, final)
        holes = [i for i, witness in enumerate(first) if witness == -1]
        gaps = [i for i, witness in enumerate(last) if witness == -1]
        counts = {"old_four": sum(len(contacts[i]) == 4 for i in range(len(contacts)) if i not in prefix),
                  "old_at_least_five": sum(len(contacts[i]) >= 5 for i in range(len(contacts)) if i not in prefix),
                  "fifth_adjacent_to_prefix": sum(bool(near[i].intersection(prefix)) for i in range(len(contacts)) if i not in prefix)}
        expected = {"initial_witness": first, "final_witness": last, "fifth_position_counts": counts}
        saved = folder / "coverage.json.gz"
        if saved.is_file():
            assert json.loads(decompress(saved.read_bytes())) == expected
        report = {"sites": prefix, "fifth_positions": len(contacts) - 4, "fifth_position_counts": counts,
                  "initial_gaps": holes, "final_gaps": gaps, "all_planar_fifths_five": not gaps, "actual_graphs": {}}
        for path in sorted(folder.glob("candidate-*")):
            x = int(path.name.removeprefix("candidate-"))
            assert x in holes
            graph = candidate(path, prefix, x, points, edges, anchor, args.drat_trim, args.check_seconds)
            aux = json.loads((path / "result.json").read_text())
            if "restriction_index" in aux:
                i = aux["restriction_index"]
                assert type(i) is int and 0 <= i < len(bank)
                assert (path / "witness-5.txt").read_text().strip() == selected_word(bank[i], [*prefix, x])
            if "augmentation_index" in aux:
                i = aux["augmentation_index"]
                assert type(i) is int and base <= i < len(bank)
                assert (path / "witness-5.txt").read_text().strip() == selected_word(bank[i], [*prefix, x])
            report["actual_graphs"][str(x)] = graph
        result["prefixes"][folder.name] = report
    summary = json.dumps(result, sort_keys=True)
    if args.output:
        args.output.write_text(summary + "\n")
    print(summary)


if __name__ == "__main__":
    main()
