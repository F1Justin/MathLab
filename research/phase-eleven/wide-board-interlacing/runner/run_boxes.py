"""Bracket near-threshold phases with the box-chain scout; verify successes."""

from fractions import Fraction
import glob
from pathlib import Path
import subprocess
import sys
import time

root = Path.cwd()
previous = root.parent / "phase-eleven-01a25b36"
stage = root / "publication/main/research/phase-eleven/wide-board-interlacing/runner"
sys.path.insert(0, str(previous / "publication/main/research/phase-eleven/runner"))
from verify_cover import gaps, load_tracks


def main():
    executable = root / "box_chain"
    subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                    str(stage / "box_chain.cpp"), "-o", str(executable)], check=True)
    sizes = [84, 81, 94, 62, 58, 85, 86] if len(sys.argv) == 1 else [int(n) for n in sys.argv[1:]]
    now = time.time()
    for n in sizes:
        cases = sorted(Path(path) for path in glob.glob(str(previous / f"best-{n}-*.txt")))
        for path in [previous / f"exact-polished-{n}.json", previous / f"polished-{n}.json"]:
            if path.is_file():
                cases.insert(0, path)
        if not cases:
            raise ValueError(f"missing seed for {n}")
        best = None
        for case in cases:
            tracks = load_tracks(case)
            radius = Fraction(1, n + 1) - Fraction(1, 10**11)
            label = case.stem
            exact_input = root / f"box-input-{label}.txt"
            exact_input.write_text("".join(f"{v} {float(s%1):.17g}\n" for v, s in tracks))
            print("SEED", label, "nominal holes", len(gaps(tracks, radius)), flush=True)
            for ratio in [Fraction(1, 100), Fraction(1,20), Fraction(3,20),
                          Fraction(3,10), Fraction(1,2), Fraction(7,10)]:
                out = root / f"box-out-{label}.txt"
                print("BOX", n, label, str(ratio), flush=True)
                try:
                    run = subprocess.run([str(executable), str(exact_input), str(out),
                                          str(float(radius)), str(float(radius*ratio)),
                                          "1500", "2000"], timeout=16, check=False)
                except subprocess.TimeoutExpired:
                    print("scout=timeout", flush=True)
                    continue
                if run.returncode != 0:
                    continue
                audit = Fraction(1, n + 1) - Fraction(1, 2*10**11)
                holes = gaps(load_tracks(out), audit)
                if holes:
                    print("candidate rejected", len(holes), flush=True)
                    continue
                best = root / f"strict-box-{n}.txt"
                out.replace(best)
                print("STRICT", n, str(audit), str(best), flush=True)
                break
            if best is not None:
                break
    print("elapsed", round(time.time()-now, 2), flush=True)


if __name__ == "__main__":
    main()
