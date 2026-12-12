"""Exact common proper five-colouring laws for two arithmetic subplanes."""

from collections import Counter
from itertools import product

TABLES = {
    4: (108404, (
        (14962, "0101232410133424"),
        (51743, "0101232404133242"),
        (3877, "0102231440303241"),
        (4206, "0101232401033424"),
        (33616, "0101232414303242"),
    )),
    5: (1734464, (
        (53750, "0101223204041311040242343"),
        (184150, "0101223201014343020243430"),
        (640825, "0101223201041343202113434"),
        (591690, "0101223234404011212334340"),
        (83074, "0123423401401231234034012"),
        (14775, "0101223203014142020113434"),
        (166200, "0102323101102343141242340"),
    )),
}
WHEEL = ((0, 0), (1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
TRIANGLE = ((0, 0), (2, 0), (0, 2), (1, 1), (0, 1), (1, 0))


def norm(x, y):
    return x*x + x*y + y*y


def rotate(x, y):
    return -y, x+y


def orbit(m, v):
    result = set()
    for _ in range(6):
        result.add((v[0] % m, v[1] % m))
        v = rotate(*v)
    return result


def images(positions):
    for reflect in (False, True):
        p = tuple((x+y, -y) if reflect else (x, y) for x, y in positions)
        for _ in range(6):
            yield p
            p = tuple(rotate(x, y) for x, y in p)


def partition(colours):
    labels = {}
    return tuple(labels.setdefault(c, len(labels)) for c in colours)


def check(m):
    denominator, rows = TABLES[m]
    assert all(weight > 0 for weight, _ in rows)
    assert sum(weight for weight, _ in rows) == denominator
    points = list(product(range(m), repeat=2))
    for k, start in ((1, (1, 0)), (3, (1, 1)), (4, (2, 0))):
        directions = {p for p in points if norm(*p) % m == k % m}
        if m == k == 4:
            directions.remove((0, 0))
        assert directions == orbit(m, start)
    wheel, triangle = Counter(), Counter()
    for weight, word in rows:
        assert len(word) == m*m and set(word) <= set("01234")

        def at(x, y):
            return word[(x % m)*m + y % m]

        for x, y in points:
            for u, v in orbit(m, (1, 0)):
                assert at(x, y) != at(x+u, y+v)
        for positions, counts in ((WHEEL, wheel), (TRIANGLE, triangle)):
            for shape in images(positions):
                for x, y in points:
                    key = partition(at(x+u, y+v) for u, v in shape)
                    counts[key] += weight

    total = denominator * 12*m*m
    for positions, counts in ((WHEEL, wheel), (TRIANGLE, triangle)):
        assert sum(counts.values()) == total
        for i, (x, y) in enumerate(positions):
            for j, (u, v) in enumerate(positions[:i]):
                k = norm(x-u, y-v)
                hits = sum(c for key, c in counts.items() if key[i] == key[j])
                assert k in (1, 3, 4)
                assert 4*hits == (0 if k == 1 else total)
    return total, wheel, triangle


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable the certificate checks.")
    d4, w4, t4 = check(4)
    d5, w5, t5 = check(5)
    for name, a, b in (("wheel", w4, w5), ("triangle", t4, t5)):
        assert a.keys() == b.keys()
        assert all(a[k]*d5 == b[k]*d4 for k in a)
        print(name, "ordered partitions of positive mass", len(a))
    print("sample weights", d4, d5, "p(sqrt(3)) = p(2) = 1/4")


if __name__ == "__main__":
    main()
