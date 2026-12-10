"""Remove only edges between added vertices and retain exact colouring certificates."""

import argparse
import gzip
import json
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace


HERE = Path(__file__).resolve().parent
dense = run_path(str(HERE/"search-dense-seed-attachments.py"))
OLD = dense["ROOT_ORDER"]


def relaxed_problem(full):
    retained = [pair for pair in full.edges if pair[0] < OLD]
    assert len(retained) == 26338 and len(full.edges) - len(retained) == 6888

    def check(word, k):
        full.geo.seed.check_colours(word, len(full.points), retained, colours=k)

    return SimpleNamespace(points=full.points, edges=retained, anchor=full.anchor, check=check)


def phase_words(full, relaxed, six):
    greedy = dense["greedy_new"]
    no_new_edges = [[] for _ in full.sites]
    starters = [greedy(no_new_edges, full.old_neighbours, list(map(int, row)), 5)
                for row in full.bank[:4]]
    merged = dense["from_six"](six, full.edges)
    if len({merged[i] for i in full.anchor}) == 3:
        starters.append(merged)
    best = min(starters, key=lambda row: dense["label_count"](row, relaxed.edges))
    return dense["normalize"](best, full.anchor, 5)


def check_proof(problem, output, args):
    rebuilt = output/"rebuilt-five.cnf"
    rows = dense["clauses"](len(problem.points), problem.edges, problem.anchor, 5)
    dense["dimacs"](rebuilt, 5*len(problem.points), rows)
    original = output/"ordinary-5.cnf"
    assert rebuilt.read_bytes() == original.read_bytes()
    assert args.drat_trim
    state = dense["check_drat"](args.drat_trim, rebuilt, output/"ordinary-5.drat", args.check_seconds)
    return state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--geometry", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--five-seconds", type=float, default=65)
    parser.add_argument("--try-full-seconds", type=float, default=20)
    parser.add_argument("--check-seconds", type=float, default=25)
    parser.add_argument("--chunk", type=int, default=7000)
    parser.add_argument("--solver", choices=("cadical195", "cadical300"), default="cadical300")
    parser.add_argument("--drat-trim", type=Path)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    assert min(args.five_seconds, args.check_seconds, args.chunk) > 0 and args.try_full_seconds >= 0
    full = dense["DenseExtension"](args.source, args.inputs, 5, 0)
    raw = gzip.decompress((args.geometry/"geometry.json.gz").read_bytes())
    assert raw == full.geometry_bytes()
    six = (args.geometry/"witness-6.txt").read_text().strip()
    full.check(six, 6)
    relaxed = relaxed_problem(full)
    output = args.work/"relaxed"
    output.mkdir(parents=True, exist_ok=True)
    result = {"vertices": len(full.points), "complete_edges": len(full.edges),
              "relaxed_edges": len(relaxed.edges), "six": "SAT_VERIFIED"}
    if args.replay:
        full_word = args.work/"full-five.txt"
        full_dir = args.work/"full"
        relaxed_word = output/"relaxed-five.txt"
        relaxed_proof = output/"ordinary-5.drat"
        if relaxed_word.is_file():
            relaxed.check(relaxed_word.read_text().strip(), 5)
            result["relaxed_five"] = "SAT_VERIFIED"
        if relaxed_proof.is_file():
            state = check_proof(relaxed, output, args)
            assert state == "UNSAT_DRAT_VERIFIED"
            result.update(relaxed_five=state, complete_five="UNSAT_BY_SUBGRAPH")
        if full_word.is_file():
            full.check(full_word.read_text().strip(), 5)
            result["complete_five"] = "SAT_VERIFIED"
        if (full_dir/"ordinary-5.drat").is_file():
            assert not full_word.is_file()
            state = check_proof(full, full_dir, args)
            assert state == "UNSAT_DRAT_VERIFIED"
            result["complete_five"] = state
    else:
        initial = phase_words(full, relaxed, list(map(int, six)))
        state, word = dense["solve"](relaxed, output, 5, args, initial)
        result["relaxed_five"] = state
        if state == "UNSAT_DRAT_VERIFIED":
            result["complete_five"] = "UNSAT_BY_SUBGRAPH"
        if word:
            (output/"relaxed-five.txt").write_text(word+"\n")
            clashes = [pair for pair in full.edges if word[pair[0]] == word[pair[1]]]
            assert all(a >= OLD for a, b in clashes)
            result["relaxed_witness_clashes_on_complete"] = len(clashes)
            (output/"missing-edge-clashes.json").write_text(json.dumps(clashes)+"\n")
            phase = min((list(map(int, word)), dense["greedy_new"](
                full.new_neighbours, full.old_neighbours, list(map(int, word[:OLD])), 5)),
                key=lambda row: dense["label_count"](row, full.edges))
            if not dense["label_count"](phase, full.edges):
                state, word = "SAT_VERIFIED", "".join(map(str, phase))
            elif args.try_full_seconds:
                destination = args.work/"full"
                destination.mkdir(exist_ok=True)
                args.five_seconds = args.try_full_seconds
                state, word = dense["solve"](full, destination, 5, args, phase)
            else:
                state, word = "PHASE_ONLY", None
            result["complete_five"] = state
            if word:
                full.check(word, 5)
                (args.work/"full-five.txt").write_text(word+"\n")
    name = "replay-result.json" if args.replay else "search-result.json"
    (args.work/name).write_text(json.dumps(result, sort_keys=True)+"\n")
    print(json.dumps(result, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
