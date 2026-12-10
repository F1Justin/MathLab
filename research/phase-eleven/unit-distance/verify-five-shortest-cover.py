"""Replay high-contact induced coverings and their shortest-gap projections."""

import argparse
from gzip import decompress
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
import sys


HERE = Path(__file__).resolve().parent
original = run_path(str(HERE / "verify-five-induced-cover.py"))
OLD = original["OLD"]


def records_digest(records):
    raw = json.dumps(records, separators=(",", ":"), sort_keys=True).encode()
    return sha256(raw).hexdigest()


def support_masks(bank, site_count):
    support = [0] * site_count
    for r, row in enumerate(bank):
        for i in row["sites"]:
            support[i] |= 1 << r
    return support


def project_support(support):
    """Choose an inclusion-minimal support contained in each site support."""
    minimal = []
    mapping = [None] * len(support)
    for i in sorted(range(len(support)), key=lambda j: (support[j].bit_count(), j)):
        contained = next((j for j in minimal if support[i] & support[j] == support[j]), None)
        if contained is None:
            contained = i
            minimal.append(i)
        mapping[i] = contained
    return mapping


def check_projection(mapping, support):
    assert isinstance(mapping, list) and len(mapping) == len(support)
    reps = sorted(set(mapping))
    assert all(type(i) is int and 0 <= i < len(support) and mapping[i] == i for i in reps)
    assert all(support[i] & support[j] == support[j] for i, j in enumerate(mapping))
    small_first = sorted(reps, key=lambda i: (support[i].bit_count(), i))
    for a, i in enumerate(small_first):
        assert all(support[i] & support[small_first[b]] != support[small_first[b]] for b in range(a))
    return reps


def at_most(order, bound):
    if order <= bound:
        return []
    rows = original["exactly_count"](order, bound)
    assert len(rows[-2]) == len(rows[-1]) == 1 and rows[-2][0] > 0 > rows[-1][0]
    return [*rows[:-2], rows[-1]]


def selection_rows(reps, support, count, bound):
    rows = at_most(len(reps), bound)
    rows.extend([j + 1 for j, site in enumerate(reps) if not support[site] & (1 << model)]
                for model in range(count))
    variables = max((abs(x) for row in rows for x in row), default=len(reps))
    return max(len(reps), variables), rows


def uncovered_pair(reps, support):
    assert all(support[i] for i in reps)
    for position, i in enumerate(reps):
        for j in reps[:position]:
            if not support[i] & support[j]:
                return [j, i]
    return None


def is_uncovered(sites, support, count):
    shared = (1 << count) - 1
    for i in sites:
        shared &= support[i]
    return shared == 0


