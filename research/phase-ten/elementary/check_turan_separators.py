"""Certify the full fourth-threshold pencil on 0<d<=strength using ordinary-row separators."""
import argparse
from collections import deque
from contextlib import nullcontext
import gzip
import json
from math import comb, isfinite
from pathlib import Path
import sys

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[2] / "phase-nine"))
from compute_guard import require_worker

if __name__ == "__main__":
    require_worker()

sys.path.insert(0, str(HERE.parents[3] / "snapshot" / "research" / "partitions"))
from bracket_interlacing import certify, isolate_seed, predict
from flint import arb, arb_poly, ctx, fmpz_poly


def ordinary_rows(last):
    t = fmpz_poly([0, 1])
    rows = deque([fmpz_poly([1])], maxlen=7)
    for size in range(1, last + 1):
        n = size - 1
        p = rows[-1]
        q = p + t*p.derivative()
        if n >= 1:
            q += n*rows[-2]
        if n >= 2:
            q += comb(n, 2)*rows[-3]
        if n >= 3:
            q += comb(n, 3)*t*rows[-4]
        rows.append(q)
        if size >= 7:
            yield size, rows[-1], rows[-4], rows[-7]


def check_points(size, A, B, F, points):
    degree = size // 4
    if A.degree() != degree or len(points) != degree:
        raise ValueError(f"degree or separator count at row {size}")
    if any(not isfinite(q) or q >= 0 for q in points):
        raise ValueError(f"invalid dyadic separator at row {size}")
    if any(x >= y for x, y in zip(points, points[1:])):
        raise ValueError(f"unordered separators at row {size}")
    if A[0] <= 0 or B[0] <= 0 or F[0] <= 0:
        raise ArithmeticError(f"nonpositive endpoint at row {size}")
    failing_rank = None
    for bits in (max(160, degree+96), 2*degree+192, 4*degree+300):
        with ctx.workprec(bits):
            polynomials = [arb_poly(p) for p in (A, B, F)]
            for i, q in enumerate(points, 1):
                x = arb(q)               # exact binary64 dyadic
                sign = 1 if (degree-i) % 2 == 0 else -1
                if not (-sign*polynomials[0](x) > 0 and
                        sign*polynomials[1](x) > 0 and
                        sign*polynomials[2](x) > 0):
                    failing_rank = i
                    break
            else:
                return
    raise ArithmeticError(f"strict signs undecided or false at row {size}, rank {failing_rank}")


def read_seeds(path, first):
    rows = deque(maxlen=8)
    with gzip.open(path, "rt") as witness:
        for line in witness:
            number, *values = line.split()
            size = int(number)
            if first-8 <= size < first:
                points = [float.fromhex(q) for q in values]
                if len(points) != size//4 or any(not isfinite(q) or q >= 0 for q in points):
                    raise ValueError(f"invalid prediction seeds at row {size}")
                rows.append((size, points))
    if [n for n, _ in rows] != list(range(first-8, first)):
        raise ValueError("seed file must include the eight rows immediately before --first")
    return deque((points for _, points in rows), maxlen=8)


def save_chunk(directory, rows, strength):
    first, last = rows[0][0], rows[-1][0]
    path = directory / f"separators-d{strength}-{first}-{last}.txt.gz"
    tmp = path.with_suffix(".partial")
    with gzip.open(tmp, "wt") as witness:
        for _, line in rows:
            witness.write(line)
    tmp.replace(path)
    rows.clear()


def run(args):
    if not 7 <= args.first <= args.last or args.strength < 1 or args.chunk_size < 8:
        raise ValueError("require 7 <= first <= last, positive strength, and chunk size >= 8")
    if args.replay and (args.write or args.checkpoint_dir or args.seed):
        raise ValueError("choose either generation or replay")
    if args.replay_subset and not args.replay:
        raise ValueError("--replay-subset needs a replay file")
    if args.write and args.seed and args.write.resolve() == args.seed.resolve():
        raise ValueError("seed and output must be different files")
    if args.first > 7 and not (args.seed or args.replay):
        raise ValueError("a resumed generation needs eight prior prediction rows in --seed")
    centers = read_seeds(args.seed, args.first) if args.seed else deque(maxlen=8)
    if args.checkpoint_dir:
        args.checkpoint_dir.mkdir(parents=True, exist_ok=True)
    stream = gzip.open(args.write, "wt") if args.write else (
        gzip.open(args.replay, "rt") if args.replay else nullcontext(None)
    )
    t = fmpz_poly([0, 1])
    chunk = []
    tested = 0
    with stream as witness:
        for size, A, B, C in ordinary_rows(args.last):
            if size < args.first:
                continue
            F = B-args.strength*(1-t)*C
            if args.replay:
                line = witness.readline().split()
                if size == args.first and args.replay_subset:
                    while line and int(line[0]) < size:
                        line = witness.readline().split()
                if not line or int(line[0]) != size:
                    raise ValueError(f"missing witness row {size}")
                points = [float.fromhex(x) for x in line[1:]]
            else:
                if len(centers) < 8 or A.degree() < 12:
                    values, bounds = isolate_seed(A)
                else:
                    guesses = predict(centers[0], centers[4], A.degree())
                    values, bounds, _ = certify(A, guesses)
                centers.append(values)
                points = [left for left, _ in bounds]
            check_points(size, A, B, F, points)
            tested += len(points)
            if args.write or args.checkpoint_dir:
                line = " ".join([str(size), *(q.hex() for q in points)]) + "\n"
                if args.write:
                    witness.write(line)
                if args.checkpoint_dir:
                    chunk.append((size, line))
                    if len(chunk) == args.chunk_size or size == args.last:
                        save_chunk(args.checkpoint_dir, chunk, args.strength)
        if args.replay and not args.replay_subset and witness.read().strip():
            raise ValueError("witness contains rows past the declared endpoint")
    return {"first": args.first, "last": args.last, "strength": args.strength,
            "ordinary_root_separators": tested, "replay": bool(args.replay),
            "method": "outward-rounded signs of exact integer A,B,F at dyadic left separators"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, default=7)
    parser.add_argument("--last", type=int, required=True)
    parser.add_argument("--strength", type=int, default=1)
    parser.add_argument("--write", type=Path)
    parser.add_argument("--replay", type=Path)
    parser.add_argument("--replay-subset", action="store_true",
                        help="verify a declared subrange of a larger witness file")
    parser.add_argument("--seed", type=Path)
    parser.add_argument("--checkpoint-dir", type=Path)
    parser.add_argument("--chunk-size", type=int, default=32)
    print(json.dumps(run(parser.parse_args()), sort_keys=True))
