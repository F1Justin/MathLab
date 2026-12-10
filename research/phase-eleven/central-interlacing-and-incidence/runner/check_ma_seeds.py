"""Independently verify the published radii and test one fixed-core addition."""

import argparse
from fractions import Fraction
from pathlib import Path
import json
import sys

research = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(research / "phase-eleven/quartic-colouring/runner"))
sys.path.insert(0, str(research / "phase-eleven/runner"))
from one_after_two import exposures, phase_choice
from verify_cover import gaps


def check(certificate, output):
    n = certificate["n"]
    tracks = [
        (speed, Fraction(phase, certificate["shift_den"]))
        for speed, phase in zip(
            certificate["speeds"], certificate["shift_num"], strict=True
        )
    ]
    used = {v for v, _ in tracks}
    assert len(used) == len(tracks) == n
    assert all(type(v) is int and v > 0 for v in used)
    assert [p for _, p in tracks] == list(map(Fraction, certificate["shifts_reduced"]))
    radius = Fraction(certificate["exact_loneliness"])
    target = Fraction(1, n + 1)
    assert 0 < radius < target and not gaps(tracks, radius)
    assert target - radius == Fraction(certificate["exact_margin"])
    assert 1 / radius - (n + 1) == Fraction(certificate["exact_slack_E"])
    for time in map(Fraction, certificate["all_loneliest_times"]):
        assert min(abs(v * time + p - round(v * time + p)) for v, p in tracks) == radius
    output.joinpath(f"ma-{n}.json").write_text(json.dumps(certificate) + "\n")
    print(json.dumps({
        "source_n": n, "radius": str(radius), "attainment": certificate["loneliest_time_t_star"],
        "strict_margin": str(target - radius), "validated_cover": True
    }))

    radius = Fraction(1, n + 2)
    intervals, points = exposures(tracks, radius)
    required = sorted(intervals[()], key=lambda item: item[0] - item[1])
    left, right = required[0]
    speed_cap = int(2 * radius / (right - left))
    required.extend((time, time) for time in points[()])
    winners = []
    attempts = 0
    for speed in range(1, speed_cap + 1):
        if speed not in used:
            attempts += 1
            phase = phase_choice(required, speed, radius)
            if phase is not None:
                winners.append((speed, str(phase)))
    print(json.dumps({
        "addition_target": n + 1, "target_radius": str(radius), "speed_cap": speed_cap,
        "longest_interval": [str(left), str(right)], "speed_cases": attempts,
        "valid_strict_additions": winners
    }), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seeds", type=Path)
    parser.add_argument("output", type=Path)
    arguments = parser.parse_args()
    for entry in json.loads(arguments.seeds.read_text())["certificates"]:
        check(entry, arguments.output)
