"""Verify the versioned edition in the repository. Add --live for public downloads."""

import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import time
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
INFO = json.loads((HERE / "release.json").read_text())
STEM = "erdos-66-limit"
ED = ROOT / "papers" / "editions" / STEM
TAG = STEM + "-v1.0.0"
FC = "a370ac7b70407eff0cef2472ba36997aeba5a45f"
RAW = "https://raw.githubusercontent.com/google-deepmind/formal-conjectures/" + FC + "/"
PROBLEM = "FormalConjectures/ErdosProblems/66.lean"
CONV = "FormalConjecturesForMathlib/Combinatorics/Additive/Convolution.lean"
IND = "FormalConjecturesForMathlib/Algebra/Group/Indicator.lean"
COMMIT = "f0f9d9b8d42bcefc034d34df5224a9cdb61180e1"
DECL = ("theorem erdos_66 : ∃ (A : Set ℕ) (c : ℝ), c ≠ 0 ∧\n"
        "    Tendsto (fun n ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 c) := by").encode()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(b):
    return sha256(b).hexdigest()


def parse_manifest(contents):
    items = {}
    for row in contents.decode().splitlines():
        h, name = row.split("  ", 1)
        p = PurePosixPath(name)
        require(not p.is_absolute() and ".." not in p.parts and name == str(p)
                and name not in items and re.fullmatch("[0-9a-f]{64}", h), row)
        items[name] = h
    return items


def fetch(url):
    # Isolate the stdout of each attempt so a partial transfer cannot be concatenated.
    for attempt in range(4):
        proc = subprocess.run(["curl", "-q", "--proto", "=https", "-fsSL", "--http1.1",
                               "--connect-timeout", "15", "--max-time", "90", url],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if proc.returncode == 0:
            return proc.stdout
        if attempt < 3:
            time.sleep(2 ** attempt)
    raise RuntimeError(f"{url}: {proc.stderr.decode(errors='replace')}")


def read_package(name):
    with ZipFile(ED / name) as z:
        members = {k: z.read(k) for k in z.namelist()}
        require(len(members) == len(z.namelist()), "Duplicate ZIP paths")
        return members


def local():
    require(INFO["commit"] == COMMIT and INFO["github"]["tag"] == TAG, "Edition pin")
    manifest = (ED / "SHA256SUMS").read_bytes()
    require(digest(manifest) == INFO["manifest_sha256"], "Repository inventory")
    files = parse_manifest(manifest)
    for name, h in files.items():
        require(digest((ED / name).read_bytes()) == h, name)
    assets = INFO["sha256"]
    short = (HERE / "SHA256SUMS").read_bytes()
    require(digest(short) == assets["SHA256SUMS"], "Release inventory")
    require(parse_manifest(short) == {k: v for k, v in assets.items() if k != "SHA256SUMS"},
            "Release entries")
    for name, h in parse_manifest(short).items():
        require(files[name] == h, name)
    tex = STEM + ".tex"
    require(read_package(STEM + "-source.zip") == {tex: (ED / tex).read_bytes()}, tex)
    packed = read_package(STEM + "-reproduction.zip")
    contents = parse_manifest(packed.pop("CONTENTS.sha256"))
    require(contents == {k: digest(v) for k, v in packed.items()}, "ZIP inventory")
    for k, v in packed.items():
        if k != "check-limit.py":
            require(files[k] == digest(v), k)
    sources = {k for k in files if k.endswith(".lean")}
    require(len(sources) == 203 and sources == {k for k in packed if k.endswith(".lean")},
            "Lean inventory")
    require(sources == {"lean/" + k for k in parse_manifest(packed["lean/INPUTS.sha256"])
                        if k.endswith(".lean")}, "Build inventory")
    for k, v in parse_manifest(packed["lean/INPUTS.sha256"]).items():
        require(digest(packed["lean/" + k]) == v, k)
    for k in sources:
        require(not re.search(rb"\b(sorry|sorryAx|admit|axiom|unsafe|implemented_by|native_decide|"
                              rb"trustCompiler|ofReduceNat|ofReduceBool|run_tac|extern|macro|elab)\b",
                              packed[k]), k)
    require(packed["lean/" + PROBLEM].count(DECL) == 1, "Problem statement")
    log = packed["lean/logs/build.log"].decode()
    names = re.findall(r"^#print axioms (\S+)$", packed["lean/Verify.lean"].decode(), re.M)
    require(len(names) == len(set(names)) == 18 and "Erdos66.erdos_66" in names, "Axiom list")
    actual = re.findall(r"^info: Verify\.lean:\d+:\d+: ('.*' depends on axioms: .*)$", log, re.M)
    require(actual == [f"'{n}' depends on axioms: [propext, Classical.choice, Quot.sound]"
                       for n in names], "Axiom reports")
    require("Project build directory absent" in log and "Build completed successfully" in log
            and "exit=0" in log and not re.search(r"warning:|error:|⚠|✖", log, re.I), "Build")
    got = re.findall(r" Built ([^ ]+) \(", log)
    modules = {k[5:-5].replace("/", ".") for k in sources}
    require(len(got) == len(modules) and {m.replace("«66»", "66") for m in got} == modules,
            "Missing or repeated build target")
    print(f"Repository: {len(files)} files, {len(sources)} Lean sources, {len(names)} axiom reports.")
    print("Both ZIP inventories and the six public asset hashes agree.")


def live():
    gh = "https://api.github.com/repos/F1Justin/MathLab"
    r = json.loads(fetch(gh + "/releases/tags/" + TAG))
    ref = json.loads(fetch(gh + "/git/ref/tags/" + TAG))
    require(not r["draft"] and not r["prerelease"] and r["published_at"] == INFO["github"]["published_at"]
            and ref["object"]["sha"] == COMMIT, "Public release")
    doi = INFO["zenodo"]["doi"]
    meta = json.loads(fetch("https://api.datacite.org/dois/" + doi))["data"]["attributes"]
    require(meta["state"] == "findable" and meta["registered"] == INFO["dataCite"]["registered"],
            "DOI registration")
    zurl = "https://zenodo.org/api/records/25121854"
    z = json.loads(fetch(zurl))
    require(z["doi"] == doi and z["metadata"]["title"] == INFO["title"]
            and z["metadata"]["access_right"] == "open", "Zenodo record")
    assets = INFO["sha256"]
    require(set(assets) == {a["name"] for a in r["assets"]} == {a["key"] for a in z["files"]},
            "Public file inventory")
    for name, h in assets.items():
        for url in ("https://github.com/F1Justin/MathLab/releases/download/" + TAG + "/" + name,
                    zurl + "/files/" + name + "/content"):
            require(digest(fetch(url)) == h, url)
        print(h, name)
    for f in (CONV, IND):
        require(fetch(RAW + f) == (ED / "lean" / f).read_bytes(), f)
    upstream = fetch(RAW + PROBLEM)
    require(upstream.count(DECL) == 1 and b"namespace Erdos66" in upstream, PROBLEM)
    print("Public downloads, DOI and pinned upstream sources verified.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    opts = parser.parse_args()
    local()
    if opts.live:
        live()
