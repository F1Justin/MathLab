"""Re-elaborate the original row with either verified packets or a full source rebuild."""
import argparse
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
NINE = HERE.parents[1] / "phase-nine"
FORMAL = HERE.parents[2] / "formal"
sys.path.insert(0, str(NINE))
from compute_guard import require_worker

TERMINAL = "Row18420PureKernel"
RAW = re.compile(r"(?:(?:Check|InputCheck|Square)\d+|Row18420Terminal)")
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
EXTERNAL_TYPES = """
import Row18420PureKernel

example :
    let f := PartitionCounterexample.polynomial (PartitionCounterexample.coefficients 18420)
    let t : ℝ := (-60293 : ℝ)/125000
    f.derivative.eval t ^ 2 < f.eval t * f.derivative.derivative.eval t :=
  MathLab.PhaseTen.Counterexample.row18420_laguerre

private theorem externalCoefficientType (n : ℕ) :
    (¬ (PartitionCounterexample.polynomial (PartitionCounterexample.coefficients n)).Splits) =
    (¬ (PartitionCounterexample.polynomial
      ((List.range (n/9+1)).map (MathLab.PhaseNine.Partitions.coefficient n 9))).Splits) :=
  congrArg (fun cs : List ℕ => ¬ (PartitionCounterexample.polynomial cs).Splits)
    (MathLab.PhaseNine.Partitions.executable_labelled_counts n)

example : ¬ (PartitionCounterexample.polynomial
    ((List.range (18420/9+1)).map
      (MathLab.PhaseNine.Partitions.coefficient 18420 9))).Splits :=
  (externalCoefficientType 18420).mp MathLab.PhaseTen.Counterexample.row18420_not_splits
"""


def run(args, env=None):
    subprocess.run(list(map(str, args)), check=True, env=env)


def protected_lean(executable, flags):
    require_worker()
    if "-o" in flags:
        module = Path(flags[flags.index("-o") + 1]).stem
        if RAW.fullmatch(module):
            raise SystemExit(f"{module} needs a new raw kernel check. Restore its matching "
                             "checkpoint or choose --from-sources for a serial rebuild.")
    os.execv(executable, [executable, *flags])


def compiler_env(folder, prior, args):
    paths = [folder, prior]
    if args.formal_objects:
        paths.append(args.formal_objects.resolve())
    if args.mathlib:
        lib = args.mathlib.resolve()
        paths.append(lib / ".lake/build/lib/lean")
        paths.extend(sorted(lib.parent.glob("*/.lake/build/lib/lean")))
        paths.extend(sorted((lib / ".lake/packages").glob("*/.lake/build/lib/lean")))
    paths.extend(p for p in os.environ.get("LEAN_PATH", "").split(os.pathsep) if p)
    return dict(os.environ, LEAN_PATH=os.pathsep.join(dict.fromkeys(map(str, paths))),
                LEAN_NUM_THREADS="1", OMP_NUM_THREADS="1", FLINT_NUM_THREADS="1")


def build(lean, folder, modules, args, env, prior=None):
    cmd = [sys.executable, HERE / "build_packets.py", "--lean", lean, "--dir", folder]
    if args.memory_mb:
        cmd.extend(["--memory-mb", str(args.memory_mb)])
    if prior:
        cmd.extend(["--phase-nine-objects", prior])
    if args.mathlib:
        cmd.extend(["--mathlib", args.mathlib])
    run([*cmd, *modules], env)


def prepare_sources(lean, folder, prior, args, env):
    if args.formal_objects is None:
        own = folder / "owning-objects"
        out = own / "MathLab/PartitionCounterexample"
        out.mkdir(parents=True, exist_ok=True)
        env["LEAN_PATH"] = str(own) + os.pathsep + env["LEAN_PATH"]
        for name in ("Arithmetic", "RealZeroTests", "Recurrence", "Horner"):
            source = FORMAL / "MathLab/PartitionCounterexample" / (name + ".lean")
            run([lean, "-j1", *lean_budget(args), "--root=" + str(FORMAL),
                 "-o", out / (name + ".olean"), source], env)
    if args.phase_nine_objects is None:
        prior.mkdir(parents=True, exist_ok=True)
        for name in ("PartitionBridge", "ScalarBridge", "ScalarResidual",
                     "MarkedScalar", "MarkedJets", "OriginalJet"):
            shutil.copyfile(NINE / "lean" / (name + ".lean"), prior / (name + ".lean"))
        build(lean, prior, ["OriginalJet"], args, env)
    tape = args.tape or folder / "row18420-proposal.hex.gz"
    if not tape.is_file():
        if args.tape:
            raise SystemExit(f"Requested proposal does not exist: {tape}")
        run([sys.executable, NINE / "lean/egf_residual.py", "--write-tape", tape], env)
    env.pop("MATHLAB_PACKET_SELECTION", None)
    run([sys.executable, HERE / "row_witness.py", tape, "--lean-inputs", folder], env)
    for script in ("gather_packets.py", "gather_squares.py"):
        run([sys.executable, HERE / script, folder], env)

