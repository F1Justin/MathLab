"""Replay genuine five-point tests selected as minimal gaps of an induced-colour bank."""

import argparse
from gzip import decompress
import json
from pathlib import Path
from runpy import run_path
import sys


HERE = Path(__file__).resolve().parent
geometry = run_path(str(HERE / "verify-five-induced-cover.py"))
shortest = run_path(str(HERE / "verify-five-shortest-cover.py"))
OLD = geometry["OLD"]


def reduced_columns(omitted):
    masks = [sum(1 << (i - 1) for i in row) for row in omitted]
    survivors = []
    for j in sorted(range(len(masks)), key=lambda j: (len(omitted[j]), j)):
        if all(masks[j] & masks[i] != masks[i] for i in survivors):
            survivors.append(j)
    return sorted(survivors)


def gate_at_most_one(row, gate, variables):
    if len(row) < 2:
        return variables, []
    chain = list(range(variables + 1, variables + len(row)))
    clauses = [[-gate, -row[0], chain[0]]]
    for j in range(1, len(row) - 1):
        clauses.extend(([-gate, -row[j], chain[j]], [-gate, -chain[j - 1], chain[j]],
                        [-gate, -row[j], -chain[j - 1]]))
    clauses.append([-gate, -row[-1], -chain[-1]])
    return chain[-1], clauses


def selector(contacts, near, omitted, survivors):
    base = geometry["selector_structure"](contacts, near)
    top = max((abs(x) for clause in base for x in clause), default=len(contacts))
    gates = list(range(top + 1, top + 1 + len(survivors)))
    variables = top + len(gates)
    by_site = [[] for _ in contacts]
    rows = list(base)
    for gate, r in zip(gates, survivors):
        blockers = omitted[r]
        rows.append(blockers)
        variables, clauses = gate_at_most_one(blockers, gate, variables)
        rows.extend(clauses)
        for i in blockers:
            by_site[i - 1].append(gate)
    rows.extend([-i - 1, *row] for i, row in enumerate(by_site))
    return variables, rows


def private_witnesses(sites, contacts, near, omitted):
    chosen = geometry["checked_sites"](sites, len(contacts))
    assert len(chosen) == 5 and sites == sorted(chosen)
    assert all(len(contacts[i]) + len(near[i] & chosen) >= 5 for i in chosen)
    private = {}
    for r, row in enumerate(omitted):
        hits = [i for i in sites if i + 1 in row]
        assert hits
        if len(hits) == 1 and hits[0] not in private:
            private[hits[0]] = r
    assert set(private) == chosen
    return [private[i] for i in sites]


