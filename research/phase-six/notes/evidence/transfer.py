"""Enumerate the short trace vectors and lift a labelled finite-quotient graph.

Optional JSON input has modulus, vertices, edges. Each vertex is the residue
of the 12 ascending power-basis coefficients of (1-zeta_7) times the point.
Edges are pairs of distinct zero-based vertex indices. A lift returns those
same scaled coordinates over the integers. A failure returns a winding cycle.
"""

import argparse
from collections import Counter, defaultdict, deque
from fractions import Fraction
from functools import cache
from itertools import combinations, product
import json
from math import isqrt
from pathlib import Path


def trace_gram():
    trace = (4, 1, -1, -2, -2, -1, 1)
    basis = tuple(product(range(2), range(6)))
    return [[(2 if a == c else -1) * trace[(b - d) % 7]
             for c, d in basis] for a, b in basis]


def short_vectors(gram, maximum):
    """Exact LDL^T enumeration, choosing the last unknown coefficient first."""
    n = len(gram)
    lower = [[Fraction(i == j) for j in range(n)] for i in range(n)]
    diagonal = []
    for i in range(n):
        pivot = Fraction(gram[i][i]) - sum(lower[i][k]**2 * diagonal[k] for k in range(i))
        assert pivot > 0
        diagonal.append(pivot)
        for j in range(i + 1, n):
            inner = sum(lower[j][k] * lower[i][k] * diagonal[k] for k in range(i))
            lower[j][i] = (gram[j][i] - inner) / pivot

    def extend(tail, budget):
        i = n - len(tail) - 1
        if i < 0:
            yield tail, maximum - budget
            return
        center = sum((lower[i + 1 + k][i] * y for k, y in enumerate(tail)),
                     Fraction())
        p, q = center.as_integer_ratio()
        radius_squared = budget / diagonal[i] * q**2
        limit = isqrt(radius_squared.numerator // radius_squared.denominator)
        first, last = -((limit + p) // q), (limit - p) // q
        for y in range(first, last + 1):
            yield from extend((y,) + tail, budget - diagonal[i] * (y + center)**2)

    yield from extend((), Fraction(maximum))


PHI = (1, 1, 0, -1, -1, 0, 1, 0, -1, -1, 0, 1, 1)
ZERO = (0,) * 12


def reduce_polynomial(coefficients):
    values = list(coefficients) + [0] * max(0, 12 - len(coefficients))
    for k in range(len(values) - 1, 11, -1):
        for j in range(12):
            values[k - 12 + j] -= values[k] * PHI[j]
    return tuple(values[:12])


@cache
def power(exponent):
    return reduce_polynomial([0] * (exponent % 42) + [1])


def linear_combination(coefficients, vectors):
    return tuple(sum(x * y for x, y in zip(coefficients, column))
                 for column in zip(*vectors))


def difference(x, y):
    return tuple(a - b for a, b in zip(x, y))


def squared_modulus(x):
    coefficients = [0] * 42
    for i, a in enumerate(x):
        for j, b in enumerate(x):
            coefficients[(i - j) % 42] += a * b
    return reduce_polynomial(coefficients)


def unit_steps():
    basis = [power(14 * a + 6 * b) for a, b in product(range(2), range(6))]
    denominator = difference(power(0), power(6))
    target = squared_modulus(denominator)
    counts = Counter()
    steps = []
    for coordinates, trace in short_vectors(trace_gram(), 12):
        assert trace.denominator == 1
        counts[int(trace)] += 1
        if trace == 12:
            x = linear_combination(coordinates, basis)
            if squared_modulus(x) == target:
                steps.append(x)
    assert counts == {0: 1, 8: 126, 12: 504}
    assert len(steps) == len(set(steps)) == 126
    return set(steps)


def winding_cycle(i, j, parents):
    """Close the offending directed edge i -> j with the unique tree path."""
    def ancestors(v):
        chain = []
        while v is not None:
            chain.append(v)
            v = parents[v]
        return chain

    a, b = ancestors(i), ancestors(j)
    while a and b and a[-1] == b[-1]:
        root = a.pop()
        b.pop()
    return list(reversed(a + [root])) + b + [root]


def lift(modulus, vertices, edges, steps):
    if type(modulus) is not int or modulus < 3:
        raise ValueError("The modulus must be an integer at least three.")
    if any(len(v) != 12 or any(type(x) is not int for x in v) for v in vertices):
        raise ValueError("Vertices need twelve integer coordinates.")
    reduce_vertex = lambda v: tuple(x % modulus for x in v)
    labels = {reduce_vertex(step): step for step in steps}
    assert len(labels) == len(steps)
    vertices = list(map(reduce_vertex, vertices))
    if len(set(vertices)) != len(vertices):
        raise ValueError("Duplicate quotient vertex.")
    adjacency = [[] for _ in vertices]
    for u, v in edges:
        if not (type(u) is int and type(v) is int and 0 <= u < len(vertices)
                and 0 <= v < len(vertices) and u != v):
            raise ValueError("Invalid edge endpoint.")
        label = labels.get(reduce_vertex(difference(vertices[v], vertices[u])))
        if label is None:
            raise ValueError(f"Edge {u}-{v} has no unit-step label.")
        adjacency[u].append((v, label))
        adjacency[v].append((u, difference(ZERO, label)))
    parents, lifts = {}, {}
    for root in range(len(vertices)):
        if root in lifts:
            continue
        lifts[root], parents[root] = vertices[root], None
        queue = deque([root])
        while queue:
            i = queue.popleft()
            for j, label in adjacency[i]:
                target = tuple(x + y for x, y in zip(lifts[i], label))
                if j not in lifts:
                    lifts[j], parents[j] = target, i
                    queue.append(j)
                elif target != lifts[j]:
                    total = difference(target, lifts[j])
                    assert any(total) and all(x % modulus == 0 for x in total)
                    return {"cycle": winding_cycle(i, j, parents),
                            "displacement": total}
    return {"lifts": [lifts[i] for i in range(len(vertices))]}


def rooted_spindles(modulus, steps):
    """Unordered diamonds, root fixed; all seven spindle vertices distinct."""
    def add(x, y):
        return tuple((a + b) % modulus for a, b in zip(x, y))

    directions = {add(ZERO, s) for s in steps}
    neighbors = {s: {add(s, v) for v in directions} for s in directions}
    tips = defaultdict(list)
    for left, right in combinations(directions, 2):
        if right in neighbors[left]:
            for tip in (neighbors[left] & neighbors[right]) - {ZERO}:
                tips[tip].append((left, right))
    ordered = 0
    for tip, first in tips.items():
        for s in directions:
            other = add(tip, s)
            for a, b in first:
                for c, d in tips.get(other, ()):
                    if len({ZERO, tip, other, a, b, c, d}) == 7:
                        ordered += 1
    assert ordered % 2 == 0
    return len(tips), ordered // 2


def verify():
    steps = unit_steps()
    s = difference(power(0), power(6))
    rotate = difference(power(7), power(13))
    for m in (3, 4, 7, 11):
        residues = [tuple(i * x % m for x in s) for i in range(m)]
        edges = [(i, (i + 1) % m) for i in range(m)]
        bad = lift(m, residues, edges, steps)
        assert len(bad["cycle"]) == m + 1 and bad["cycle"][0] == bad["cycle"][-1]
        voltage = ZERO
        for i, j in zip(bad["cycle"], bad["cycle"][1:]):
            direction = s if j == (i + 1) % m else difference(ZERO, s)
            voltage = tuple(x + y for x, y in zip(voltage, direction))
        assert voltage == bad["displacement"]
        good = lift(m, [ZERO, s, rotate], [(0, 1), (1, 2), (2, 0)], steps)
        assert good["lifts"] == [ZERO, s, rotate]
    assert [rooted_spindles(m, steps) for m in (2, 3, 4, 5)] == [
        (63, 0), (28, 0), (126, 126), (126, 0)]
    triangular = [(0, 0), (3, 2), (0, 1), (3, 1), (3, 3), (0, 3), (3, 0)]
    vertices = [linear_combination((a, b), (s, rotate)) for a, b in triangular]
    edges = [(0, 2), (0, 3), (2, 3), (2, 1), (3, 1),
             (0, 5), (0, 6), (5, 6), (5, 4), (6, 4), (1, 4)]
    assert "cycle" in lift(4, vertices, edges, steps)
    return steps


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", nargs="?", type=Path)
    args = parser.parse_args()
    generators = verify()
    if args.graph:
        graph = json.loads(args.graph.read_text())
        print(json.dumps(lift(graph["modulus"], graph["vertices"], graph["edges"],
                              generators)))
    else:
        print("Trace shells 0, 8, 12 contain 1, 126, 504 vectors; 126 unit steps.")
        print("Exact lifts of unit triangles and winding obstructions checked at moduli 3, 4, 7, 11.")
        print("Rooted unordered Moser spindles at moduli 2, 3, 4, 5: 0, 0, 126, 0.")
