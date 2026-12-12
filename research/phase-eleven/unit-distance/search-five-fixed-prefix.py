"""Close all fifth-site extensions of fixed high-contact quadruples."""

import argparse
from gzip import decompress
import json
from pathlib import Path
from runpy import run_path
from time import monotonic


HERE = Path(__file__).resolve().parent
shortest = run_path(str(HERE / "search-five-shortest-cover.py"))
pilot = shortest["pilot"]
proof = run_path(str(HERE / "verify-five-fixed-prefix.py"))
OLD = proof["OLD"]


def merge_bank(folder):
    rows = json.loads(decompress((folder / "true-coloured-coverings.json.gz").read_bytes()))
    for path in sorted(folder.glob("candidate-*/greedy-trials.json.gz")):
        for trial in json.loads(decompress(path.read_bytes())):
            rows.append({"sites": trial["sites"], "colours": trial["colours"]})
    by_sites = {}
    for row in rows:
        key = tuple(sorted(row["sites"]))
        by_sites.setdefault(key, row)
    return list(by_sites.values())


def phase(cover, prefix, current, links):
    neighbors = [a for a, b in links if b == OLD + 4]
    base = collect_prefix_words(cover.witnesses, prefix, current)
    _, prior, color = min((sum(word[i] == c for i in neighbors), word, c)
                          for word in base for c in "01234")
    return list(map(int, prior + color))


def collect_prefix_words(bank, prefix, current):
    return [proof["selected_word"](word, prefix) for j, word in enumerate(bank) if current & (1 << j)]


def add_cover(cover, sites, word, gaps, seed, trials):
    ranked = []
    for j in range(trials):
        positions, _, _ = pilot["partial"]["saturation"](cover.full, sites, list(map(int, word)), seed + j)
        ranked.append((len(gaps.intersection(positions)), len(positions), -j))
    _, _, negative = max(ranked)
    count = len(cover.witnesses)
    missing = cover.extend(sites, list(map(int, word)), seed - negative)
    assert cover.columns[missing] == count
    return count


