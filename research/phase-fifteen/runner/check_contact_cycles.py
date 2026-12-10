"""Verify coverage and the opposite contacts with exact rational arithmetic."""

from fractions import Fraction
import json
from math import lcm
from pathlib import Path


def circle_intervals(tracks, radius):
    widths = [(speed, phase, radius / speed) for speed, phase in tracks]
    periods = [
        (speed * lcm(phase.denominator, radius.denominator))
        for speed, phase, _ in widths
    ]
    period = lcm(*periods)
    intervals = []
    for speed, phase, width in widths:
        left = int(((-phase / speed - width) % 1) * period)
        length = int(2 * width * period)
        step = period // speed
        for lap in range(speed):
            start = (left + lap * step) % period
            end = start + length
            intervals.append((start, min(end, period)))
            if end > period:
                intervals.append((0, end - period))
    return period, sorted(intervals)


def main():
    certificate = Path(__file__).resolve().parents[1] / "verification/runner-chain-radii.json"
    for case in json.loads(certificate.read_text())["cases"]:
        tracks = [(v, Fraction(phase)) for v, phase in case["runners"]]
        count = case["n"]
        radius = Fraction(case["radius"])
        assert len(tracks) == len({v for v, _ in tracks}) == count
        assert all(v > 0 and 0 <= phase < 1 for v, phase in tracks)
        assert radius > Fraction(1, count + 1)

        period, intervals = circle_intervals(tracks, radius)
        rightmost = 0
        for start, end in intervals:
            assert start <= rightmost
            rightmost = max(rightmost, end)
        assert rightmost == period

        ends_and_starts = set()
        for meeting in case["meetings"]:
            time = Fraction(meeting["time"])
            positions = {v: (v * time + phase) % 1 for v, phase in tracks}
            assert all(radius <= position <= 1 - radius for position in positions.values())
            endings = [v for v in positions if positions[v] == radius]
            starts = [v for v in positions if positions[v] == 1 - radius]
            pair = meeting["ends"], meeting["starts"]
            assert endings == [pair[0]] and starts == [pair[1]]
            ends_and_starts.add(pair)
        assert len(ends_and_starts) == 2
        assert all((starts, ends) in ends_and_starts for ends, starts in ends_and_starts)
        print(json.dumps({"case": case["key"], "radius": str(radius), "exposed_contacts": len(case["meetings"])}))


if __name__ == "__main__":
    main()
