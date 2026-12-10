"""Recheck Table 1 of De Neve et al. (2025) by exact integer arithmetic."""

from itertools import combinations


# (x,y) = ((a+b*sqrt(5))/8, (c*sqrt(3)+d*sqrt(15))/8).
COORDINATES = (
    (0,0,0,0), (0,0,0,4), (1,3,-1,1), (1,3,1,3),
    (-1,3,1,1), (-1,3,-1,3), (1,-3,1,1), (1,-3,-1,3),
    (2,0,0,2), (0,0,2,2), (0,0,-2,2), (-1,-3,1,3),
    (-2,0,0,2), (-2,0,2,4), (-1,3,3,3), (-3,3,-1,1),
    (-3,3,1,3), (3,3,-1,3), (1,3,3,1), (3,-3,1,3),
    (3,-3,-1,1), (4,0,0,4), (4,0,0,0), (-3,-3,-1,3),
    (-3,-3,1,1), (-2,0,-2,4), (-2,0,2,0), (-4,0,0,4),
    (-4,0,0,0), (1,-3,3,3), (1,-3,-3,1), (-1,-3,-3,3),
    (-1,-3,3,1),
)


def geometry():
    assert len(COORDINATES) == len(set(COORDINATES)) == 33
    edges = (set(), set())
    for i, j in combinations(range(len(COORDINATES)), 2):
        a, b, c, d = (x-y for x, y in zip(COORDINATES[i], COORDINATES[j]))
        rational = a*a+5*b*b+3*c*c+15*d*d
        radical = 2*a*b+6*c*d
        if radical == 0:
            if rational == 64:
                edges[0].add((i,j))
            if rational == 192:
                edges[1].add((i,j))
    return edges


def colour(edges, limit):
    n = len(COORDINATES)
    neighbours = [set() for _ in range(n)]
    for u,v in edges:
        neighbours[u].add(v)
        neighbours[v].add(u)
    state = [-1]*n
    tested = 0

    def solve(left, used):
        nonlocal tested
        tested += 1
        if left == 0:
            return tuple(state)
        best, best_mask, best_key = None, 0, (-1, -1)
        for u in range(n):
            if state[u] >= 0:
                continue
            forbidden, live = 0, 0
            for v in neighbours[u]:
                if state[v] < 0:
                    live += 1
                else:
                    forbidden |= 1 << state[v]
            if forbidden.bit_count() == limit:
                return None
            key = (forbidden.bit_count(), live)
            if key > best_key:
                best, best_mask, best_key = u, forbidden, key
        for c in range(min(limit, used+1)):
            if best_mask & (1 << c):
                continue
            state[best] = c
            result = solve(left-1, max(used, c+1))
            if result is not None:
                return result
            state[best] = -1
        return None

    return solve(n, 0), tested


def main():
    unit, long = geometry()
    five, count_five = colour(unit | long, 5)
    assert five is None
    six, count_six = colour(unit | long, 6)
    assert six is not None and len(set(six)) == 6
    assert all(six[u] != six[v] for u,v in unit | long)
    print(f"33 distinct vertices, {len(unit)} unit edges and {len(long)} edges of length sqrt(3).")
    print(f"No five-colouring after an exhaustive {count_five}-node search.")
    print(f"Verified six-colouring after {count_six} nodes: {''.join(map(str,six))}.")


if __name__ == "__main__":
    main()
