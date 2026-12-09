"""Index saved API responses and their mathematical statement candidates locally."""

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re

from check import chunks, write_rows


FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def timestamp(value):
    if value is None:
        return None
    return datetime.fromtimestamp(value, timezone.utc).isoformat()


def response_text(response):
    parts = (
        block["text"]
        for message in response.get("output", [])
        if message.get("type") == "message" and message.get("role") == "assistant"
        for block in message.get("content", [])
        if block.get("type") == "output_text" and isinstance(block.get("text"), str)
    )
    return "\n".join(parts)


def prose(text):
    """Keep line numbers while excluding code fences and the task handoff."""
    fence = None
    for line in text.splitlines(keepends=True):
        if not fence and line.strip() == "BEGIN_RESEARCH_HANDOFF":
            break
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
        elif marker:
            fence = marker[1]
        else:
            yield line
            continue
        yield "\n"


def inspect(run):
    response_path = run / "response.json"
    answer_path = run / "answer.md"
    response_bytes = response_path.read_bytes() if response_path.is_file() else None
    answer_bytes = answer_path.read_bytes() if answer_path.is_file() else None
    response = json.loads(response_bytes) if response_bytes is not None else {}
    returned = response_text(response)
    returned_text = returned.strip()
    saved = answer_bytes.decode("utf-8") if answer_bytes is not None else None
    matches = saved is not None and saved.strip() == returned_text
    if response_bytes is None:
        copy_status = "answer-without-response"
    elif saved is None:
        copy_status = "missing-answer-copy" if returned_text else "no-visible-answer"
    else:
        copy_status = "matches" if matches else "differs"

    texts = {}
    if returned_text and not matches:
        texts["response.json"] = returned
    if saved:
        texts["answer.md"] = saved
    result = {
        "run": run.name,
        "status": response.get("status", "unavailable"),
        "model": response.get("model"),
        "created_at": timestamp(response.get("created_at")),
        "completed_at": timestamp(response.get("completed_at")),
        "incomplete_reason": (response.get("incomplete_details") or {}).get("reason"),
        "response_sha256": sha256(response_bytes).hexdigest() if response_bytes is not None else None,
        "answer_sha256": sha256(answer_bytes).hexdigest() if answer_bytes is not None else None,
        "visible_output_sha256": sha256(returned_text.encode()).hexdigest() if returned_text else None,
        "answer_copy_status": copy_status,
    }
    return result, texts


def scan(archive):
    runs = []
    candidates = defaultdict(list)
    for run in sorted(p for p in archive.iterdir() if p.is_dir()):
        if not any((run / filename).is_file() for filename in ("response.json", "answer.md")):
            continue
        receipt, texts = inspect(run)
        runs.append(receipt)
        for source, body in texts.items():
            cleaned = "".join(prose(body))
            for offset, _, statement in chunks(".md", cleaned):
                if not statement or len(statement) > 15000:
                    continue
                digest = sha256(" ".join(statement.split()).encode()).hexdigest()
                candidates["ML-SRC-" + digest[:16]].append({
                    "run": run.name,
                    "source": source,
                    "line_in_text": cleaned.count("\n", 0, offset) + 1,
                    "statement": statement,
                })
    return runs, candidates


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Directory containing the saved API runs")
    parser.add_argument("output", type=Path, help="Private directory for the resulting inventories")
    args = parser.parse_args()
    runs, candidates = scan(args.archive)
    args.output.mkdir(parents=True, exist_ok=True)
    write_rows(args.output / "responses.jsonl", runs)
    write_rows(args.output / "response-statements.jsonl", (
        {"id": identifier, "occurrences": occurrences}
        for identifier, occurrences in sorted(candidates.items())
    ))
    visible = Counter(row["visible_output_sha256"] for row in runs if row["visible_output_sha256"])
    summary = {
        "runs": len(runs),
        "response_status_counts": dict(Counter(row["status"] for row in runs)),
        "answer_copy_counts": dict(Counter(row["answer_copy_status"] for row in runs)),
        "visible_outputs": sum(visible.values()),
        "identical_visible_outputs": sum(count - 1 for count in visible.values()),
        "statement_candidates": len(candidates),
        "candidate_texts_repeated_across_runs": sum(
            len({item["run"] for item in occurrences}) > 1 for occurrences in candidates.values()
        ),
    }
    (args.output / "response-scope.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
