"""Assemble the source-only row certificate from the actual generated modules."""
import argparse
import ast
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
NINE = REPO / "research/phase-nine/lean"
TEN = REPO / "research/phase-ten/lean"
EVIDENCE = TEN.parent / "verification"
FORMAL = REPO / "formal"
IMPORT = re.compile(rb"^(?:(?:public|meta|private) )*import(?: all)? ([A-Za-z0-9_.]+)\s*$", re.M)


def source_archive(generated, output):
    ast_tree = ast.parse((TEN / "replay_row18420.py").read_text())
    audit = next(ast.literal_eval(node.value).encode() for node in ast_tree.body
                 if isinstance(node, ast.Assign) and
                 any(isinstance(t, ast.Name) and t.id == "EXTERNAL_TYPES" for t in node.targets))
    data = {}
    order = []
    used = set()

    def visit(name):
        if name in used:
            return
        used.add(name)
        path = Path(*name.split(".")).with_suffix(".lean")
        if name == "AuditRow18420":
            contents = audit
        else:
            source = next((d / path for d in (TEN, NINE, generated, FORMAL) if (d / path).is_file()), None)
            if source is None:
                raise ValueError(f"Missing local module: {name}")
            contents = source.read_bytes()
        for module in IMPORT.findall(contents):
            dep = module.decode()
            if dep.split(".")[0] not in {"Mathlib", "Init", "Std", "Lean", "Batteries", "Qq", "Aesop"}:
                visit(dep)
        data["src/" + path.as_posix()] = contents
        order.append(name)

    visit("AuditRow18420")
    receipts = json.loads((EVIDENCE / "lean-all-blocks.json").read_text())
    for family, count in (("Check", 288), ("InputCheck", 23), ("Square", 46)):
        observed = {r["name"] for r in receipts[family]["receipts"]}
        required = {family + str(i) for i in range(count)}
        if observed != required or not required.issubset(used):
            raise ValueError(f"Missing or unreferenced raw checks in {family}")
    for name in ("lean-all-blocks.json", "lean-original-row.json", "lean-independent-row.log"):
        data["evidence/" + name] = (EVIDENCE / name).read_bytes()
    for name in ("lean-toolchain", "lake-manifest.json"):
        data[name] = (FORMAL / name).read_bytes()
    # Retain the package name recorded in the original pinned manifest.
    data["lakefile.toml"] = b'name = "mathlab"\nversion = "0.1.0"\n\n[[require]]\nname = "mathlib"\ngit = "https://github.com/leanprover-community/mathlib4.git"\nrev = "v4.35.0"\n'
    for name in ("README.md", "verify.py"):
        data[name] = (HERE / name).read_bytes()
    data["LICENSE"] = (REPO / "LICENSE").read_bytes()
    data["inputs.json"] = (json.dumps({
        "build_order": order,
        "sha256": {k: hashlib.sha256(v).hexdigest() for k, v in sorted(data.items())}
    }, indent=2) + "\n").encode()
    tmp = output.with_suffix(".partial")
    with ZipFile(tmp, "w") as arc:
        for name, value in sorted(data.items()):
            item = ZipInfo("row18420-kernel/" + name, (2026, 12, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            arc.writestr(item, value, compress_type=ZIP_DEFLATED, compresslevel=1)
    tmp.replace(output)
    print(f"{len(order)} Lean modules; {len(data)} files; {output.stat().st_size} bytes")
    print(hashlib.sha256(output.read_bytes()).hexdigest(), output.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("generated", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    source_archive(args.generated, args.output)
