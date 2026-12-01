"""Build and run bounded native free-central height batches under the worker limits."""

import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, required=True)
    parser.add_argument("--last", type=int, required=True)
    parser.add_argument("--batch", type=int, default=24)
    parser.add_argument("--density", type=int, default=4)
    parser.add_argument("--band", nargs=2, type=int, metavar=("LEFT64","RIGHT64"))
    args = parser.parse_args()
    require_worker()
    if not (26 <= args.first <= args.last <= 749 and args.batch >= 1 and 2 <= args.density <= 16):
        parser.error("require 26 <= first <= last <= 749, positive batch, and density 2..16")
    if args.band and not (32 <= args.band[0] < args.band[1] <= 63 and args.density >= 3):
        parser.error("upper bands require 32 <= left < right <= 63 in sixty-fourths and density >=3")
    with tempfile.TemporaryDirectory() as scratch:
        binary = Path(scratch)/"free-central"
        subprocess.run(["c++", "-std=c++17", "-O2", str(Path(__file__).with_suffix(".cpp")),
                        "-o", str(binary)], check=True)
        for start in range(args.first, args.last+1, args.batch):
            end = min(args.last, start+args.batch-1)
            command = [str(binary),str(start),str(end),str(args.density)]
            if args.band:
                command.extend(map(str,args.band))
            subprocess.run(command, check=True)


if __name__ == "__main__":
    main()
