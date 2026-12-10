"""Rebuild and replay five-point induced-cover certificates without a SAT solver."""

import argparse
from collections import Counter
from hashlib import sha256
import gzip
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path
import subprocess
import sys


OLD = 1693
SCALE = 343
PLACEMENTS_SHA = "72c7fd9dcd92ee8dc67f9d3b13fcbd0066825975dad25d41d5520f7a8fd354a6"


def exactly_count(order, count):
    """Encode each reachable prefix threshold as an equivalence."""
    if count > order:
        return [[]]
    if count == 0:
        return [[-x] for x in range(1, order + 1)]

    def variable(i, j):
        return order + (i - 1) * (count + 1) + j

    rows = []
    for i in range(1, order + 1):
        for j in range(1, min(i, count + 1) + 1):
            state = variable(i, j)
            same = [variable(i - 1, j)] if j < i else []
            for previous in same:
                rows.append([-previous, state])
            shorter = [variable(i - 1, j - 1)] if j > 1 else []
            rows.append([-i, *(-x for x in shorter), state])
            rows.append([-state, *same, i])
            if shorter:
                rows.append([-state, *same, *shorter])
    rows.append([variable(order, count)])
    if count < order:
        rows.append([-variable(order, count + 1)])
    return rows


def selector_structure(contacts, new_neighbours):
    rows = exactly_count(len(contacts), 5)
    rows.extend([-i - 1, *(j + 1 for j in sorted(new_neighbours[i]))]
                for i, row in enumerate(contacts) if len(row) == 4)
    return rows


def geometry_digest(points, edges):
    body = json.dumps({"scale": SCALE, "points": points, "edges": edges}, sort_keys=True)
    return sha256(body.encode()).hexdigest()


def recover_geometry(source, inputs, minimum_old):
    sys.path.insert(0, str(source.resolve()))
    seed = run_path(str(source / "verify-seed-amalgams.py"))
    raw = (source / "seed-amalgam-colourings.json.gz").read_bytes()
    assert sha256(raw).hexdigest() == PLACEMENTS_SHA
    records = json.loads(gzip.decompress(raw))["amalgams"]
    placements, = (row["placements"] for row in records if row["points"] == OLD)
    old = seed["point_set"](seed["read_seeds"](inputs), 3, placements)
    assert len(old) == len(set(old)) == OLD

    directions = set()
    for k in range(-3, 4):
        numerator = tuple(7 ** (3 - abs(k)) * a for a in seed["delta_power_numerator"](k))
        directions.update(seed["multiply"](numerator, seed["power"](j)) for j in range(42))
    assert len(directions) == 294
    assert all(tuple(-c for c in d) in directions for d in directions)
    assert all(seed["squared_modulus"](d) == (SCALE ** 2, *seed["ZERO"][1:]) for d in directions)
    add = lambda a, b: tuple(x + y for x, y in zip(a, b))
    counts = Counter(add(p, d) for p in old for d in directions)
    vertices = set(old)
    radix = seed["RADIX"]
    sites = sorted((p for p, n in counts.items() if n >= minimum_old and p not in vertices),
                   key=lambda p: (-counts[p], sum(c * radix ** j for j, c in enumerate(p))))
    assert len(sites) == {4: 5426, 5: 2744}[minimum_old]
    points = old + sites
    numbers = {p: i for i, p in enumerate(points)}
    half = [d for d in directions if d > seed["ZERO"]]
    edges = {tuple(sorted((i, numbers[q]))) for i, p in enumerate(points) for d in half
             if (q := add(p, d)) in numbers}
    assert sum(b < OLD for _, b in edges) == 10182
    contacts = [[] for _ in sites]
    neighbours = [set() for _ in sites]
    old_near = [set() for _ in old]
    for a, b in sorted(edges):
        if b < OLD:
            old_near[a].add(b)
            old_near[b].add(a)
        elif a < OLD:
            contacts[b - OLD].append(a)
        else:
            neighbours[a - OLD].add(b - OLD)
            neighbours[b - OLD].add(a - OLD)
    assert all(len(row) == counts[p] for row, p in zip(contacts, sites))
    anchor = min((a, b, c) for a, b in edges if b < OLD for c in old_near[a] & old_near[b] if c > b)
    return points, sorted(edges), contacts, neighbours, anchor


def checked_sites(sites, site_count):
    assert isinstance(sites, list)
    assert all(type(i) is int and 0 <= i < site_count for i in sites)
    assert len(sites) == len(set(sites))
    return set(sites)


def check_word(word, order, edges, colours):
    assert isinstance(word, str) and len(word) == order and set(word) <= set(map(str, range(colours)))
    assert all(word[a] != word[b] for a, b in edges)


def check_coverings(witnesses, site_count, edges):
    omitted = []
    for row in witnesses:
        selected = checked_sites(row["sites"], site_count)
        word = row["colours"]
        assert isinstance(word, str) and len(word) == OLD + len(selected) and set(word) <= set("01234")
        label = list(word[:OLD]) + [None] * site_count
        for i, c in zip(row["sites"], word[OLD:]):
            label[OLD + i] = c
        assert all(label[a] is None or label[a] != label[b] for a, b in edges)
        omitted.append([i + 1 for i in range(site_count) if i not in selected])
    assert len({tuple(row) for row in omitted}) == len(omitted)
    return omitted


def induced_geometry(selected, points, edges):
    labels = [*range(OLD), *(OLD + i for i in selected)]
    rank = {i: j for j, i in enumerate(labels)}
    induced = sorted(tuple(sorted((rank[a], rank[b]))) for a, b in edges if a in rank and b in rank)
    return [points[i] for i in labels], induced


