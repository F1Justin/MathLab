"""Reconstruct the published 426-vertex two-distance graph and verify two colorings."""

from itertools import combinations
from pathlib import Path


HERE = Path(__file__).resolve().parent
# Exoo–Ismailescu, arXiv:1909.13177v1, equations and point sets in Section 2.
SEED = (
    (0, 0, 0, 0), (0, 0, 0, -4), (0, 0, -6, -2), (0, 0, -6, 2), (-6, 0, 0, -2),
    (-4, 0, 0, 0), (-4, 0, -6, -2), (-4, 0, -6, 2), (-2, 0, 0, -2), (-2, 0, -6, -4),
    (-2, 0, -6, 4), (0, -6, -6, 0), (-5, -3, 3, 3), (-5, 3, -3, 3), (-2, -6, 0, 0),
    (-2, -6, 0, -4), (-2, 6, 0, 0), (-2, 6, 0, -4), (-6, -6, 0, 0), (-6, 6, 0, 0),
    (-4, 0, 0, -4), (0, 0, -12, 0), (-8, 0, 0, 0),
)
EXTRA = (
    (-2, 0, 0, -6), (8, 0, 0, 4), (-4, -6, -6, -4), (-4, 6, 6, -4), (-3, -3, -3, -5),
    (-4, 0, -12, 4), (-4, 0, 12, 4), (7, -3, 3, 3), (7, 3, -3, 3),
)


def rotate_60(a, b, c, d):
    scaled = (a-c, b-3*d, 3*a+c, b+d)
    assert all(x % 2 == 0 for x in scaled)
    return tuple(x//2 for x in scaled)


def rotate_second_copy(a, b, c, d):
    # Multiply the coordinates of the rotated displacement by 50.
    return (49*a-33*d, 49*b-3*c, 49*c+33*b, 49*d+3*a)


def reconstruct():
    layer = {(sx*a, sx*b, sy*c, sy*d) for a, b, c, d in SEED
             for sx, sy in ((1, 1), (-1, 1), (1, -1))}
    assert len(layer) == 57
    points = set(layer)
    for _ in range(5):
        layer = {rotate_60(*p) for p in layer}
        points.update(layer)
    assert len(points) == 205
    points.update(EXTRA)
    assert len(points) == 214
    origin = EXTRA[0]
    first = {tuple(50*x for x in p) for p in points}
    second = set()
    for p in points:
        displacement = tuple(x-y for x, y in zip(p, origin))
        rotated = rotate_second_copy(*displacement)
        second.add(tuple(x+50*y for x, y in zip(rotated, origin)))
    witness = sorted(first | second)
    assert len(witness) == 426
    return witness


def exact_edges(points):
    unit = set()
    double = set()
    for (i, x), (j, y) in combinations(enumerate(points), 2):
        a, b, c, d = [u-v for u, v in zip(x, y)]
        if a*b+c*d != 0:
            continue
        squared = 3*a*a + 11*b*b + c*c + 33*d*d
        if squared == 600**2:
            unit.add((i, j))
        if squared == 1200**2:
            double.add((i, j))
    assert (len(unit), len(double)) == (2009, 892)
    return unit, double


def check_witness(file, labels, points, edges):
    colors = (HERE / file).read_text().strip()
    assert len(colors) == len(points) and set(colors) == set(labels)
    assert all(colors[i] != colors[j] for i, j in edges)


if __name__ == "__main__":
    coordinates = reconstruct()
    unit, double = exact_edges(coordinates)
    check_witness("exoo-ismailescu-two-distance-six.txt", "012345", coordinates, unit | double)
    check_witness("exoo-ismailescu-unit-four.txt", "0123", coordinates, unit)
    print("426 exact points: 2,009 unit edges, 892 length-two edges.")
    print("Verified the six-coloring of both distances and the four-coloring of unit edges.")
