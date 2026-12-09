"""Find source statements and check the MathLab result register at a freeze."""

import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile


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


def scan_tree(current_only=False):
    first = {} if current_only else history()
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


def write_rows(p, rows, *, ensure_ascii=False):
    with p.open("w", encoding="utf-8") as output:
        for row in rows:
            output.write(json.dumps(row, ensure_ascii=ensure_ascii, sort_keys=True) + "\n")


def locations(rows, current_only):
    return {
        (row["id"], location["source"], location["line"], location["current"])
        for row in rows
        for location in row["locations"]
        if location["current"] or not current_only
    }


def tex_statement(statement):
    return " ".join(re.sub(r"\\label\{[^}]+\}", "", statement).split())


def check_file(path, member=None):
    file = ROOT / path
    if not file.is_file():
        raise ValueError(f"Missing evidence file: {path}")
    if member:
        with ZipFile(file) as pack:
            pack.getinfo(member)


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
        for evidence in row.get("verification", {}).get("formal_evidence", []):
            check_file(evidence["source"], evidence.get("member"))
            check_file(evidence["receipt"], evidence.get("receipt_member"))
        source = row["source"]
        if not isinstance(source, dict):
            continue
        if source.get("audit_file"):
            if not (ROOT / source["audit_file"]).is_file():
                raise ValueError(f"Missing audit for {row['id']}: {source['audit_file']}")
        if source.get("frozen_copy"):
            archive = ROOT / source["frozen_copy"]
            if not archive.is_file() or sha256(archive.read_bytes()).hexdigest() != source["frozen_sha256"]:
                raise ValueError(f"Missing or changed frozen source for {row['id']}: {archive}")
        elif source.get("repo_file"):
            relative_path = source["repo_file"]
            rev = source.get("commit")
            if rev:
                git("cat-file", "-e", f"{rev}:{relative_path}")
            elif not (ROOT / relative_path).exists():
                raise ValueError(f"Missing reviewed source {relative_path}")
        if first := source.get("first_statement"):
            contents = git("show", f"{first['commit']}:{source['repo_file']}")
            for offset, _, statement in chunks(".tex", contents):
                if contents.count("\n", 0, offset) + 1 == first["line"]:
                    if tex_statement(statement) == tex_statement(row["statement"]):
                        break
            else:
                raise ValueError(f"Changed first TeX statement for {row['id']}: {first}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Refresh the mechanical source catalogue")
    parser.add_argument("--freeze", type=Path, help="Write the source-file snapshot for this freeze")
    parser.add_argument("--current-only", action="store_true", help="Check the checked-out source files without requiring local archive refs")
    args = parser.parse_args()
    if args.current_only and (args.refresh or args.freeze):
        parser.error("--current-only checks the checkout and cannot replace the full catalogue or freeze")
    rows, files = scan_tree(args.current_only)
    old = locations(read_rows(CATALOGUE), args.current_only)
    new = locations(rows, args.current_only)
    reviewed = read_rows(REVIEWED)
    check_reviewed(reviewed)
    if args.refresh:
        write_rows(CATALOGUE, rows)
    if args.freeze:
        write_rows(args.freeze, files)
    print(f"{len(files)} research sources, {len(rows)} source statements, "
          f"{len(reviewed)} reviewed results, {sum(len(r['locations']) > 1 for r in rows)} repeated texts")
    if not args.refresh and old != new:
        for transition, changed in (("Added", new - old), ("Removed", old - new)):
            for statement, source, line, current in sorted(changed):
                origin = "checkout" if current else "archive"
                print(f"{transition} {statement} at {source}:{line} ({origin})")
        raise SystemExit("Review the changed sources and update the result register before refreshing.")


if __name__ == "__main__":
    main()
