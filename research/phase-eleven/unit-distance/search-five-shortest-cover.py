"""Search successively for uncovered sets of at most two, three, four and five sites."""

import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
from time import monotonic


HERE = Path(__file__).resolve().parent
pilot = run_path(str(HERE / "search-five-induced-cover.py"))
replay = run_path(str(HERE / "verify-five-shortest-cover.py"))
core = run_path(str(HERE / "grow-independent-cegis.py"))


def archive_json(path, value):
    raw = json.dumps(value, separators=(",", ":"), sort_keys=True).encode()
    pilot["atomic_write"](path, gzip.compress(raw, mtime=0))


def emit(value):
    print(json.dumps(value, sort_keys=True), flush=True)


def greedy_group(reps, support, bound):
    ordered = sorted(reps, key=lambda i: (support[i].bit_count(), i))
    for first in ordered[:12]:
        selected = {first}
        shared = support[first]
        while shared and len(selected) < bound and len(selected) < len(reps):
            nxt = min((i for i in ordered if i not in selected),
                      key=lambda i: ((shared & support[i]).bit_count(), i))
            selected.add(nxt)
            shared &= support[nxt]
        if not shared:
            return sorted(selected)
    return None


def write_cnf(path, variables, rows):
    raw = f"p cnf {variables} {len(rows)}\n" + "".join(" ".join(map(str, (*row, 0))) + "\n" for row in rows)
    pilot["atomic_write"](path, raw.encode())


def choose(solver_type, path, cover, bound, options, deadline):
    support = cover.support
    count = len(cover.witnesses)
    mapping = replay["project_support"](support)
    reps = sorted(set(mapping))
    archive_json(path / "selector-input.json.gz", {"bound": bound, "cover_count": count,
                 "represented_by": mapping, "representatives": reps})
    variables, rows = replay["selection_rows"](reps, support, count, bound)
    cnf = path / "selector.cnf"
    write_cnf(cnf, variables, rows)

    if bound == 2:
        sites = replay["uncovered_pair"](reps, support)
        if sites is None:
            return {"kind": "PAIR_CLOSED", "method": "exact_pair_scan"}
        return {"kind": "CANDIDATE", "method": "exact_pair_scan", "sites": sites}

    sites = greedy_group(reps, support, bound)
    if sites is not None:
        return {"kind": "CANDIDATE", "method": "low_support", "sites": sites}
    with solver_type(name=options.solver, bootstrap_with=rows) as solver:
        status = core["decide"](solver, [], min(deadline, monotonic() + options.select_seconds), options.chunk)
        if status is True:
            sites = sorted(reps[x - 1] for x in solver.get_model() if 0 < x <= len(reps))
            assert 0 < len(sites) <= bound and replay["is_uncovered"](sites, support, count)
            return {"kind": "CANDIDATE", "method": "static_selector", "sites": sites}
    if status is None:
        return {"kind": "SELECTOR_UNKNOWN", "method": "static_selector"}
    proof = (core["prove"](cnf, rows, options, solver_type)
             if deadline - monotonic() >= options.proof_seconds else "UNSAT_AWAITING_DRAT")
    return {"kind": "SELECTOR_UNSAT", "method": "static_selector", "proof_status": proof}


