"""Check MathLab edition links against public receipts and optionally live APIs."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

from check import ROOT, read_rows


REPO = "F1Justin/MathLab"
GITHUB_TAG = re.compile(r"https://github\.com/F1Justin/MathLab/releases/tag/([\w.-]+)\)")
ZENODO_DOI = re.compile(r"https://doi\.org/(10\.5281/zenodo\.\d+)\)")
HEXAGON_VERSION = re.compile(r"https://hexagonmath\.org/(?:abs/)?(\d{4}\.\d{5}v\d+)\)")
TABLE_HEADER = "| 成果 | GitHub | Zenodo DOI | Hexagon |"


@dataclass(frozen=True)
class Edition:
    title: str
    github: str
    doi: str
    hexagon: str | None
    pending: bool
    awaiting: str | None


def require(condition, message):
    if not condition:
        raise ValueError(message)


def editions(path):
    lines = path.read_text().splitlines()
    require(TABLE_HEADER in lines, f"Missing edition table in {path}")
    rows = []
    for line in lines[lines.index(TABLE_HEADER) + 2:]:
        if not line.startswith("|"):
            break
        title, github, zenodo, hexagon = (cell.strip() for cell in line.strip("|").split("|"))
        tag = GITHUB_TAG.findall(github)
        doi = ZENODO_DOI.findall(zenodo)
        versions = HEXAGON_VERSION.findall(hexagon)
        awaiting = "待公开" in hexagon
        pending = "私有编译" in hexagon or awaiting
        require(len(tag) == len(doi) == 1 and len(versions) <= 1, f"Ambiguous edition links for {title}")
        require(versions or pending or hexagon in {"技术报告", "—"}, f"Missing Hexagon status for {title}")
        version = next(iter(versions), None)
        rows.append(Edition(title, tag[0], doi[0], None if awaiting else version,
                            pending, version if awaiting else None))
    require(rows, f"Empty edition table in {path}")
    return rows


def assets(release):
    """Return byte sizes and digests from either archived GitHub response shape."""
    files = release["assets"]
    if isinstance(files, list):
        files = {file["name"]: file for file in files}
    return {name: (file["size"], file.get("digest")) for name, file in files.items()}


def downloaded_files(record):
    files = record["files"]
    require(record["http"] == 200 and files, f"Missing anonymous downloads for {record.get('slug', record.get('tag'))}")
    result = {}
    for file in files:
        name = file["name"]
        digest = file["download_sha256"]
        require(
            file["http"] == 200 and file["matches"] and digest == file["expected_sha256"]
            and re.fullmatch(r"[a-f0-9]{64}", digest or ""),
            f"Unverified attachment {file['url']}",
        )
        require(name not in result, f"Repeated attachment {file['url']}")
        result[name] = (file["bytes"], digest)
    return result


def receipts(directory):
    before = json.loads((directory / "platforms-before.json").read_text())
    verified = json.loads((directory / "anonymous-publications.json").read_text())
    github = before["github_releases"]
    github.update({row["tag_name"]: row for row in read_rows(directory / "github-receipts.jsonl")})
    for row in verified["github"]:
        frozen = {name: (size, "sha256:" + digest)
                  for name, (size, digest) in downloaded_files(row).items()}
        release = github[row["tag"]]
        require(row["draft"] is False and assets(release) == frozen,
                f"GitHub download receipts disagree for {row['tag']}")
        release["draft"] = row["draft"]

    zenodo = {
        row["doi"]: dict(row, files={
            name: (file["size"], file.get("manifest_sha256")) for name, file in row["files"].items()
        })
        for row in before["zenodo_mathlab_records"].values()
    }
    zenodo.update({row["doi"]: dict(row, files=downloaded_files(row)) for row in verified["zenodo"]})
    hexagon = {row["requested_identifier"]: row for row in before["hexagon_versions"]}
    hexagon.update({row["identifier"]: row for row in verified["hexagon"]})
    return github, zenodo, hexagon


def tagged_pdf(tag, name):
    paths = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", f"refs/tags/{tag}", "--", "papers/"],
        cwd=ROOT, text=True,
    ).splitlines()
    paths = [path for path in paths if Path(path).name == name]
    require(paths, f"Missing {name} in the public tag {tag}")
    return {
        sha256(subprocess.check_output(["git", "show", f"refs/tags/{tag}:{path}"], cwd=ROOT)).hexdigest()
        for path in paths
    }


def check_archived(edition, github, zenodo, hexagon):
    release = github[edition.github]
    record = zenodo[edition.doi]
    require(release["draft"] is False and release["published_at"], f"GitHub release is pending for {edition.title}")
    if "status" in record:
        require(record["status"] == "published" and record["access_right"] == "open", edition.doi)
    require(record["doi"] == edition.doi and record["doi"] != record["conceptdoi"],
            f"A version DOI is required for {edition.title}")
    github_assets = assets(release)
    pdfs = {name: (size, digest) for name, (size, digest) in record["files"].items()
            if name.endswith(".pdf")}
    require(pdfs, f"No PDF evidence for {edition.doi}")
    for name, (size, digest) in pdfs.items():
        require(digest, f"No archived PDF hash for {edition.doi}/{name}")
        if github_assets:
            require(github_assets.get(name) == (size, "sha256:" + digest),
                    f"GitHub and Zenodo PDFs disagree for {edition.title}: {name}")
        else:
            require(digest in tagged_pdf(edition.github, name),
                    f"The GitHub tag and Zenodo PDF disagree for {edition.title}: {name}")
    if edition.hexagon is None:
        return
    record_hexagon = hexagon[edition.hexagon]
    if "pdf_http" in record_hexagon:
        require(all(record_hexagon[key] == 200 for key in ("http", "pdf_http", "source_http"))
                and record_hexagon["source"]["members"]
                and all(file["matches_edition"] for file in record_hexagon["source"]["members"]),
                f"Missing verified Hexagon files for {edition.hexagon}")
        if not edition.pending:
            require(record_hexagon["slug"] == record["slug"], f"Hexagon manuscript differs for {edition.title}")
    else:
        require(record_hexagon["status"] == "published"
                and all(record_hexagon[key]["http"] == 200 for key in ("request", "pdf_download", "source_download")),
                f"Missing verified predecessor or existing edition {edition.hexagon}")
        if not edition.pending:
            require(record_hexagon["title"].casefold() == record["title"].casefold(),
                    f"Published Hexagon title differs for {edition.title}")


def get_json(url):
    request = Request(url, headers={"User-Agent": "MathLab edition verification", "Accept": "application/json"})
    with urlopen(request, timeout=15) as response:
        return json.load(response)


def check_live(endpoint, expected, latest_hexagon=False):
    """Compare live identity and file inventory with the anonymous receipts."""
    platform, identifier = endpoint
    if platform == "GitHub":
        result = get_json(f"https://api.github.com/repos/{REPO}/releases/tags/{quote(identifier, safe='')}")
        require(result["tag_name"] == identifier and result["draft"] is False and result["published_at"],
                f"GitHub release is pending: {identifier}")
        require(result["id"] == expected["id"] and assets(result) == assets(expected),
                f"GitHub release or assets changed: {identifier}")
    elif platform == "Zenodo":
        record_id = identifier.rsplit(".", 1)[1]
        url = f"https://zenodo.org/api/records/{record_id}"
        result = get_json(url)
        metadata = result["metadata"]
        require(result["doi"] == identifier and result["status"] == "published" and metadata["access_right"] == "open"
                and result["conceptdoi"] == expected["conceptdoi"] and metadata.get("version") == expected["version"],
                f"Zenodo DOI is not the expected public version: {identifier}")
        require({file["key"]: file["size"] for file in result["files"]}
                == {name: fields[0] for name, fields in expected["files"].items()},
                f"Zenodo file inventory changed: {identifier}")
        newest = get_json(f"{url}/versions/latest")["doi"]
        require(newest == identifier, f"Zenodo has a newer version: {identifier} → {newest}")
    elif expected is None:
        try:
            result = get_json(f"https://hexagonmath.org/api/v1/works/{identifier}")["work"]
        except HTTPError as error:
            if error.code != 404:
                raise
        else:
            require(result["status"] != "published", f"Hexagon has published the pending edition: {identifier}")
    else:
        result = get_json(f"https://hexagonmath.org/api/v1/works/{identifier}")["work"]
        base, version = identifier.split("v")
        require(result["identifier"] == base and result["versionNumber"] == int(version)
                and result["status"] == "published" and result["withdrawnAt"] is None
                and {"paper", "source"} <= {file["kind"] for file in result["files"]},
                f"Hexagon edition is missing public paper or source: {identifier}")
        if latest_hexagon:
            newest = get_json(f"https://hexagonmath.org/api/v1/works/{base}")["work"]["versionNumber"]
            require(newest == int(version), f"Hexagon has a newer public version: {base}v{newest}")


def run(directory, live):
    rows = editions(directory / "publications.md")
    github, zenodo, hexagon = receipts(directory)
    for row in rows:
        check_archived(row, github, zenodo, hexagon)
    tags = sorted({row.github for row in rows})
    dois = sorted({row.doi for row in rows})
    versions = sorted({row.hexagon for row in rows if row.hexagon})
    current_versions = {row.hexagon for row in rows if row.hexagon and not row.pending}
    pending_versions = sorted({row.awaiting for row in rows if row.awaiting})
    if live:
        jobs = [(("GitHub", tag), github[tag]) for tag in tags]
        jobs += [(("Zenodo", doi), zenodo[doi]) for doi in dois]
        jobs += [(("Hexagon", version), hexagon[version], version in current_versions) for version in versions]
        jobs += [(("Hexagon", version), None) for version in pending_versions]
        with ThreadPoolExecutor(max_workers=4) as pool:
            outcomes = {pool.submit(check_live, *job): job[0] for job in jobs}
            failures = []
            for result, (platform, identifier) in outcomes.items():
                try:
                    result.result()
                except (KeyError, TypeError, ValueError, OSError) as error:
                    failures.append(f"{platform} {identifier}: {error}")
        require(not failures, "\n".join(failures))
    print(f"{len(rows)} edition rows, {len(tags)} GitHub release tags, {len(dois)} version DOIs, "
          f"{len(versions)} linked Hexagon versions")
    if live:
        print(f"Public APIs checked at {datetime.now(timezone.utc).isoformat(timespec='seconds')}")
    for row in rows:
        if row.pending:
            print(f"Hexagon pending: {row.title}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", help="Harvest directory with public receipts")
    parser.add_argument("--live", action="store_true", help="Read anonymous release APIs and check latest versions")
    args = parser.parse_args()
    directories = sorted(path.parent for path in (ROOT / "research/harvest").glob("*/anonymous-publications.json"))
    try:
        if args.directory is None:
            require(directories, "No harvest with anonymous publication receipts")
        run(args.directory or directories[-1], args.live)
    except (KeyError, OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Edition check failed: {error}\n")


if __name__ == "__main__":
    main()