def test_site(args, cover, prefix, x, folder, qid):
    full = cover.full
    sites = [*prefix, x]
    _, points, links, _ = pilot["active"]["reconstruct"](full, sites)
    problem = pilot["active"]["problem"](full, points, links)
    shortest["archive_json"](folder / "geometry.json.gz", {"scale": 343, "sites": sites, "points": points, "edges": links})
    here = proof["coverage"](prefix, cover.support)
    known = here[x]
    if known >= 0:
        word = proof["selected_word"](cover.witnesses[known], sites)
        problem.check(word, 5)
        rows = proof["geometry"]["colouring_rows"](len(points), links, full.anchor, 5)
        shortest["write_cnf"](folder / "ordinary-5.cnf", len(points) * 5, rows)
        note = {"ordinary_five": "SAT_VERIFIED", "restriction_index": known}
    else:
        shared = (1 << len(cover.witnesses)) - 1
        for i in prefix:
            shared &= cover.support[i]
        assert shared
        first = phase(cover, prefix, shared, links)
        first = pilot["dense"]["normalize"](first, full.anchor, 5)
        status, word = pilot["dense"]["solve"](problem, folder, 5, args, first)
        note = {"ordinary_five": status}
        if word:
            absent = {i for i, value in enumerate(here) if value == -1}
            note["augmentation_index"] = add_cover(cover, sites, word, absent, 190 + qid * 8, args.greedy_trials)
            cover.save(args.work)
        if status == "UNSAT_DRAT_VERIFIED":
            prior = collect_prefix_words(cover.witnesses, prefix, shared)[0]
            six = prior + "5"
            problem.check(six, 6)
            rows = proof["geometry"]["colouring_rows"](len(points), links, full.anchor, 6)
            shortest["write_cnf"](folder / "ordinary-6.cnf", len(points) * 6, rows)
            (folder / "witness-6.txt").write_text(six + "\n")
            note["ordinary_six"] = "SAT_VERIFIED"
    if word:
        (folder / "witness-5.txt").write_text(word + "\n")
    pilot["write_result"](folder / "result.json", note)
    return note


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--minimal-work", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--prefix", action="append", required=True)
    parser.add_argument("--seconds", type=float, default=105)
    parser.add_argument("--greedy-trials", type=int, default=3)
    parser.add_argument("--five-seconds", type=float, default=6)
    parser.add_argument("--check-seconds", type=float, default=20)
    parser.add_argument("--chunk", type=int, default=7000)
    parser.add_argument("--solver", choices=("cadical195", "cadical300"), default="cadical300")
    parser.add_argument("--drat-trim", type=Path)
    args = parser.parse_args()
    assert min(args.seconds, args.greedy_trials, args.five_seconds, args.check_seconds, args.chunk) > 0
    prefixes = [list(map(int, raw.split(","))) for raw in args.prefix]
    assert all(len(row) == 4 and row == sorted(set(row)) for row in prefixes)
    args.work.mkdir(parents=True, exist_ok=True)
    assert not any(args.work.iterdir())
    args.initial_bank = args.work / "initial-merged-coverings.json.gz"
    shortest["archive_json"](args.initial_bank, merge_bank(args.minimal_work))
    full, cover = shortest["open_cover"](args)
    start = list(cover.support)
    cases = []
    for number, prefix in enumerate(prefixes, 1):
        folder = args.work / f"prefix-{number:03d}"
        folder.mkdir()
        pilot["write_result"](folder / "prefix.json", {"sites": prefix, "coordinates": [full.points[OLD + i] for i in prefix]})
        first = proof["coverage"](prefix, start)
        holes = [i for i, witness in enumerate(first) if witness == -1]
        shortest["emit"]({"prefix": prefix, "initial_gaps": holes})
        cases.append((prefix, folder, first, holes))

    deadline = monotonic() + args.seconds
    qid = 0
    complete = None
    for prefix, folder, _, holes in cases:
        for x in holes:
            if monotonic() >= deadline:
                complete = "TIME_LIMIT"
                break
            qid += 1
            candidate = folder / f"candidate-{x:05d}"
            candidate.mkdir()
            answer = test_site(args, cover, prefix, x, candidate, qid)
            shortest["emit"]({"prefix": prefix, "site": x, **answer})
            if answer.get("ordinary_six") == "SAT_VERIFIED":
                complete = "CANDIDATE_CHROMATIC_SIX_VERIFIED"
                break
        if complete is not None:
            break

    reports = {}
    for prefix, folder, first, holes in cases:
        last = proof["coverage"](prefix, cover.support)
        counts = {"old_four": sum(len(row) == 4 for i, row in enumerate(full.old_neighbours) if i not in prefix),
                  "old_at_least_five": sum(len(row) >= 5 for i, row in enumerate(full.old_neighbours) if i not in prefix),
                  "fifth_adjacent_to_prefix": sum(bool(set(row).intersection(prefix)) for i, row in enumerate(full.new_neighbours) if i not in prefix)}
        shortest["archive_json"](folder / "coverage.json.gz", {"initial_witness": first, "final_witness": last,
                                 "fifth_position_counts": counts})
        reports[folder.name] = {"sites": prefix, "initial_gaps": holes,
                                "final_gaps": [i for i, witness in enumerate(last) if witness == -1],
                                "fifth_position_counts": counts}
    outcome = complete or ("ALL_PREFIXES_CLOSED" if all(not row["final_gaps"] for row in reports.values()) else "GAPS_REMAIN")
    summary = {"status": outcome, "prefixes": reports, "coverings": len(cover.witnesses), "actual_tests": qid}
    pilot["write_result"](args.work / "fixed-prefix-result.json", summary)
    shortest["emit"](summary)


if __name__ == "__main__":
    main()
