"""Independently minimize domination on small pendant-corona products."""

from functools import lru_cache


def graph(size, edges):
    neighbours = [set() for _ in range(size)]
    for u, v in edges:
        neighbours[u].add(v)
        neighbours[v].add(u)
    return neighbours


def corona(core, counts):
    order = len(core)
    edges = [(u, v) for u, row in enumerate(core) for v in row if u < v]
    for u, count in enumerate(counts):
        edges.extend((u, v) for v in range(order, order + count))
        order += count
    return graph(order, edges)


def cartesian(left, right):
    return [
        {a * len(right) + v for a in row} | {u * len(right) + b for b in column}
        for u, row in enumerate(left)
        for v, column in enumerate(right)
    ]


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def domination(neighbours, upper=None):
    closed = [sum(1 << v for v in {*row, u}) for u, row in enumerate(neighbours)]
    root = (1 << len(closed)) - 1

    @lru_cache(None)
    def possible(uncovered, count):
        if not uncovered:
            return True
        if not count:
            return False
        remaining = list(bits(uncovered))
        if max((row & uncovered).bit_count() for row in closed) * count < len(remaining):
            return False
        vertex = min(remaining, key=lambda v: closed[v].bit_count())
        choices = sorted(
            {uncovered & ~closed[u] for u in bits(closed[vertex])}, key=int.bit_count
        )
        return any(possible(residue, count - 1) for residue in choices)

    order = len(closed) if upper is None else upper
    for limit in range(1, order + 1):
        if possible(root, limit):
            return limit
    raise AssertionError("Missing dominating set within the supplied upper bound")


def main():
    point, edge = graph(1, []), graph(2, [(0, 1)])
    path, isolated_edge = graph(3, [(0, 1), (1, 2)]), graph(3, [(0, 1)])
    pair_of_points = graph(2, [])
    cases = [
        (point, point, 1), (point, point, 3), (point, edge, 1), (point, path, 2),
        (edge, edge, 1), (edge, edge, 2), (edge, path, 2),
        (isolated_edge, pair_of_points, 1), (point, isolated_edge, 2),
    ]
    for left, right, leaves in cases:
        a, b = (sum(not row for row in core) for core in (left, right))
        excess = a * domination(right) + b * domination(left) - a * b
        formula = leaves * len(left) * len(right) + excess
        product = cartesian(corona(left, [leaves] * len(left)), corona(right, [leaves] * len(right)))
        assert domination(product, formula) == formula
        print(f"cores {len(left)} x {len(right)} with {a},{b} isolates, L={leaves}: {formula}")

    for leaves, counts in [(1, (2, 2, 1)), (2, (1, 2, 3)), (3, (1, 1, 2))]:
        product = cartesian(corona(point, [leaves]), corona(path, counts))
        lower = sum(min(leaves, c) for c in counts) + domination(path)
        assert domination(product, len(path) + sum(counts)) >= lower
        print(f"star with {leaves} leaves, path with leaf counts {counts}: lower bound {lower}")


if __name__ == "__main__":
    main()
