"""Build the four December 2026 manuscript distributions from a MathLab checkout."""
import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import shutil
import subprocess
import tarfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = "5b9fb09a3f2d9bbf608beb2d251d5e54df17f7d8"
BASE = "https://github.com/F1Justin/MathLab"
FAMILIES = {
    "schubert-jacobi-v2.0.0": (
        "Weighted Schubert matroid Z-polynomials with one or two long columns",
        "papers/editions/schubert-jacobi/schubert", "schubert-jacobi", (), ()),
    "wt-width-v2.0.0": (
        "The even ramp factor in the Sidon window–table problem",
        "papers/wt-derandomization/canonical-ramp", "canonical-ramp",
        ("papers/wt-derandomization/canonical-ramp-proofs.tex",), ()),
    "gamma-large-blocks-v1.0.0": (
        "Real and nonreal zeros of Gamma-weighted set partitions",
        "papers/partitions/gamma-large-blocks", "gamma-large-blocks", (),
        ("papers/partitions/gamma-large-blocks-proofs",)),
    "large-blocks-v5.0.0": (
        "The real-rootedness threshold for set partitions counted by large blocks",
        "papers/editions/large-blocks/large-blocks", "large-blocks", (),
        ("papers/partitions/eligible-triple-turan", "papers/partitions/eligible-triple-turan-proofs")),
}
EVIDENCE_PATHS = [
    "research/phase-six", "research/phase-eight", "research/phase-nine", "research/phase-ten",
    "papers/wt-derandomization/reproduction", "papers/editions/large-blocks/large-blocks-reproduction.zip",
    "LICENSE", "RIGHTS.md",
]
GUIDE = f"""# Proofs, programs and saved checks

The evidence tree is fixed at {BASE}/tree/{EVIDENCE}.
Start with research/phase-ten/成果总表.md and the three closeout registers under
research/phase-ten/verification. They match the statements to proof notes,
commands, saved arithmetic results, independent project reviews and open bounds.
The archive retains the original directory structure. The version 4 ordinary
partition reproduction ZIP includes the earlier prefix and row-count certificates.
The complete source-only Lean archive has its own pinned environment, replay
driver and per-block receipts at {BASE}/releases/tag/row18420-kernel-v1.0.0.
Its 35 MB of source is distributed separately. The project papers and the
original portions of the software carry the terms specified in RIGHTS.md.
External programs retain their own notices. The project director is Chengyi
Fang. AI systems developed and reviewed the new proofs and programs under his
direction. He has not independently verified the mathematical proofs.
"""

def write_zip(path, members):
    with ZipFile(path, "w") as out:
        for name, data in sorted(members.items()):
            info = ZipInfo(name, date_time=(2026, 12, 3, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=4)

def evidence_zip(path):
    raw = subprocess.check_output(["git", "archive", "--format=tar", EVIDENCE, "--", *EVIDENCE_PATHS], cwd=ROOT)
    members = {"READ-ME.md": GUIDE.encode()}
    with tarfile.open(fileobj=BytesIO(raw)) as tar:
        for item in tar:
            if not item.isfile() or item.name.endswith(("mac-panic-extract.json", "resource-incident.md")):
                continue
            members[item.name] = tar.extractfile(item).read()
    members["CONTENTS.sha256"] = "".join(
        f"{sha256(data).hexdigest()}  {name}\n" for name, data in sorted(members.items())
    ).encode()
    write_zip(path, members)

def sources(files):
    return {Path(file).name: (ROOT / file).read_bytes() for file in files}

def package(tag, out, evidence):
    title, main, slug, inputs, companions = FAMILIES[tag]
    dest = out / tag
    dest.mkdir(parents=True, exist_ok=True)
    assets = []
    def asset(name):
        path = dest / name
        assets.append(path)
        return path
    for stem in (main, *companions):
        pdf = (ROOT / stem).with_suffix(".pdf")
        if pdf.read_bytes()[:5] != b"%PDF-":
            raise ValueError(f"invalid manuscript: {pdf}")
        shutil.copyfile(pdf, asset(pdf.name))
    write_zip(asset(slug + "-source.zip"), sources((main + ".tex", *inputs)))
    if companions:
        write_zip(asset(slug + "-proof-sources.zip"), sources(tuple(x + ".tex" for x in companions)))
    shutil.copyfile(evidence, asset(slug + "-reproduction.zip"))
    version = tag.rsplit("-v", 1)[1]
    citation = (
        "@unpublished{fang2026" + slug.replace("-", "") + ",\n"
        "  author = {Fang, Chengyi},\n  title = {{" + title + "}},\n"
        "  year = {2026},\n  note = {Version " + version + "},\n"
        "  url = {" + BASE + "/releases/tag/" + tag + "}\n}\n"
    )
    asset("citation.bib").write_text(citation)
    checksums = "".join(f"{sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in sorted(assets))
    (dest / "SHA256SUMS").write_text(checksums)
    with ZipFile(dest / (slug + "-source.zip")) as src:
        assert src.testzip() is None and Path(main).with_suffix(".tex").name in src.namelist()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    evidence = args.out / "phase-closeout-evidence.zip"
    evidence_zip(evidence)
    for tag in FAMILIES:
        package(tag, args.out, evidence)

if __name__ == "__main__":
    main()
