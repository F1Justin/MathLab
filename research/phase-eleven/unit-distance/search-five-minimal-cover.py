"""Select actual five-point gaps whose one-point deletions already have witnesses."""

import argparse
from collections import Counter
import json
from pathlib import Path
from runpy import run_path
from time import monotonic


HERE = Path(__file__).resolve().parent
shortest = run_path(str(HERE / "search-five-shortest-cover.py"))
pilot, core = shortest["pilot"], shortest["core"]
proof = run_path(str(HERE / "verify-five-minimal-cover.py"))


def choose(work, cover, options, solver_type, deadline):
    count = len(cover.witnesses)
    omitted = [pilot["column_clause"](column) for column in cover.columns]
    assert list(cover.columns.values()) == list(range(count))
    rows = proof["reduced_columns"](omitted)
    pilot["write_result"](work / "selector-input.json", {"cover_count": count, "rows": rows})
    variables, clauses = proof["selector"](cover.full.old_neighbours, cover.near, omitted, rows)
    cnf = work / "selector.cnf"
    shortest["write_cnf"](cnf, variables, clauses)
    shortest["emit"]({"selector_clauses": len(clauses), "selector_variables": variables, "used_columns": len(rows)})
    with solver_type(name=options.solver, bootstrap_with=clauses) as solver:
        status = core["decide"](solver, [], min(deadline, monotonic() + options.select_seconds), options.chunk)
        stats = solver.accum_stats()
        if status is True:
            sites = sorted(i - 1 for i in solver.get_model() if 0 < i <= len(cover.support))
            corroboration = proof["private_witnesses"](sites, cover.full.old_neighbours, cover.near, omitted)
            return {"kind": "CANDIDATE", "sites": sites, "private_witnesses": corroboration, "stats": stats}
    if status is None:
        return {"kind": "SELECTOR_UNKNOWN", "stats": stats}
    done = (core["prove"](cnf, clauses, options, solver_type)
            if deadline - monotonic() >= options.proof_seconds else "UNSAT_AWAITING_DRAT")
    return {"kind": "SELECTOR_UNSAT", "proof_status": done, "stats": stats}


def augment(options, cover, attempt, sites, word):
    omitted = [pilot["column_clause"](column) for column in cover.columns]
    trials = []
    for j in range(options.greedy_trials):
        seed = 226 + (attempt - 1) * options.greedy_trials + j
        points, colours, _ = pilot["partial"]["saturation"](cover.full, sites, list(map(int, word)), seed)
        trials.append({"seed": seed, "sites": points, "colours": "".join(map(str, colours)),
                       "strength": proof["strength"](points, cover.support, omitted)})
    winner = max(trials, key=lambda row: (row["strength"], -row["seed"]))
    folder = options.work / f"candidate-{attempt:03d}"
    shortest["archive_json"](folder / "greedy-trials.json.gz", trials)
    count = len(cover.witnesses)
    remaining = cover.extend(sites, list(map(int, word)), winner["seed"])
    assert cover.columns[remaining] == count and len(cover.witnesses) == count + 1
    assert cover.witnesses[-1] == {"sites": winner["sites"], "colours": winner["colours"]}
    cover.save(options.work)
    return remaining, winner["strength"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--initial-bank", type=Path, required=True)
    parser.add_argument("--attempts", type=int, default=8)
    parser.add_argument("--greedy-trials", type=int, default=6)
    parser.add_argument("--seconds", type=float, default=100)
    parser.add_argument("--select-seconds", type=float, default=20)
    parser.add_argument("--five-seconds", type=float, default=9)
    parser.add_argument("--six-seconds", type=float, default=14)
    parser.add_argument("--proof-seconds", type=float, default=16)
    parser.add_argument("--check-seconds", type=float, default=18)
    parser.add_argument("--chunk", type=int, default=7000)
    parser.add_argument("--solver", choices=("cadical195", "cadical300"), default="cadical300")
    parser.add_argument("--drat-trim", type=Path)
    args = parser.parse_args()
    assert min(args.attempts, args.greedy_trials, args.seconds, args.select_seconds, args.five_seconds,
               args.six_seconds, args.proof_seconds, args.check_seconds, args.chunk) > 0
    args.work.mkdir(parents=True, exist_ok=True)
    assert not any(args.work.iterdir())
    from pysat.solvers import Solver

    full, cover = shortest["open_cover"](args)
    deadline = monotonic() + args.seconds
    trials = Counter()
    status = "QUERY_LIMIT"
    for attempt in range(1, args.attempts + 1):
        if 0 in cover.columns:
            status = "WHOLE_POOL_SAT_VERIFIED"
            break
        if monotonic() >= deadline:
            status = "TIME_LIMIT"
            break
        query = args.work / f"query-{attempt:03d}"
        query.mkdir()
        answer = choose(query, cover, args, Solver, deadline)
        pilot["write_result"](query / "selector-answer.json", answer)
        shortest["emit"]({"query": attempt, **answer})
        if answer["kind"] != "CANDIDATE":
            status = answer["proof_status"] if answer["kind"] == "SELECTOR_UNSAT" else answer["kind"]
            break
        sites = answer["sites"]
        orders = sorted(range(len(cover.witnesses)), key=lambda j: (-sum(bool(cover.support[i] & (1 << j)) for i in sites), j))
        full.bank = [cover.witnesses[j]["colours"][:pilot["OLD"]] for j in orders[:12]]
        result, word = pilot["candidate_five"](args, full, sites, attempt)
        trials[result["ordinary_five"]] += 1
        shortest["emit"]({"query": attempt, **result})
        if not word:
            status = ("CANDIDATE_CHROMATIC_SIX_VERIFIED" if result.get("ordinary_six") == "SAT_VERIFIED"
                      else "CANDIDATE_FIVE_" + result["ordinary_five"])
            break
        remaining, strength = augment(args, cover, attempt, sites, word)
        shortest["emit"]({"query": attempt, "cover_count": len(cover.witnesses), "strongest_greedy": strength})
        if not remaining:
            status = "WHOLE_POOL_SAT_VERIFIED"
            break
    summary = {"status": status, "coverings": len(cover.witnesses), "actual_tests": dict(trials),
               "queries": len(list(args.work.glob("query-*")))}
    pilot["write_result"](args.work / "minimal-cover-result.json", summary)
    shortest["emit"](summary)


if __name__ == "__main__":
    main()
