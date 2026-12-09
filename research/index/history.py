"""Inventory Git file versions and find statement variants for a private audit."""

import argparse
from collections import defaultdict
from datetime import datetime
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess

from check import ROOT, chunks, is_math_source, scan_tree, write_rows


def git(repo, *args, payload=None):
    return subprocess.check_output(["git", "-C", str(repo), *args], input=payload)


def object_list(repo, *args):
    return git(repo, *args).decode().splitlines()


def file_versions(repo):
    objects = object_list(
        repo, "cat-file", "--batch-all-objects", "--batch-check=%(objecttype) %(objectname)", "--unordered"
    )
    commits = {row.split()[1] for row in objects if row.startswith("commit ")}
    ref_commits = set(object_list(repo, "rev-list", "--all", "--reflog"))
    requested = "".join(f"{commit}\n" for commit in sorted(commits)).encode()
    revisions = git(
        repo, "log", "--stdin", "--reverse", "--topo-order", "--format=%H%x09%T%x09%aI",
        payload=requested,
    ).decode().splitlines() if commits else []
    versions = {}
    trees = set()
    for row in revisions:
        commit, tree, date = row.split("\t")
        if tree in trees:
            continue
        trees.add(tree)
        for entry in git(repo, "ls-tree", "-rz", tree).split(b"\0"):
            if not entry:
                continue
            header, name = entry.split(b"\t", 1)
            mode, kind, oid = header.decode().split()
            path = name.decode(errors="surrogateescape")
            versions.setdefault((path, mode, kind, oid), {"commit": commit, "recorded_at": date})
    return versions, {
        "commits": len(commits),
        "trees": len(trees),
        "file_versions": len(versions),
        "commits_outside_refs_and_reflogs": sorted(commits - ref_commits),
    }


def read_blobs(repo, object_ids):
    request = "".join(f"{oid}\n" for oid in object_ids).encode()
    stream = BytesIO(git(repo, "cat-file", "--batch", payload=request))
    for expected in object_ids:
        oid, kind, length = stream.readline().decode().split()
        if oid != expected or kind != "blob":
            raise ValueError(f"Cannot read Git blob {expected} in {repo}")
        contents = stream.read(int(length))
        if len(contents) != int(length) or stream.read(1) != b"\n":
            raise ValueError(f"Incomplete Git blob {expected} in {repo}")
        yield oid, contents.decode(errors="replace")


def statement_rows(versions, repos, checkout):
    occurrences = defaultdict(list)
    by_oid = defaultdict(list)
    owners = defaultdict(list)
    for (path, mode, kind, oid), origins in versions.items():
        math_source = is_math_source(path) or (path.startswith("lean/") and path.endswith(".lean"))
        if kind == "blob" and mode in {"100644", "100755"} and math_source:
            by_oid[oid].append((path, origins))
    for oid, files in by_oid.items():
        owners[files[0][1][0]["repository"]].append(oid)

    for owner, object_ids in owners.items():
        for oid, contents in read_blobs(repos[owner], object_ids):
            for path, origins in by_oid[oid]:
                for offset, kind, statement in chunks(Path(path).suffix, contents):
                    if not statement or len(statement) > 15000:
                        continue
                    digest = sha256(" ".join(statement.split()).encode()).hexdigest()
                    identifier = "ML-SRC-" + digest[:16]
                    occurrence = {
                        "file": path,
                        "line": contents.count("\n", 0, offset) + 1,
                        "blob": oid,
                        "origins": origins,
                    }
                    occurrences[identifier].append((occurrence, kind, statement))

    for identifier, matches in sorted(occurrences.items()):
        pinned_sources = [location for location, _, _ in matches]
        first, kind, statement = min(
            matches,
            key=lambda match: min(
                datetime.fromisoformat(origin["recorded_at"]) for origin in match[0]["origins"]
            ),
        )
        yield {
            "id": identifier,
            "kind": kind,
            "statement": statement,
            "file": first["file"],
            "locations": pinned_sources,
            "identical_text_in_checkout": identifier in checkout,
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Private directory for the history inventory")
    parser.add_argument("--repo", nargs=2, metavar=("NAME", "PATH"), action="append", default=[])
    args = parser.parse_args()
    repos = {"mathlab": ROOT}
    for name, directory in args.repo:
        if name in repos:
            parser.error(f"Repository name used twice: {name}")
        repos[name] = Path(directory).resolve()

    versions = defaultdict(list)
    scope = {}
    for name, repo in repos.items():
        scanned, counts = file_versions(repo)
        scope[name] = counts
        for key, pin in scanned.items():
            versions[key].append({"repository": name, **pin})

    checkout, _ = scan_tree(current_only=True)
    statements = list(statement_rows(versions, repos, {row["id"] for row in checkout}))
    args.output.mkdir(parents=True, exist_ok=True)
    file_rows = (
        {"file": path, "mode": mode, "kind": kind, "object": oid, "origins": origins}
        for (path, mode, kind, oid), origins in sorted(versions.items())
    )
    write_rows(args.output / "git-file-versions.jsonl", file_rows, ensure_ascii=True)
    write_rows(args.output / "git-source-statements.jsonl", statements, ensure_ascii=True)
    result = {
        "repositories": scope,
        "file_versions": len(versions),
        "statement_texts": len(statements),
        "statement_texts_absent_from_checkout": sum(not row["identical_text_in_checkout"] for row in statements),
    }
    (args.output / "git-history-scope.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