def lean_budget(args):
    return ["-M", str(args.memory_mb)] if args.memory_mb else []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dir", required=True, type=Path, help="generated checkpoint directory on Kanako /data")
    parser.add_argument("--lean", default="lean", help="owning Lean 4.35.0 executable")
    parser.add_argument("--mathlib", type=Path, help="owning mathlib project with compiled objects")
    parser.add_argument("--formal-objects", type=Path, help="owning formal/.lake/build/lib/lean")
    parser.add_argument("--phase-nine-objects", type=Path, help="objects containing OriginalJet and its imports")
    parser.add_argument("--memory-mb", type=int, help="optional Lean heap quota inside the required host cgroup")
    parser.add_argument("--from-sources", action="store_true",
                        help="emit all inputs and permit serial kernel rebuilding of missing or changed raw blocks")
    parser.add_argument("--tape", type=Path, help="optional existing phase-nine proposal for --from-sources")
    args = parser.parse_args()
    require_worker()
    folder = args.dir.resolve()
    if Path("/data") not in folder.parents or (args.memory_mb is not None and args.memory_mb <= 0):
        parser.error("Use a directory below /data and a positive Lean allocation budget.")
    if args.tape and not args.from_sources:
        parser.error("--tape supplies source generation and requires --from-sources.")
    lean = shutil.which(args.lean)
    if lean is None:
        parser.error(f"Lean executable not found: {args.lean}")
    version = subprocess.check_output([lean, "--version"], text=True).strip()
    if "version 4.35.0," not in version:
        parser.error(f"Expected Lean 4.35.0. Found {version}")
    if not folder.is_dir() and not args.from_sources:
        parser.error("The generated checkpoint directory is missing.")
    folder.mkdir(parents=True, exist_ok=True)
    prior = (args.phase_nine_objects or folder / "phase-nine-objects").resolve()
    env = compiler_env(folder, prior, args)
    own = folder / "owning-objects"
    if not args.from_sources and not args.formal_objects and own.is_dir():
        env["LEAN_PATH"] = str(own) + os.pathsep + env["LEAN_PATH"]
    if args.from_sources:
        prepare_sources(lean, folder, prior, args, env)
    with tempfile.TemporaryDirectory(prefix="row18420-review-", dir=folder) as tmp:
        work = Path(tmp)
        frontend = lean
        if not args.from_sources:
            frontend = work / "checkpoint-lean"
            command = shlex.join([sys.executable, str(Path(__file__).resolve()), "--protected-lean", lean])
            frontend.write_text('#!/bin/sh\nexec ' + command + ' "$@"\n')
            frontend.chmod(0o700)
        build(frontend, folder, [TERMINAL], args, env, prior)
        flags = [lean, "-j1", *lean_budget(args)]
        cmd = [*flags, "--root=" + str(HERE), "-o", str(work / (TERMINAL + ".olean")),
               str(HERE / (TERMINAL + ".lean"))]
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
        print(proc.stdout, end="", flush=True)
        proc.check_returncode()
        for name in ("row18420_laguerre", "row18420_not_splits"):
            full = "MathLab.PhaseTen.Counterexample." + name
            result = re.search(re.escape("'" + full + "' depends on axioms:") + r"\s*\[([^\]]*)\]", proc.stdout)
            if result is None or {s.strip() for s in result[1].split(",")} != AXIOMS:
                raise SystemExit(f"Unexpected kernel axiom output for {full}")
        review = work / "ReviewOriginalRow.lean"
        review.write_text(EXTERNAL_TYPES)
        check_env = dict(env, LEAN_PATH=str(work) + os.pathsep + env["LEAN_PATH"])
        run([*flags, "--root=" + str(work), "-o", work / "ReviewOriginalRow.olean", review], check_env)
        print("Exact rational mark and labelled-partition coefficient type checked.", flush=True)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--protected-lean"]:
        protected_lean(sys.argv[2], sys.argv[3:])
    else:
        main()