def open_cover(options):
    full = pilot["dense"]["DenseExtension"](options.source, options.inputs, 4, 0)
    cover = pilot["Coverage"](full)
    raw = options.initial_bank.read_bytes()
    cover.witnesses = json.loads(gzip.decompress(raw))
    check = pilot["verify"]
    omitted = check["check_coverings"](cover.witnesses, len(full.sites), full.edges)
    cover.columns = {sum(1 << (i - 1) for i in row): j for j, row in enumerate(omitted)}
    cover.support = replay["support_masks"](cover.witnesses, len(full.sites))
    assert all(cover.support)
    cover.save(options.work)
    archive_json(options.work / "pool-sites.json.gz", {"scale": check["SCALE"], "sites": full.points[check["OLD"]:],
                 "geometry_sha256": check["geometry_digest"](full.points, full.edges)})
    pilot["write_result"](options.work / "initial-bank.json", {"cover_count": len(cover.witnesses),
                          "sha256": sha256(raw).hexdigest(),
                          "records_sha256": replay["records_digest"](cover.witnesses)})
    return full, cover


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--initial-bank", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--stages", type=int, choices=(2, 3, 4, 5), nargs="+", default=(2, 3, 4, 5))
    parser.add_argument("--attempts-per-stage", type=int, default=6)
    parser.add_argument("--seconds", type=float, default=105)
    parser.add_argument("--stage-seconds", type=float, default=30)
    parser.add_argument("--select-seconds", type=float, default=7)
    parser.add_argument("--five-seconds", type=float, default=7)
    parser.add_argument("--six-seconds", type=float, default=14)
    parser.add_argument("--proof-seconds", type=float, default=16)
    parser.add_argument("--check-seconds", type=float, default=18)
    parser.add_argument("--chunk", type=int, default=7000)
    parser.add_argument("--solver", choices=("cadical195", "cadical300"), default="cadical300")
    parser.add_argument("--drat-trim", type=Path)
    args = parser.parse_args()
    assert list(args.stages) == sorted(set(args.stages))
    assert min(args.attempts_per_stage, args.seconds, args.stage_seconds, args.select_seconds,
               args.five_seconds, args.six_seconds, args.proof_seconds, args.check_seconds, args.chunk) > 0
    args.work.mkdir(parents=True, exist_ok=True)
    assert not any(args.work.iterdir())
    from pysat.solvers import Solver

    full, cover = open_cover(args)
    global_deadline = monotonic() + args.seconds
    stages = {}
    attempts = Counter()
    query_count = 0
    complete = None
    for bound in args.stages:
        deadline = min(global_deadline, monotonic() + args.stage_seconds)
        stage = "QUERY_LIMIT"
        for _ in range(args.attempts_per_stage):
            if 0 in cover.columns:
                stage = complete = "WHOLE_POOL_SAT_VERIFIED"
                break
            if monotonic() >= deadline:
                stage = "TIME_LIMIT"
                break
            query_count += 1
            query = args.work / f"query-{query_count:03d}"
            query.mkdir()
            answer = choose(Solver, query, cover, bound, args, deadline)
            pilot["write_result"](query / "selector-answer.json", answer)
            emit({"bound": bound, "query": query_count, **answer})
            stage = answer.get("proof_status", answer["kind"])
            if answer["kind"] != "CANDIDATE":
                if bound == 5 and stage == "UNSAT_DRAT_VERIFIED":
                    complete = "FIVE_POINT_CLOSURE_PROVED"
                break
            sites = answer["sites"]
            initial_count = len(cover.witnesses)
            starts = sorted(range(initial_count), key=lambda j: (-sum(bool(cover.support[i] & (1 << j)) for i in sites), j))
            full.bank = [cover.witnesses[j]["colours"][:pilot["OLD"]] for j in starts[:12]]
            result, word = pilot["candidate_five"](args, full, sites, query_count)
            attempts[result["ordinary_five"]] += 1
            emit({"bound": bound, "query": query_count, **result})
            if not word:
                stage = "CANDIDATE_FIVE_" + result["ordinary_five"]
                if result.get("ordinary_six") == "SAT_VERIFIED":
                    stage = complete = "CANDIDATE_CHROMATIC_SIX_VERIFIED"
                break
            omitted = cover.extend(sites, list(map(int, word)), 226 + query_count)
            assert omitted & sum(1 << i for i in sites) == 0
            assert cover.columns[omitted] == initial_count
            cover.save(args.work)
            pilot["write_result"](args.work / f"candidate-{query_count:03d}" / "augmentation.json",
                                  {"covering_index": initial_count, "vertices": pilot["OLD"] + len(cover.witnesses[-1]["sites"])})
            stage = "QUERY_LIMIT"
            if not omitted:
                stage = complete = "WHOLE_POOL_SAT_VERIFIED"
                break
        stages[str(bound)] = stage
        if complete is not None or monotonic() >= global_deadline:
            break
    result = {"stages": stages, "status": complete or "BOUNDED_SEARCH_FINISHED", "queries": query_count,
              "coverings": len(cover.witnesses), "actual_tests": dict(attempts)}
    pilot["write_result"](args.work / "shortest-cover-result.json", result)
    emit(result)


if __name__ == "__main__":
    main()