def colouring_rows(order, edges, anchor, k):
    def literal(i, c):
        return k * i + c + 1

    rows = []
    for i in range(order):
        row = [literal(i, c) for c in range(k)]
        rows.append(row)
        rows.extend([-a, -b] for a, b in combinations(row, 2))
    rows.extend([-literal(a, c), -literal(b, c)] for a, b in edges for c in range(k))
    rows.extend([literal(i, c)] for c, i in enumerate(anchor))
    return rows


def check_cnf(path, order, rows):
    text = f"p cnf {order} {len(rows)}\n" + "".join(" ".join(map(str, (*row, 0))) + "\n" for row in rows)
    assert path.read_bytes() == text.encode()


def replay_drat(path, executable, seconds):
    if executable is None:
        return "DRAT_PRESENT_UNCHECKED"
    proof = path.with_suffix(".drat")
    result = subprocess.run([str(executable.resolve()), str(path), str(proof), "-i"],
                            capture_output=True, text=True, timeout=seconds)
    assert result.returncode == 0 and "s VERIFIED" in result.stdout.splitlines()
    return "UNSAT_DRAT_VERIFIED"


def replay_candidate(folder, points, edges, contacts, neighbours, anchor, checker, seconds):
    graph = json.loads(gzip.decompress((folder / "geometry.json.gz").read_bytes()))
    sites = graph["sites"]
    selected = checked_sites(sites, len(contacts))
    assert graph["scale"] == SCALE and len(selected) == 5
    assert all(len(contacts[i]) + len(neighbours[i] & selected) >= 5 for i in sites)
    coordinates, candidate_edges = induced_geometry(sites, points, edges)
    assert graph["points"] == list(map(list, coordinates))
    assert graph["edges"] == list(map(list, candidate_edges))
    result = {"sites": sites, "order": len(coordinates), "edges": len(candidate_edges), "ordinary": {}}
    for k in (5, 6):
        path = folder / f"ordinary-{k}.cnf"
        witness = folder / f"witness-{k}.txt"
        if path.is_file():
            check_cnf(path, k * len(coordinates), colouring_rows(len(coordinates), candidate_edges, anchor, k))
        if witness.is_file():
            assert path.is_file() and not path.with_suffix(".drat").exists()
            check_word(witness.read_text().strip(), len(coordinates), candidate_edges, k)
            result["ordinary"][str(k)] = "SAT_VERIFIED"
        if path.with_suffix(".drat").is_file():
            assert path.is_file()
            result["ordinary"][str(k)] = replay_drat(path, checker, seconds)
    assert result["ordinary"].get("6") != "UNSAT_DRAT_VERIFIED", "Contradicts the established four-point extension theorem"
    result["chromatic_six"] = result["ordinary"] == {"5": "UNSAT_DRAT_VERIFIED", "6": "SAT_VERIFIED"}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--drat-trim", type=Path)
    parser.add_argument("--check-seconds", type=float, default=60)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    assert args.check_seconds > 0 and sys.flags.optimize == 0

    manifest = json.loads((args.work / "geometry-manifest.json").read_text())
    assert manifest["minimum_old"] in (4, 5)
    points, edges, contacts, neighbours, anchor = recover_geometry(args.source, args.inputs, manifest["minimum_old"])
    assert manifest == {"minimum_old": manifest["minimum_old"], "old_sites": OLD,
                        "site_count": len(contacts), "edges": len(edges), "normalization_triangle": list(anchor),
                        "geometry_sha256": geometry_digest(points, edges)}
    witnesses = json.loads(gzip.decompress((args.work / "true-coloured-coverings.json.gz").read_bytes()))
    omitted = check_coverings(witnesses, len(contacts), edges)
    result = {"site_count": len(contacts), "edges": len(edges), "checked_coverings": len(omitted),
              "selector": "OPEN", "whole_pool_five": [] in omitted, "candidates": {}}

    scope_path = args.work / "selector-input.json"
    if scope_path.is_file():
        scope = json.loads(scope_path.read_text())
        used = scope["coverage_rows"]
        assert scope == {"coverage_rows": used} and used == list(dict.fromkeys(used))
        assert all(type(i) is int and 0 <= i < len(omitted) for i in used)
        rows = selector_structure(contacts, neighbours) + [omitted[i] for i in used]
        path = args.work / "selector.cnf"
        if path.is_file():
            check_cnf(path, max(abs(x) for row in rows for x in row), rows)
            result["selector"] = "FORMULA_VERIFIED"
        if path.with_suffix(".drat").is_file():
            assert path.is_file()
            result["selector"] = replay_drat(path, args.drat_trim, args.check_seconds)

    for folder in sorted(args.work.glob("candidate-*")):
        if (folder / "geometry.json.gz").is_file():
            result["candidates"][folder.name] = replay_candidate(
                folder, points, edges, contacts, neighbours, anchor, args.drat_trim, args.check_seconds)
    result["five_point_closure"] = result["whole_pool_five"] or result["selector"] == "UNSAT_DRAT_VERIFIED"
    result["closure_scope"] = "all_planar_five_point_extensions" if manifest["minimum_old"] == 4 else "at_least_five_old_neighbours"
    summary = json.dumps(result, sort_keys=True)
    if args.output:
        args.output.write_text(summary + "\n")
    print(summary)


if __name__ == "__main__":
    main()
