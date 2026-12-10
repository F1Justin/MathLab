"""Scan exact threshold contacts and verify the nonmultiple witness covers."""

from collections import Counter
from fractions import Fraction
import json
from math import lcm
from pathlib import Path


def threshold_points(runners, p):
    scale = lcm(2 * p, *(phase.denominator for _, phase in runners))
    period = scale * lcm(*(speed for speed, _ in runners))
    radius = scale // p
    starts, ends = Counter(), Counter()
    active_at_zero = 0
    for speed, phase in runners:
        start_position = int(scale * phase) % scale
        active_at_zero += min(start_position, scale - start_position) < radius
        unit = period // (scale * speed)
        for j in range(speed):
            center = j * scale - start_position
            starts[((center - radius) * unit) % period] += 1
            ends[((center + radius) * unit) % period] += 1

    contacts = {Fraction(0)} if active_at_zero == 0 else set()
    active = active_at_zero + starts[0]
    for end in sorted(starts.keys() | ends.keys()):
        if end:
            assert active >= ends[end] and active > 0
            if active == ends[end]:
                contacts.add(Fraction(end, period))
            active += starts[end] - ends[end]
    assert active > 0 and active - ends[0] == active_at_zero
    return contacts


def circle_distance(value):
    return min(value % 1, -value % 1)


def check(seed, parity_count, progressions):
    n = seed['n']
    p = n + 1
    radius = Fraction(1, p)
    runners = [(speed, Fraction(phase)) for speed, phase in seed['runners']]
    assert all(speed % p for speed, _ in runners)
    contacts = threshold_points(runners, p)
    grid_indices = {k for k in range(2 * p) if Fraction(k, 2 * p) in contacts}
    assert len(grid_indices) == 2 * parity_count
    assert sum(k % 2 for k in grid_indices) == parity_count
    central_four = {1, p - 1, p + 1, 2 * p - 1}
    assert central_four <= grid_indices
    off_grid = contacts - {Fraction(k, 2 * p) for k in grid_indices}
    assert off_grid == {Fraction(k, 64) for k in range(1, 64, 2) if k not in {5, 9, 23, 27}}
    slack = 1
    for k in grid_indices:
        distances = [(v, circle_distance(Fraction(v * k, 2 * p) + phase))
                     for v, phase in runners]
        assert min(distance for _, distance in distances) == radius
        speeds_at_radius = [v for v, distance in distances if distance == radius]
        assert len(speeds_at_radius) == 2 and not any(v % 2 for v in speeds_at_radius)
        slack = min(slack, *(distance - radius for _, distance in distances if distance > radius))
    assert slack == Fraction(1, 4 * p)

    c = ((p - 1) // 2 * pow(16, -1, p)) % p
    if c % 2 == 0:
        c += p
    witness_cover = [(32 * c, Fraction(1, 2))]
    used_speeds = {v for v, _ in runners}
    assert 32 * c not in used_speeds
    used_speeds.add(32 * c)
    unassigned = grid_indices - central_four
    for k, step in progressions:
        indices = {(k + j * step) % (2 * p) for j in range(4)}
        assert len(indices) == 4 and indices <= unassigned
        unassigned -= indices
        v = pow(step, -1, 2 * p)
        while v in used_speeds:
            v += 2 * p
        witness_cover.append((v, -Fraction(2 * v * k + 3, 4 * p)))
        used_speeds.add(v)
    assert all((k + p) % (2 * p) in unassigned for k in unassigned)
    remaining = sorted({k % p for k in unassigned})
    assert len(remaining) == parity_count - 10 and len(remaining) % 2 == 0
    for r, s in zip(remaining[::2], remaining[1::2]):
        a = pow(s - r, -1, p)
        while 2 * a in used_speeds:
            a += p
        witness_cover.append((2 * a, -Fraction(2 * a * r + 1, 2 * p)))
        used_speeds.add(2 * a)
    assert all(v % p for v, _ in witness_cover)
    assert len(witness_cover) == len({v for v, _ in witness_cover}) == parity_count // 2
    assert all(any(circle_distance(v * t + phase) < radius for v, phase in witness_cover)
               for t in contacts)
    print(f"n={n}: {len(contacts)} critical times, {parity_count} per grid parity, "
          f"noncontact slack {slack}, {len(witness_cover)} tracks attain the witness bound")


if __name__ == '__main__':
    data = Path(__file__).resolve().parent.parent / 'verification/runner/tight-58-to-62.json'
    seeds = {case['n']: case for case in json.loads(data.read_text())['cases']}
    check(seeds[58], 48, [(15, 7), (55, 13), (9, 7), (75, 39)])
    check(seeds[60], 50, [(11, 47), (18, 27), (119, 41), (59, 47)])
