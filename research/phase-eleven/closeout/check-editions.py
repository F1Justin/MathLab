"""Check the December 12 edition tree and the archived anonymous receipts."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def main():
    records = json.loads((HERE / "2026-12-12.json").read_text())
    packages = records["editions"]
    check(len(packages) == 9, "edition count")
    check(len({r["zenodo"]["doi"] for r in packages}) == len(packages), "duplicate DOI")
    for row in packages:
        name = row["edition"]
        gh, zen = row["github"], row["zenodo"]
        tag = name + "-v" + zen["version"]
        dc = row["datacite"]
        check(dc["state"] == "findable" and dc["url"] == "https://zenodo.org/doi/" + zen["doi"], tag)
        check(all(dc[key] == zen[key] for key in ("doi", "version", "title")), tag)
        check(dc["is_version_of"] == zen["concept"], tag)
        if zen["version"].startswith("2."):
            prev = next(r for r in records["baseline"] if r["edition"] == name)["zenodo"]
            check(prev["concept"] == zen["concept"] and prev["doi"] != zen["doi"], tag)
        folder = ROOT / 'papers' / 'editions' / name
        check(gh["tag"] == tag and gh["assets"] == zen["files"], tag)
        check(zen["doi"] in (folder / "citations.bib").read_text(), name + " citation")
        listed = {line.split("  ", 1)[1]: line.split("  ", 1)[0]
                  for line in (folder / "SHA256SUMS").read_text().splitlines()}
        check(set(listed) | {"SHA256SUMS"} == set(gh["assets"]), name + " manifest")
        for fn, evidence in gh["assets"].items():
            check(Path(fn).name == fn, fn)
            data = (folder / fn).read_bytes()
            check(len(data) == evidence["size"] and digest(data) == evidence["sha256"], fn)
            if fn != "SHA256SUMS":
                check(digest(data) == listed[fn], fn)
            if fn.endswith(".zip"):
                with ZipFile(folder / fn) as archive:
                    check(archive.testzip() is None, fn)
                    if fn.endswith("-source.zip"):
                        tex = name + ".tex"
                        check(archive.read(tex) == (folder / tex).read_bytes(), tex)
                    if "CONTENTS.sha256" in archive.namelist():
                        for entry in archive.read("CONTENTS.sha256").decode().splitlines():
                            expected, member = entry.split("  ", 1)
                            check(digest(archive.read(member)) == expected, member)
        print(tag, zen["doi"], len(gh["assets"]), "matching assets")
    for r in records["baseline"]:
        if "github" in r:
            gh, zen = r["github"]["assets"], r["zenodo"]["files"]
            check(set(gh) - set(zen) == {"SHA256SUMS"}, r["edition"])
            check(all(gh[n] == v for n, v in zen.items()), r["edition"])
    for r in packages + records["baseline"]:
        if "hexagon" in r:
            h = r["hexagon"]
            check(h["same_source_content"] and h["same_text_ignoring_spaces_and_platform_stamp"], h["id"])
    submitted = {r["edition"] for r in records["submissions"]}
    queue = records["local_queue"]
    check(len(submitted) == len(records["submissions"]) == 5, "daily submission count")
    check(len(queue) == len(set(queue)) == 6 and submitted.isdisjoint(queue), "submission queue")
    check({r["edition"] for r in packages} == (submitted | set(queue)) -
          {"schubert-positive-nodes", "heptagon-localization"}, "edition coverage")
    for row in records["submissions"]:
        n = row["edition"]
        f = ROOT / "papers" / "editions" / n / (n + ".tex")
        check(digest(f.read_bytes()) == row["local_tex_sha256"], n)
        if row["status"] == "published":
            check(any(r.get("hexagon", {}).get("id") == row["hexagon"] for r in
                      packages + records["baseline"]), row["hexagon"])
    print("Submission versions and public source comparisons agree with the receipts.")


if __name__ == "__main__":
    main()
