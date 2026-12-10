"""Check closed rational arc coverage at a radius strictly below the target."""
import argparse
from fractions import Fraction
import json
from pathlib import Path


def gaps(tracks, radius):
    intervals = []
    for v, phase in tracks:
        phase %= 1
        for k in range(v + 2):
            left = (k - phase - radius) / v
            right = (k - phase + radius) / v
            if left < 1 and right > 0:
                intervals.append((max(0, left), min(1, right)))
    uncovered = []
    end = Fraction(0)
    for left, right in sorted(intervals):
        if left > end:
            uncovered.append((end, left))
        end = max(end, right)
    if end < 1:
        uncovered.append((end, Fraction(1)))
    return uncovered


def load_tracks(path):
    if path.suffix == ".json":
        data = json.loads(path.read_text())
        if "runners" in data:
            tracks = [(v, Fraction(s)) for v, s in data["runners"]]
        else:
            tracks = [(v, Fraction(s, data["shift_den"]))
                      for v, s in zip(data["speeds"], data["shift_num"], strict=True)]
        if len(tracks) != data["n"]:
            raise ValueError("runner count disagrees with the certificate")
    else:
        tracks = [(int(v), Fraction(s))
                  for v, s in (line.split() for line in path.read_text().splitlines())]
    if not tracks or any(type(v) is not int or v <= 0 for v, _ in tracks):
        raise ValueError("speeds must be positive integers")
    if len({v for v, _ in tracks}) != len(tracks):
        raise ValueError("speeds must be distinct")
    return tracks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--radius", type=Fraction)
    parser.add_argument("--attained-at", type=Fraction)
    args = parser.parse_args()
    tracks = load_tracks(args.input)
    n = len(tracks)
    radius = args.radius if args.radius is not None else Fraction(200, 200 * (n + 1) + 1)
    if not 0 < radius <= Fraction(1, n + 1):
        parser.error("radius must be positive and at most the conjectured threshold")
    holes = gaps(tracks, radius)
    result = {"n": n, "radius": str(radius), "gap_count": len(holes),
              "strict_counterexample": not holes and radius < Fraction(1, n + 1),
              "uncovered_time": float(sum(b - a for a, b in holes))}
    if args.attained_at is not None:
        positions = [v * args.attained_at + phase for v, phase in tracks]
        clearance = min(abs(x - round(x)) for x in positions)
        result["attained_radius"] = not holes and clearance == radius
        result["attained_at"] = str(args.attained_at)
    if holes:
        a, b = max(holes, key=lambda pair: pair[1] - pair[0])
        result["longest_gap"] = [str(a), str(b)]
    print(json.dumps(result))
    return int(not (result["strict_counterexample"] or result.get("attained_radius")))


if __name__ == "__main__":
    raise SystemExit(main())
