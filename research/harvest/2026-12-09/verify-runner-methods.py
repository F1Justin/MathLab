"""Check the archived runner examples with rational arithmetic."""

from collections import defaultdict
from fractions import Fraction
from math import ceil, floor, gcd


def distance(value):
    return abs(value - round(value))


def covers_interval(tracks, radius, left, right):
    events = {left, right}
    for speed, phase in tracks:
        for level in range(floor(speed * left + phase - radius),
                           ceil(speed * right + phase + radius) + 1):
            for boundary in (level - radius, level + radius):
                time = (boundary - phase) / speed
                if left < time < right:
                    events.add(time)
    points = sorted(events)
    probes = points + [(a + b) / 2 for a, b in zip(points, points[1:])]
    return all(any(distance(speed * time + phase) < radius for speed, phase in tracks)
               for time in probes)


def two_speed_examples():
    radius = Fraction(1, 8)
    for fast_speed in (4, 16, 64):
        tracks = [(1, -radius), (fast_speed, Fraction(0))]
        assert covers_interval(tracks, radius, Fraction(0), Fraction(1, 4))
        assert covers_interval(tracks, radius, Fraction(1, 2), Fraction(1, 2))
    print("Closed slow-window construction hit every excluded endpoint at speeds 4, 16, 64.")


def prime_grid_example():
    prime = 11
    radius = Fraction(1, prime)
    step = Fraction(1, 10000)
    extras = [(15, Fraction(-15, prime)), (14, Fraction(14, prime))]
    phases = {}
    for speed, phase in extras:
        for position in range(1, prime):
            residue = speed * radius * position + phase
            residual = residue - round(residue)
            if abs(residual) != radius:
                continue
            lower, upper = (-2 * step, -step) if residual > 0 else (step, 2 * step)
            positive = pow(position, -1, prime)
            negative = prime - positive
            assert positive not in phases and negative not in phases
            phases[positive] = -positive * lower
            phases[negative] = -negative * upper
    assert set(phases) == set(range(2, 10))
    tracks = list(phases.items()) + extras
    for position in range(1, prime):
        centre = radius * position
        assert covers_interval(tracks, radius, centre - 3 * step, centre + 3 * step)
    print("Prime 11: strict coverage of all ten archived signed-grid neighbourhoods.")


def heavy_tracks(row_limit):
    heavy = set()
    for speed in range(1, 4 * row_limit + 1):
        odd = speed % 2
        if not odd and speed > 2 * row_limit:
            continue
        reduced_speed = speed if odd else speed // 2
        groups = defaultdict(list)
        for row in range(1, row_limit + 1):
            slope = Fraction(speed, 2 * row)
            if slope <= 2:
                groups[row // gcd(row, reduced_speed)].append(slope)
        for denominator, slopes in groups.items():
            group_size = (1 + odd) * sum(gcd(k, denominator) == 1
                                          for k in range(1, denominator + 1))
            boundaries = sorted({Fraction(0), Fraction(1)} |
                                {abs(1 - slope) for slope in slopes})
            probes = boundaries + [(a + b) / 2 for a, b in zip(boundaries, boundaries[1:])]
            for tilt in probes:
                hits = sum((slope <= 1 - tilt) + (slope <= 1 + tilt) for slope in slopes)
                weight = Fraction(hits, 2 * group_size)
                if weight > 1:
                    heavy.add((odd, denominator, reduced_speed, tilt, weight - 1))
    return heavy


def local_track_examples():
    expected = {(0, 2, reduced_speed, Fraction(1, 2), Fraction(1, 2))
                for reduced_speed in range(3, 28, 3)}
    expected |= {(0, 3, reduced_speed, Fraction(1, 3), Fraction(1, 4))
                 for reduced_speed in (4, 8, 12, 16)}
    expected.add((1, 2, 15, Fraction(1, 4), Fraction(1, 4)))
    assert heavy_tracks(59) == expected
    print("Cutoff 118: exact list of fourteen heavy types reproduced.")

    # First nonzero saving in the stashed ladder, with r=2 and t=1.
    rows = (8, 16, 32, 64, 24, 48, 96, 192, 12)
    tracks = [(3 * row // 2, Fraction(1, 2), Fraction(1, 2)) for row in rows[:4]]
    tracks += [(16, Fraction(0), Fraction(-1)), (64, Fraction(0), Fraction(-1))]
    tracks += [(3, Fraction(1, 4), Fraction(0)), (9, Fraction(1, 4), Fraction(0))]
    assert len({track[0] for track in tracks}) == 8 and len(rows) == 9
    for row in rows:
        for numerator in range(row):
            if gcd(numerator, row // 2) != 1:
                continue
            for endpoint in (-1, 1):
                assert any(
                    (Fraction(speed * numerator, row) + phase).denominator == 1
                    and abs(Fraction(speed * endpoint, row) + tilt) <= 1
                    for speed, phase, tilt in tracks
                )
    print("Cutoff 192: eight distinct tracks serve all nine targeted primitive rows.")


if __name__ == "__main__":
    two_speed_examples()
    prime_grid_example()
    local_track_examples()
