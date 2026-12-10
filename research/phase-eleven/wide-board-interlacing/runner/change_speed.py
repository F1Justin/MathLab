"""Scout one changed speed with simultaneous retiming of the other phases."""
from bisect import insort
from fractions import Fraction
from pathlib import Path
import subprocess
import sys

stage = Path(__file__).resolve().parent
sys.path.insert(0, str(stage.parents[2] / "phase-eleven/runner"))
from verify_cover import gaps, load_tracks


def phase_regions(holes, speed, radius):
    regions = [(Fraction(0), Fraction(1))]
    for a, b in holes:
        length = 2 * radius - speed * (b - a)
        if length < 0:
            return []
        start = (-speed * a - radius) % 1
        end = start + length
        allowed = [(start, min(end, 1))]
        if end >= 1:
            allowed.append((0, end - 1))
        regions = [
            (max(a, c), min(b, d))
            for a, b in regions for c, d in allowed
            if max(a, c) <= min(b, d)
        ]
        if not regions:
            return []
    return regions


def uncovered(tracks, r):
    arcs = []
    for v, p in tracks:
        p = float(p % 1)
        for k in range(v + 2):
            a, b = (k - p - r) / v, (k - p + r) / v
            if a < 1 and b > 0:
                arcs.append((max(a, 0), min(b, 1)))
    end = 0.0
    total = maximum = 0.0
    count = 0
    for a, b in sorted(arcs):
        if a > end:
            count += 1
            maximum = max(maximum, a - end)
            total += a - end
        end = max(end, b)
    if end < 1:
        count += 1
        maximum = max(maximum, 1 - end)
        total += 1 - end
    return total, maximum, count


def suggest(tracks, radius, width, speed_bound, limit):
    original = {v for v, _ in tracks}
    proposals = []
    survivors = skipped = 0
    for i, (removed, _) in enumerate(tracks):
        remainder = tracks[:i] + tracks[i+1:]
        holes = gaps(remainder, radius + width)
        if not holes:
            skipped += 1
            continue
        holes.sort(key=lambda pair: pair[0]-pair[1])
        upper_speed = min(speed_bound, int(2 * radius / (holes[0][1] - holes[0][0])))
        for speed in range(1, upper_speed+1):
            if speed in original:
                continue
            for a, b in phase_regions(holes, speed, radius):
                phase = (a + b) / 2 % 1
                result = remainder + [(speed, phase)]
                score = uncovered(result, float(radius))
                survivors += 1
                insort(proposals, (score, removed, speed, phase, result))
                if len(proposals) > limit:
                    proposals.pop()
    return proposals, survivors, skipped


def main():
    root = Path.cwd()
    executable = root / "box_chain"
    for name in sys.argv[1:]:
        seed = root.parent / "phase-eleven-01a25b36" / name
        tracks = load_tracks(seed)
        radius = Fraction(1, len(tracks) + 1) - Fraction(1, 10**11)
        for ratio in (Fraction(1, 10), Fraction(3, 10)):
            width = radius * ratio
            proposals, survivors, skipped = suggest(tracks, radius, width,
                                                    2*max(v for v, _ in tracks), 8)
            print("SCREEN", name, ratio, "surviving phases", survivors,
                  "deletions without an expanded gap", skipped, flush=True)
            for rank, (score, old, new, phase, proposal) in enumerate(proposals, 1):
                src = root / f"replacement-{seed.stem}-{rank}.txt"
                out = root / f"replacement-out-{seed.stem}-{rank}.txt"
                src.write_text("".join(f"{v} {float(p%1):.17g}\n" for v, p in proposal))
                print("RETIME", old, new, str(phase), score, flush=True)
                try:
                    run = subprocess.run([
                        str(executable), str(src), str(out), str(float(radius)), str(float(width)),
                        "1500", "2000",
                    ], timeout=12, check=False)
                except subprocess.TimeoutExpired:
                    print("scout=timeout", flush=True)
                    continue
                if run.returncode == 0:
                    audit = Fraction(1, len(tracks) + 1) - Fraction(1, 2 * 10**11)
                    if not gaps(load_tracks(out), audit):
                        receipt = root / f"strict-replacement-{len(tracks)}.txt"
                        out.replace(receipt)
                        print("STRICT", audit, receipt, flush=True)
                        return
                    print("candidate rejected by rational verifier", flush=True)


if __name__ == "__main__":
    main()
