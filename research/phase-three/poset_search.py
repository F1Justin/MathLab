"""Seeded exact search in ordinally indecomposable width-three posets. Standard Python."""
from fractions import Fraction
from functools import cache
from itertools import combinations
from random import Random


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def incomparable(parents):
    n = len(parents)
    ancestors = []
    for i, direct in enumerate(parents):
        closure = direct
        for j in bits(direct):
            closure |= ancestors[j]
        ancestors.append(closure)
    inc = [((1 << n)-1) ^ (1 << i) for i in range(n)]
    for i, earlier in enumerate(ancestors):
        inc[i] &= ~earlier
        for j in bits(earlier):
            inc[j] &= ~(1 << i)
    return inc


def balance(parents):
    n = len(parents)
    full = (1 << n) - 1
    inc = incomparable(parents)
    visited = 0
    frontier = 1
    while frontier:
        visited |= frontier
        added = 0
        for i in bits(frontier):
            added |= inc[i]
        frontier = added & ~visited
    if visited != full:
        return None
    if not any(inc[i] & inc[j] for i, j in combinations(range(n), 2) if (inc[i] >> j) & 1):
        return None

    forward = {0: 1}
    edges = {}
    layer = [0]
    for _ in range(n):
        following = {}
        for state in layer:
            adjacent = []
            for i in bits(full ^ state):
                if parents[i] & ~state:
                    continue
                after = state | (1 << i)
                following[after] = following.get(after, 0) + forward[state]
                adjacent.append((i, after))
            edges[state] = adjacent
        forward.update(following)
        layer = following

    backward = {full: 1}
    pairs = [[0]*n for _ in range(n)]
    for state, adjacent in reversed(edges.items()):
        backward[state] = sum(backward[after] for _, after in adjacent)
        for i, after in adjacent:
            occurrences = forward[state]*backward[after]
            for j in bits(inc[i] & ~after):
                pairs[i][j] += occurrences
    total = backward[0]
    assert total == forward[full]
    best = 0
    for i, j in combinations(range(n), 2):
        if inc[i] >> j & 1:
            assert pairs[i][j]+pairs[j][i] == total
            best = max(best, min(pairs[i][j], pairs[j][i]))
    return Fraction(best, total)


def check_by_adding_relations(parents):
    # Independent method: count completions by deleting maximal vertices. For
    # each oriented pair, add its edge to the original graph; cycles count zero.
    n = len(parents)
    successors = [0]*n
    for i, direct in enumerate(parents):
        for j in bits(direct):
            successors[j] |= 1 << i

    def extensions(after):
        @cache
        def count(remaining):
            if not remaining:
                return 1
            return sum(count(remaining ^ (1 << i)) for i in bits(remaining)
                       if not (after[i] & remaining))
        return count((1 << n)-1)

    total = extensions(successors)
    best = 0
    for i, j in combinations(range(n), 2):
        after = successors.copy()
        after[i] |= 1 << j
        ij = extensions(after)
        best = max(best, min(ij, total-ij))
    return Fraction(best, total)


def search(n, steps=1200):
    rng = Random(20261129+n)
    chains = [(1 << (i-3)) if i >= 3 else 0 for i in range(n)]
    moves = [(j,i) for i in range(n) for j in range(max(0,i-6),i) if (i-j)%3]
    best = None
    record = None
    admitted = 0
    for epoch in range(steps//40):
        if record is not None and epoch%3:
            parents = record.copy()
        else:
            chance = rng.uniform(.1,.47)
            parents = chains.copy()
            for j, i in moves:
                if rng.random() < chance:
                    parents[i] |= 1 << j
        previous = balance(parents)
        for _ in range(40):
            j, i = rng.choice(moves)
            proposed = parents.copy()
            proposed[i] ^= 1 << j
            value = balance(proposed)
            if value is None:
                continue
            admitted += 1
            if best is None or value < best:
                best, record = value, proposed
            if previous is None or value <= previous or rng.random() < .05:
                parents, previous = proposed, value
    assert record is not None and best == check_by_adding_relations(record)
    return admitted, best, record


if __name__ == "__main__":
    for n in (18,24,30):
        admitted,best,parents = search(n)
        print(f"n={n}, admitted proposals={admitted}, least observed balance={best}")
        print("parent bitmasks:",parents)
