"""Check the exact Moser placement and the 13 distinct sector anchors."""

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt


@dataclass(frozen=True)
class Interval:
    lo: Q
    hi: Q

    def __add__(self, other):
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other):
        return Interval(self.lo - other.hi, self.hi - other.lo)

    def __mul__(self, other):
        endpoints = (self.lo * other.lo, self.lo * other.hi,
                     self.hi * other.lo, self.hi * other.hi)
        return Interval(min(endpoints), max(endpoints))

    def inverse(self):
        assert self.lo > 0
        return Interval(1 / self.hi, 1 / self.lo)

    def sqrt(self):
        assert self.lo >= 0
        scale = 10**18

        def lower(value):
            return isqrt(value.numerator * scale**2 // value.denominator)

        return Interval(Q(lower(self.lo), scale), Q(lower(self.hi) + 1, scale))


def scalar(value):
    value = Q(value)
    return Interval(value, value)


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def multiply(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def norm(a):
    return a[0] * a[0] + a[1] * a[1]


def sign(value, margin=0):
    assert value.lo > margin or value.hi < -margin
    return 1 if value.lo > margin else -1


def main():
    zero, half = scalar(0), scalar(Q(1, 2))
    rt3, rt11 = scalar(3).sqrt(), scalar(11).sqrt()
    A, B, T = (half * rt3, half), (half * rt3, scalar(Q(-1, 2))), (rt3, zero)
    u = (scalar(Q(5, 6)), rt11 * scalar(Q(1, 6)))
    uA, uB, uT = (multiply(u, v) for v in (A, B, T))
    data = ((zero, zero), A, B, T, uA, uB, uT)
    rotation = (scalar(Q(35, 37)), scalar(Q(12, 37)))
    direction = (scalar(Q(13, 85)), scalar(Q(84, 85)))
    translation = sub(direction, add(B, uA))
    vertices = [multiply(rotation, add(v, translation)) for v in data]
    shared = multiply(rotation, direction)

    spindle_edges = {(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (0, 4),
                     (0, 5), (4, 5), (4, 6), (5, 6), (3, 6)}
    anchor_edges = set()
    shared_index = None
    signs = []
    for i, v in enumerate(vertices[:7]):
        length = norm(v)
        assert 0 < length.lo <= length.hi < 4
        height = (scalar(4) * length.inverse() - scalar(1)).sqrt() * half
        corners = (multiply(v, (half, height)), multiply(v, (half, zero - height)))
        pair_signs = []
        for j, w in enumerate(corners):
            if i in (2, 4) and j == 1:
                # The common unit point is algebraically r*(13+84i)/85.
                # The cross product picks the negative branch at both centres.
                assert sign(v[0] * shared[1] - v[1] * shared[0]) == -1
                if shared_index is None:
                    shared_index = len(vertices)
                    vertices.append(shared)
                anchor_edges.add((i, shared_index))
                w = shared
            else:
                anchor_edges.add((i, len(vertices)))
                vertices.append(w)
            x, y = w
            pair_signs.append(sign(y * (scalar(3) * x * x - y * y), Q(1, 40)))
        assert pair_signs[0] == -pair_signs[1]
        signs.append(pair_signs[0])

    assert signs == [-1, 1, 1, 1, 1, -1, 1]
    assert len(vertices) == 20 and shared_index == 12
    vertices.append((zero, zero))
    radius_edges = {(i, 20) for i in range(7, 20)}
    proven_edges = spindle_edges | anchor_edges | radius_edges
    checked_edges = set()
    for i, j in combinations(range(21), 2):
        diff = sub(vertices[i], vertices[j])
        assert any(v.lo > 0 or v.hi < 0 for v in diff)
        length = norm(diff)
        if length.lo <= 1 <= length.hi:
            checked_edges.add((i, j))
    assert checked_edges == proven_edges and len(checked_edges) == 38

    colors = (0, 1, 2, 0, 1, 2, 3, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 2)
    assert all(colors[i] != colors[j] for i, j in checked_edges)
    pairs = [tuple(j - 7 for i, j in anchor_edges if i == spindle)
             for spindle in range(7)]
    bad = sum(all(bits[j] != bits[k] for j, k in pairs)
              for bits in product((0, 1), repeat=13))
    assert bad == 64
    print("20-point sector gadget: 7 spindle vertices, 13 distinct unit anchors, "
          "opposite signs with margin > 1/40.")
    print("With the centre: 21 distinct vertices and 38 true unit edges. "
          "Four-colouring checked.")
    print("Each pair of labels gives 64 forbidden anchor assignments, 640 total.")


if __name__ == "__main__":
    main()
