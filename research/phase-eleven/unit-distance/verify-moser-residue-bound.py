"""Exact checks for adjoining many Moser spindles outside an 11-adic subplane."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
from runpy import run_path


POINTS = tuple(product(range(11), repeat=2))
ZERO, ONE = (0, 0), (1, 0)
DIAMONDS = (ZERO, ONE, (0, 1), (1, 1), (10, 0), (0, 10), (10, 10))


def sub(z, w):
    return (z[0]-w[0]) % 11, (z[1]-w[1]) % 11


def mul(z, w):
    a, b = z
    c, d = w
    return (a*c-b*d) % 11, (a*d+b*c+b*d) % 11


def bar(z):
    x, y = z
    return (x+y) % 11, -y % 11


def norm(z):
    a, b = z
    return (a*a+a*b+b*b) % 11


def check_integral():
    # Set the second origin to 0, and use one multiplier per nonzero norm.
    survivors = []
    for n in range(2, 11):
        u = next(x for x in POINTS if norm(x) == n)
        v = mul(u, (pow(n, -1, 11), 0))
        assert mul(u, bar(v)) == ONE
        for offset in POINTS:
            pairs = []
            for d in DIAMONDS:
                first, second = sub(mul(u, d), offset), mul(v, d)
                anchors = {p for p in POINTS
                           if mul(sub(first, p), bar(sub(second, p))) == ONE}
                if len(anchors) < 2:
                    break
                pairs.append(anchors)
            if len(pairs) == 7:
                survivors.append((n, offset))
                assert all(norm(p) == 1 for p in pairs[0])
                for i in (1, 2, 4, 5):
                    assert len(pairs[i]) == 2 and ZERO in pairs[i]
    assert survivors == [(7, ZERO), (8, ZERO)]
    print("integral branch, formal survivors", survivors)


def check_counts():
    word = run_path(str(Path(__file__).with_name("verify-eleven-joint-law.py")))["WORDS"][0][2]
    assert len(word) == 121 and set(word) <= set("01234")

    def colour(z):
        return word[11*z[0]+z[1]]

    pairs, same = Counter(), Counter()
    for z, w in combinations(POINTS, 2):
        k = norm(sub(z, w))
        pairs[k] += 1
        same[k] += colour(z) == colour(w)
    assert all(pairs[k] == 726 for k in range(1, 11))
    assert same[1] == 0
    assert max(same[k] + same[pow(k, -1, 11)] for k in range(1, 11)) == 421

    hist = {k: Counter() for k in range(1, 11)}
    for u in POINTS[1:]:
        for t in POINTS:
            colours = [colour(sub(mul(u, d), t)) for d in DIAMONDS]
            if len(set(colours)) <= 2:
                pattern = sum(1 << i for i, c in enumerate(colours) if c != colours[0])
                hist[norm(u)][pattern] += 1
    results = {}
    for k in range(1, 11):
        j = pow(k, -1, 11)
        if k <= j:
            results[k, j] = sum((16 if p == 0 else 1)*count*hist[j][p]
                                for p, count in hist[k].items())
    assert results == {(1, 1): 0, (2, 6): 230, (3, 4): 12, (5, 9): 8,
                       (7, 8): 0, (10, 10): 8}
    denominator = 20*(121*12)**2
    assert max(results.values())*5**7 < 4*denominator
    assert 421*5 < 4*726
    assert 19531*4 < 5**7 < 19532*4
    print("two different cosets, counts", results, "denominator", denominator)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    check_integral()
    check_counts()
