"""Exact maxima of the three examples, in length-two coordinates."""

from fractions import Fraction as Q


def peak(heights):
    n = len(heights)
    assert 2 * sum(heights) == n
    assert all(0 <= h <= 1 for h in heights)
    scores = {}
    for lag in range(1 - n, n):
        terms = (
            heights[i] * (1 - heights[i - lag])
            for i in range(n)
            if 0 <= i - lag < n
        )
        scores[lag] = Q(2, n) * sum(terms)
    maximum = max(scores.values())
    return maximum, [lag for lag, score in scores.items() if score == maximum]


def refine(heights, changes):
    refined = []
    for i, value in enumerate(heights):
        offsets = changes.get(i, (0, 0, 0))
        assert len(offsets) == 3 and sum(offsets) == 0
        refined.extend(value + offset for offset in offsets)
    return refined


def scaled(vector, scale):
    return tuple(x * scale for x in vector)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    coarse = [Q(x, 3) for x in (0, 2, 2, 3, 2, 0)]
    changes = {
        i: scaled(v, Q(1, 21))
        for i, v in zip((1, 2, 4), ((2, -2, 0), (1, -2, 1), (0, -2, 2)))
    }
    assert peak(coarse) == (Q(1617, 3969), [-2, -1, 1, 2, 3])
    assert peak(refine(coarse, changes)) == (Q(1616, 3969), [7])

    coarse = [Q(x, 2) for x in (0, 0, 1, 0, 2, 1, 1, 0, 2, 1, 2, 2)]
    free = (2, 5, 6, 9)
    changes = {
        i: scaled(v, Q(1, 16))
        for i, v in zip(free, ((-4, 4, 0), (-2, 0, 2), (1, 0, -1), (-4, 4, 0)))
    }
    assert peak(coarse) == (Q(7, 12), [3, 4])
    assert peak(refine(coarse, changes)) == (Q(671, 1152), [9, 10, 11, 12])

    p, q = (1, 0, -1), (1, -2, 1)
    step = Q(1, 100)
    changes = {
        i: tuple(step * (a * x + (i == 2) * y) for x, y in zip(p, q))
        for i, a in zip(free, (Q(1, 3), 3, Q(1, 3), Q(1, 3)))
    }
    assert peak(refine(coarse, changes))[0] == Q(945043, 1620000)
    changes[5] = tuple(old + 5 * step**2 * y for old, y in zip(changes[5], q))
    assert peak(refine(coarse, changes)) == (Q(18899999, 32400000), [10])
    print("All signed lags, exact peaks and cell means agree for all three examples.")


if __name__ == "__main__":
    main()