def strength(positions, support, omitted):
    chosen = set(positions)
    complement = {i + 1 for i in range(len(support)) if i not in chosen}
    dominates = sum(complement <= set(row) for row in omitted)
    rarity = sum(10_000 // (1 + support[i].bit_count()) for i in chosen)
    return [dominates, len(chosen), rarity]


def replay_augmentation(folder, sites, edges, bank, support, omitted, count):
    trials = json.loads(decompress((folder / "greedy-trials.json.gz").read_bytes()))
    assert trials and len({row["seed"] for row in trials}) == len(trials)
    all_words = [{"sites": row["sites"], "colours": row["colours"]} for row in trials]
    base = (folder / "witness-5.txt").read_text().strip()
    for item, row in zip(trials, all_words):
        selected = geometry["checked_sites"](row["sites"], len(support))
        labels = list(row["colours"][:OLD]) + [None] * len(support)
        assert len(row["colours"]) == OLD + len(selected) and set(row["colours"]) <= set("01234")
        for i, colour in zip(row["sites"], row["colours"][OLD:]):
            labels[OLD + i] = colour
        assert all(labels[a] is None or labels[a] != labels[b] for a, b in edges)
        assert base == row["colours"][:OLD] + "".join(labels[OLD + i] for i in sites)
        assert item["strength"] == strength(row["sites"], support, omitted)
    winner = max(range(len(trials)), key=lambda i: (trials[i]["strength"], -trials[i]["seed"]))
    assert bank[count] == all_words[winner]
    return {"covering_index": count, "vertices": OLD + trials[winner]["strength"][1],
            "subsumed_columns": trials[winner]["strength"][0], "trials": len(trials)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--drat-trim", type=Path)
    parser.add_argument("--check-seconds", type=float, default=40)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    assert args.check_seconds > 0 and sys.flags.optimize == 0

    points, edges, contacts, near, anchor = geometry["recover_geometry"](args.source, args.inputs, 4)
    pool = json.loads(decompress((args.work / "pool-sites.json.gz").read_bytes()))
    assert pool == {"scale": geometry["SCALE"], "sites": list(map(list, points[OLD:])),
                    "geometry_sha256": geometry["geometry_digest"](points, edges)}
    bank = json.loads(decompress((args.work / "true-coloured-coverings.json.gz").read_bytes()))
    omitted = geometry["check_coverings"](bank, len(contacts), edges)
    initial = json.loads((args.work / "initial-bank.json").read_text())
    count = initial["cover_count"]
    assert 0 < count <= len(bank) and shortest["records_digest"](bank[:count]) == initial["records_sha256"]
    report = {"site_count": len(contacts), "edges": len(edges), "checked_coverings": len(bank),
              "whole_pool_five": [] in omitted, "minimal_five_selector_closed": False, "queries": {}}
    for query in sorted(args.work.glob("query-*")):
        identity = query.name.removeprefix("query-")
        input_path = query / "selector-input.json"
        if not input_path.is_file():
            report["queries"][identity] = {"selection": "INCOMPLETE_ARCHIVE"}
            continue
        state = json.loads(input_path.read_text())
        assert state == {"cover_count": count, "rows": reduced_columns(omitted[:count])}
        variables, rows = selector(contacts, near, omitted[:count], state["rows"])
        cnf = query / "selector.cnf"
        if cnf.is_file():
            geometry["check_cnf"](cnf, variables, rows)
        answer = query / "selector-answer.json"
        if not answer.is_file():
            report["queries"][identity] = {"selection": "INCOMPLETE_ARCHIVE"}
            continue
        assert cnf.is_file()
        verdict = json.loads(answer.read_text())
        kind = verdict["kind"]
        record = {"cover_count": count, "used_columns": len(state["rows"]), "selection": kind}
        if kind == "SELECTOR_UNSAT":
            proof = cnf.with_suffix(".drat")
            record["selection"] = (geometry["replay_drat"](cnf, args.drat_trim, args.check_seconds)
                                   if proof.is_file() else "SELECTOR_UNSAT_UNVERIFIED")
            report["minimal_five_selector_closed"] = record["selection"] == "UNSAT_DRAT_VERIFIED"
        if kind == "CANDIDATE":
            sites = verdict["sites"]
            assert verdict["private_witnesses"] == private_witnesses(sites, contacts, near, omitted[:count])
            record["sites"] = sites
            record["private_witnesses"] = verdict["private_witnesses"]
            folder = args.work / f"candidate-{identity}"
            if (folder / "geometry.json.gz").is_file():
                record["ordinary_graph"] = geometry["replay_candidate"](
                    folder, points, edges, contacts, near, anchor, args.drat_trim, args.check_seconds)
            if (folder / "greedy-trials.json.gz").is_file() and count < len(bank):
                assert record["ordinary_graph"]["ordinary"].get("5") == "SAT_VERIFIED"
                support = shortest["support_masks"](bank[:count], len(contacts))
                record["augmentation"] = replay_augmentation(folder, sites, edges, bank, support,
                                                               omitted[:count], count)
                count += 1
        assert kind in {"CANDIDATE", "SELECTOR_UNKNOWN", "SELECTOR_UNSAT"}
        report["queries"][identity] = record
    assert count == len(bank)
    summary = json.dumps(report, sort_keys=True)
    if args.output:
        args.output.write_text(summary + "\n")
    print(summary)


if __name__ == "__main__":
    main()
