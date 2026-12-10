"""Replay the rational gap witnesses for adding an 84th runner."""

from fractions import Fraction
import json
from math import lcm
from pathlib import Path


def read_json(path):
    return json.loads(path.read_text())


def allows_phase(speed, gaps, radius, period):
    left = right = None
    for a, b in gaps:
        start = (-speed * a - radius) % period
        length = 2 * radius - speed * (b - a)
        if length < 0:
            return False
        if left is None:
            left, right = start, start + length
            continue
        start = left + (start - left) % period
        if start - period + length >= left:
            start -= period
        left, right = max(left, start), min(right, start + length)
        if left > right:
            return False
    return True


def main():
    stage = Path(__file__).resolve().parents[1]
    certificate = read_json(stage / "verification/frozen-addition-84.json")
    frozen = read_json(stage.parent.parent / "phase-eleven/row-cones-and-runner-thresholds/verification/runner/fixed-public-deletions-58.json")
    assert certificate["source_commit"] == frozen["source_commit"]
    radius = Fraction(certificate["radius"])
    enlarged = radius + Fraction(certificate["survivor_half_width"])
    assert radius == Fraction(1, certificate["target_count"] + 1)

    for case in certificate["cases"]:
        tracks = [(v, Fraction(p)) for v, p in frozen["cases"][case["source"]]["tracks"]]
        assert len(tracks) == certificate["target_count"] - 1
        used = {v for v, _ in tracks}
        assert len(used) == len(tracks)
        gaps = [tuple(map(Fraction, interval)) for interval in case["residual_witness_intervals"]]
        for a, b in gaps:
            assert a < b
            for speed, phase in tracks:
                left, right = speed * a + phase, speed * b + phase
                lap = left // 1
                assert lap + enlarged <= left < right <= lap + 1 - enlarged
        cap = (2 * radius) // max(b - a for a, b in gaps)
        assert cap == case["speed_cap"]
        period = lcm(radius.denominator, *(p.denominator for gap in gaps for p in gap))
        scaled = [(int(a * period), int(b * period)) for a, b in gaps]
        trials = 0
        for speed in range(1, cap + 1):
            if speed not in used:
                trials += 1
                assert not allows_phase(speed, scaled, int(radius * period), period)
        print(json.dumps({"source": case["source"], "gaps": len(gaps), "speed_cap": cap, "trials": trials}))


if __name__ == "__main__":
    main()
