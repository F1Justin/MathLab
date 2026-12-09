"""Find source statements and check the MathLab result register at a freeze."""

import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[2]
CATALOGUE = ROOT / "research/index/source-statements.jsonl"
REVIEWED = ROOT / "research/index/results.jsonl"
MATH_DIRS = ("research/", "papers/", "formal", "certificates/", "snapshot/", "package2/")
EXCLUDED = ("research/harvest/", "research/index/")
DEFINITION = re.compile(
    r"\\begin\{(?P<kind>theorem|thm|lemma|lem|proposition|prop|corollary|cor|conjecture|conj|claim)\}"
    r"(?P<statement>.*?)\\end\{(?P=kind)\}",
    re.S,
)
LEAN = re.compile(
    r"^(?:(?:private|protected|noncomputable) +)*(?:theorem|lemma) +(\S+)"
    r"(?P<statement>.*?)(?=\s+:=\s+(?:by\b|[A-Za-z_(]))",
    re.M | re.S,
)
MARKED = re.compile(
    r"(?i)^\s*(?:(?:#{1,5}\s+)|(?:[-*]\s+))?"
    r"(?:\*{0,2})(?:theorem|lemma|proposition|corollary|conjecture|claim|result|"
    r"counterexample|定理|引理|命题|推论|反例|结论)\b(?:[\s.*:（(:]|$)"
)
BOUNDARY = re.compile(r"^\s*(?:#{1,6} |(?:\*\*)?(?:Proof\b|证明[.：:]|Sketch\b))", re.I)


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.quotepath=false", *args], cwd=ROOT, text=True, errors="replace"
    )


def is_math_source(name):
    return (
        name.startswith(MATH_DIRS)
        and not name.startswith(EXCLUDED)
        and Path(name).suffix in {".md", ".tex", ".lean"}
    )


def history():
    first = {}
    across_refs = git("log", "--all", "--reverse", "--topo-order", "--format=%x1e%H%x1f%aI", "--name-only")
    for revision in across_refs.split("\x1e")[1:]:
        header, *files = revision.splitlines()
        commit, time = header.split("\x1f")
        for name in files:
            if is_math_source(name):
                first.setdefault(name, (commit, time))
    return first


def chunks(kind, contents):
    if kind == ".tex":
        for m in DEFINITION.finditer(contents):
            yield m.start(), m["kind"], m["statement"].strip()
        return
    if kind == ".lean":
        for m in LEAN.finditer(contents):
            yield m.start(), "lean", m.group(1) + m["statement"].rstrip()
        return
    rows = contents.splitlines(keepends=True)
    starts = [i for i, row in enumerate(rows) if MARKED.search(row)]
    if not starts and rows and rows[0].startswith("# "):
        # Preserve the opening claim of a research note even when it has no theorem heading.
        starts = [0]
    byte_offset = 0
    for i, row in enumerate(rows):
        if i in starts:
            end = min(i + 24, len(rows))
            for j in range(i + 1, end):
                if BOUNDARY.search(rows[j]) or MARKED.search(rows[j]):
                    end = j
                    break
            yield byte_offset, "note", "".join(rows[i:end]).strip()
        byte_offset += len(row)


def scan_tree():
    first = history()
    tracked = set(git("ls-files").splitlines())
    entries = defaultdict(list)
    state = {}
    for name in sorted(tracked | first.keys()):
        if not is_math_source(name):
            continue
        candidate = ROOT / name
        introduced, introduced_at = first.get(name, (None, None))
        if candidate.is_file():
            contents = candidate.read_text(errors="replace")
            current = True
        elif introduced:
            contents = git("show", introduced + ":" + name)
            current = False
        else:
            continue
        state[name] = {
            "file": name,
            "sha256": sha256(contents.encode()).hexdigest(),
            "introduced": introduced,
            "introduced_at": introduced_at,
            "present": current,
        }
        for offset, kind, statement in chunks(candidate.suffix, contents):
            if not statement or len(statement) > 15000:
                continue
            identity = sha256(" ".join(statement.split()).encode()).hexdigest()
            entries[identity].append({
                "kind": kind,
                "source": name,
                "line": contents.count("\n", 0, offset) + 1,
                "commit": introduced,
                "source_first_seen": introduced_at,
                "current": current,
                "statement": statement,
            })
    rows = []
    for identity, occurrences in sorted(entries.items()):
        row = occurrences[0].copy()
        row["id"] = "ML-SRC-" + identity[:16]
        row["locations"] = [{k: v for k, v in o.items() if k != "statement"} for o in occurrences]
        row["status"] = "source-candidate"
        rows.append(row)
    return rows, sorted(state.values(), key=lambda item: item["file"])


def read_rows(p):
    return [json.loads(line) for line in p.read_text().splitlines() if line.strip()] if p.exists() else []


def write_rows(p, rows):
    p.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows))


def check_reviewed(rows):
    required = ("id", "statement", "source", "proof", "publication", "priority", "decision")
    names = set()
    exact_statements = {}
    for row in rows:
        if any(not row.get(field) for field in required):
            raise ValueError(f"Incomplete reviewed result: {row}")
        if row["id"] in names:
            raise ValueError(f"Duplicate result ID: {row['id']}")
        names.add(row["id"])
        normalized = " ".join(row["statement"].split())
        if normalized in exact_statements:
            raise ValueError(f"Merge identical reviewed statements: {row['id']} and {exact_statements[normalized]}")
        exact_statements[normalized] = row["id"]
        source = row["source"]
        if isinstance(source, dict) and source.get("audit_file"):
            if not (ROOT / source["audit_file"]).is_file():
                raise ValueError(f"Missing audit for {row['id']}: {source['audit_file']}")
        if isinstance(source, dict) and source.get("repo_file"):
            relative_path = source["repo_file"]
            rev = source.get("commit")
            if rev:
                git("cat-file", "-e", f"{rev}:{relative_path}")
            elif not (ROOT / relative_path).exists():
                raise ValueError(f"Missing reviewed source {relative_path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Refresh the mechanical source catalogue")
    parser.add_argument("--freeze", type=Path, help="Write the source-file snapshot for this freeze")
    args = parser.parse_args()
    rows, files = scan_tree()
    old = {r["id"] for r in read_rows(CATALOGUE)}
    new = {r["id"] for r in rows}
    reviewed = read_rows(REVIEWED)
    check_reviewed(reviewed)
    if args.refresh:
        write_rows(CATALOGUE, rows)
    if args.freeze:
        write_rows(args.freeze, files)
    for r in rows:
        if r["id"] not in old and not args.refresh:
            print(f"New {r['kind']} {r['id']} at {r['source']}:{r['line']}")
    print(f"{len(files)} research sources, {len(rows)} source statements, "
          f"{len(reviewed)} reviewed results, {sum(len(r['locations']) > 1 for r in rows)} repeated texts")
    if not args.refresh and old != new:
        raise SystemExit("Review the changed sources and update the result register before refreshing.")


if __name__ == "__main__":
    main()