def replay_candidate(folder, sites, points, edges, anchor, checker, seconds):
    graph = json.loads(decompress((folder / "geometry.json.gz").read_bytes()))
    assert graph["sites"] == sites and graph["scale"] == original["SCALE"]
    coordinates, links = original["induced_geometry"](sites, points, edges)
    assert graph["points"] == list(map(list, coordinates)) and graph["edges"] == list(map(list, links))
    ordinary = {}
    for k in (5, 6):
        path = folder / f"ordinary-{k}.cnf"
        if path.exists():
            original["check_cnf"](path, k * len(coordinates), original["colouring_rows"](len(coordinates), links, anchor, k))
        witness = folder / f"witness-{k}.txt"
        proof = path.with_suffix(".drat")
        if witness.exists():
            assert path.exists() and not proof.exists()
            original["check_word"](witness.read_text().strip(), len(coordinates), links, k)
            ordinary[str(k)] = "SAT_VERIFIED"
        if proof.exists():
            assert path.exists()
            ordinary[str(k)] = original["replay_drat"](path, checker, seconds)
    assert ordinary.get("6") != "UNSAT_DRAT_VERIFIED"
    assert not (len(sites) < 5 and ordinary.get("5") == "UNSAT_DRAT_VERIFIED")
    return {"sites": sites, "order": len(coordinates), "edges": len(links), "ordinary": ordinary,
            "chromatic_six": ordinary == {"5": "UNSAT_DRAT_VERIFIED", "6": "SAT_VERIFIED"}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--drat-trim", type=Path)
    parser.add_argument("--check-seconds", type=float, default=45)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    assert args.check_seconds > 0 and sys.flags.optimize == 0

    points, edges, contacts, _, anchor = original["recover_geometry"](args.source, args.inputs, 4)
    pool = json.loads(decompress((args.work / "pool-sites.json.gz").read_bytes()))
    assert pool == {"scale": original["SCALE"], "sites": list(map(list, points[OLD:])),
                    "geometry_sha256": original["geometry_digest"](points, edges)}
    bank = json.loads(decompress((args.work / "true-coloured-coverings.json.gz").read_bytes()))
    omitted = original["check_coverings"](bank, len(contacts), edges)
    initial = json.loads((args.work / "initial-bank.json").read_text())
    count_before = initial["cover_count"]
    assert 0 < count_before <= len(bank) and records_digest(bank[:count_before]) == initial["records_sha256"]
    candidates = {}
    verdicts = {}
    maximum_bound = 0
    for query in sorted(args.work.glob("query-*")):
        identity = query.name.removeprefix("query-")
        input_path = query / "selector-input.json.gz"
        if not input_path.is_file():
            verdicts[identity] = {"selection": "INCOMPLETE_ARCHIVE"}
            continue
        saved = json.loads(decompress(input_path.read_bytes()))
        count, bound = saved["cover_count"], saved["bound"]
        assert count_before == count <= len(bank) and 2 <= bound <= 5
        support = support_masks(bank[:count], len(contacts))
        reps = check_projection(saved["represented_by"], support)
        assert saved["representatives"] == reps
        order, rows = selection_rows(reps, support, count, bound)
        cnf = query / "selector.cnf"
        if cnf.is_file():
            original["check_cnf"](cnf, order, rows)
        answer = query / "selector-answer.json"
        if not answer.is_file():
            verdicts[identity] = {"bound": bound, "selection": "INCOMPLETE_ARCHIVE"}
            continue
        assert cnf.is_file()
        verdict = json.loads(answer.read_text())
        kind = verdict["kind"]
        record = {"bound": bound, "cover_count": count, "representatives": len(reps), "selection": kind}
        if kind == "PAIR_CLOSED":
            assert bound == 2 and uncovered_pair(reps, support) is None
            record["selection"] = "PAIR_CLOSED_VERIFIED"
            maximum_bound = max(maximum_bound, bound)
        if kind == "SELECTOR_UNSAT":
            proof = cnf.with_suffix(".drat")
            record["selection"] = (original["replay_drat"](cnf, args.drat_trim, args.check_seconds)
                                   if proof.exists() else "SELECTOR_UNSAT_UNVERIFIED")
            if record["selection"] == "UNSAT_DRAT_VERIFIED":
                maximum_bound = max(maximum_bound, bound)
        if kind == "CANDIDATE":
            sites = verdict["sites"]
            selected = original["checked_sites"](sites, len(contacts))
            assert 0 < len(selected) <= bound and selected <= set(reps)
            assert is_uncovered(sites, support, count)
            folder = args.work / f"candidate-{identity}"
            if (folder / "geometry.json.gz").is_file():
                candidates[identity] = replay_candidate(folder, sites, points, edges, anchor,
                                                        args.drat_trim, args.check_seconds)
            augmentation = folder / "augmentation.json"
            if augmentation.is_file():
                item = json.loads(augmentation.read_text())
                assert item["covering_index"] == count < len(bank)
                row = bank[count]
                labels = dict(zip(row["sites"], row["colours"][OLD:]))
                assert item["vertices"] == OLD + len(labels)
                assert candidates[identity]["ordinary"].get("5") == "SAT_VERIFIED"
                word = (folder / "witness-5.txt").read_text().strip()
                assert word == row["colours"][:OLD] + "".join(labels[i] for i in sites)
                candidates[identity]["augmented_covering_index"] = count
                count_before += 1
        assert kind in {"PAIR_CLOSED", "SELECTOR_UNSAT", "SELECTOR_UNKNOWN", "CANDIDATE"}
        verdicts[identity] = record
    assert count_before == len(bank) or (count_before + 1 == len(bank) and
          not (args.work / "shortest-cover-result.json").exists())
    result = {"site_count": len(contacts), "edges": len(edges), "checked_coverings": len(bank),
              "whole_pool_five": [] in omitted, "checked_through_size": maximum_bound,
              "queries": verdicts, "candidates": candidates}
    result["five_point_closure"] = result["whole_pool_five"] or maximum_bound == 5
    summary = json.dumps(result, sort_keys=True)
    if args.output:
        args.output.write_text(summary + "\n")
    print(summary)


if __name__ == "__main__":
    main()
