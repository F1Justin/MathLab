"""Replay the rational runner bounds and the single-edge trisection example."""

from fractions import Fraction


def verify_runner_bounds():
    threshold = Fraction(1, 59)
    tolerance = Fraction(4, 9735)
    removed = (31, 37, 41, 43, 47, 49, 53, 55)
    radius = {q: (Fraction(1, q) - threshold - tolerance)/58 for q in removed}
    cofactor_bound = {q: threshold/(q*radius[q]) for q in removed}
    primes = (31, 37, 41, 43, 47, 53)
    caps = [int(k*cofactor_bound[q]) for q, k in zip(primes, range(8, 2, -1))]
    assert caps == [17, 19, 20, 19, 21, 36]
    assert int(2*cofactor_bound[49]) == 13
    assert int(2*cofactor_bound[53]) == 24
    assert int(cofactor_bound[55]) == 21
    assert 4*threshold*8 < 1
    assert 5*7 + 3*2 < 42
    for rows in range(3):
        for columns in range(9-rows):
            assert (4-rows)*(10-columns) > 2*(8-rows-columns)
    assert 3*sum(Fraction(1, 7*i) for i in range(1, 5)) == Fraction(25, 28)
    assert Fraction(7, 2)*sum(Fraction(1, 7*i) for i in range(1, 4)) == Fraction(11, 12)
    assert Fraction(33, 5)*(Fraction(1, 11)+Fraction(1, 22)) == Fraction(9, 10)
    assert radius[55] == tolerance/29 == min(radius.values())
    assert 3*tolerance < threshold
    print("Restricted runner proof: prime and composite cofactor and interval bounds verified.")


def normalized_overlap(heights):
    scores = {}
    n = len(heights)
    for lag in range(1-n, n):
        total = sum(value*(1-heights[i-lag]) for i, value in enumerate(heights)
                    if 0 <= i-lag < n)
        scores[lag] = Fraction(2, n)*total
    peak = max(scores.values())
    return peak, [lag for lag, value in scores.items() if value == peak]


def verify_trisection():
    coarse = [Fraction(value, 2) for value in (0, 0, 1, 0, 2, 1, 1, 0, 2, 1, 2, 2)]
    odd, even = (1, 0, -1), (1, -2, 1)
    first = [Fraction(0)]*(3*len(coarse))
    second = first.copy()
    for index, amp in zip((2, 5, 6, 9), (Fraction(1, 3), 3, Fraction(1, 3), Fraction(1, 3))):
        for offset in range(3):
            first[3*index+offset] = amp*odd[offset] + (index == 2)*even[offset]
    for offset in range(3):
        second[3*5+offset] = 5*even[offset]
    base = [height for height in coarse for _ in range(3)]
    delta = Fraction(1, 100)
    initial = [a+delta*b for a, b in zip(base, first)]
    corrected = [a+delta**2*b for a, b in zip(initial, second)]
    for subdivision in (initial, corrected):
        assert all(0 <= x <= 1 for x in subdivision)
        assert all(sum(subdivision[j:j+3]) == 3*base[j] for j in range(0, len(base), 3))
    assert normalized_overlap(coarse) == (Fraction(7, 12), [3, 4])
    assert normalized_overlap(initial)[0] == Fraction(945043, 1620000)
    assert normalized_overlap(corrected) == (Fraction(18899999, 32400000), [10])
    print("Overlap trisection: all signed lags and exact maxima verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled for this checker.")
    verify_runner_bounds()
    verify_trisection()
