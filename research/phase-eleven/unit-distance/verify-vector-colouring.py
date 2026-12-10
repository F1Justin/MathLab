"""Replay the exact orbit histograms in the strict vector coloring certificate."""

import sys
from collections import Counter

sys.dont_write_bytecode = True

from verify import difference, power, unit_steps


def histogram(steps, weights):
    residues = Counter(sum(a * b for a, b in zip(weights, s)) % 6 for s in steps)
    return tuple(residues[i] for i in range(6))


def verify():
    steps = unit_steps()
    roots = {difference(power(i), power(i + 6)) for i in range(42)}
    assert roots < steps
    weights = (1, 4, 1, 5, 0, 1, 5, 2, 5, 0, 1, 4)
    root_histogram = histogram(roots, weights)
    other_histogram = histogram(steps - roots, weights)
    assert root_histogram == (0, 6, 9, 12, 9, 6)
    assert other_histogram == (12, 6, 12, 36, 12, 6)

    doubled_cosine = (2, 1, -1, -2, -1, 1)
    for orbit_histogram in (root_histogram, other_histogram):
        numerator = sum(count * value for count, value in zip(orbit_histogram, doubled_cosine))
        assert 7 * numerator == -5 * sum(orbit_histogram)
    print("Both direction orbits have exact mean cosine -5/14.")


if __name__ == "__main__":
    verify()
