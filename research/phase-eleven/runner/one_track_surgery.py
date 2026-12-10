"""Decide all positive speeds and real phases for a single replacement."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path

from verify_cover import gaps, load_tracks


def allowed_phase(speed, radius, holes):
    allowed = [(Q(0), Q(1))]
    for left, right in holes:
        width = 2*radius - speed*(right-left)
        if width < 0:
            return None
        lo = (-speed*left-radius) % 1
        hi = lo + width
        if hi >= 1:
            pieces = [(lo, Q(1)), (Q(0), hi-1)]
        elif lo == 0:
            pieces = [(lo, hi), (Q(1), Q(1))]
        else:
            pieces = [(lo, hi)]
        allowed = [(max(a, c), min(b, d)) for a, b in allowed for c, d in pieces
                   if max(a, c) <= min(b, d)]
        if not allowed:
            return None
    a, b = allowed[0]
    return ((a+b)/2) % 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--radius", type=Q)
    args = parser.parse_args()
    original = load_tracks(args.input)
    n = len(original)
    radius = args.radius or Q(200, 200*(n+1)+1)
    if not 0 < radius < Q(1, 4):
        parser.error("radius must be in (0,1/4)")
    excluded = 0
    highest_cap = 0
    for i in range(n):
        base = original[:i] + original[i+1:]
        used = {v for v, _ in base}
        holes = sorted(gaps(base, radius), key=lambda t: t[0]-t[1])
        if holes:
            cap = int(2*radius/(holes[0][1]-holes[0][0]))
            choices = (v for v in range(1, cap+1) if v not in used)
        else:
            cap = n
            choices = (next(v for v in range(1, n+1) if v not in used),)
        highest_cap = max(highest_cap, cap)
        for v in choices:
            phase = allowed_phase(v, radius, holes)
            if phase is None:
                excluded += 1
                continue
            tracks = base + [(v, phase)]
            if gaps(tracks, radius):
                raise ArithmeticError("independent exact interval check failed")
            args.output.write_text(json.dumps({"n": n, "radius": str(radius),
                                              "runners": [[w, str(s)] for w, s in tracks]}, indent=2) + "\n")
            print(json.dumps({"n": n, "radius": str(radius), "removed": original[i][0],
                              "added": v, "found": True, "strict": radius < Q(1, n+1)}))
            return
    print(json.dumps({"n": n, "radius": str(radius), "found": False, "removed_cases": n,
                      "excluded_speed_cases": excluded, "highest_cap": highest_cap}))


if __name__ == "__main__":
    main()
