"""Enclose the genuine second half-wave using one-dimensional integer tables."""

from functools import lru_cache
from math import isqrt

G = 128
STEP = 4
S = 1 << 20
POINT = (S, S)
TABLE_END = 8 * G
LOW_T = 402  # floor(pi * G)
HIGH_T = 805  # ceil(2*pi * G)
N10 = 129  # n theta > 12.9


def upper(a, b):
    return -((-a) // b)


def plus(a, b):
    return a[0] + b[0], a[1] + b[1]


def minus(a, b):
    return a[0] - b[1], a[1] - b[0]


def times(a, b):
    endpoints = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return min(endpoints) // S, upper(max(endpoints), S)


def fixed(a, b=1):
    return a * S // b, upper(a * S, b)


def by(a, b, c):
    return a[0] * b // c, upper(a[1] * b, c)


def point_table(kind, z):
    # At z/G the successive absolute terms have ratio z^2/(G^2*d).
    num = S * (z if kind == "sin" else 1)
    den = G if kind == "sin" else 1
    low = high = 0
    for m in range(22):
        floor, ceil = num // den, upper(num, den)
        if m % 2:
            low, high = low - ceil, high - floor
        else:
            low, high = low + floor, high + ceil
        d = (2*m + 2) * (2*m + 3) if kind == "sin" else 4 * (m + 1) * (m + kind + 1)
        num *= z * z
        den *= G * G * d
    # The omitted tail starts positive, with decreasing absolute terms.
    return low, high + upper(num, den)


TABLES = {kind: [point_table(kind, z) for z in range(TABLE_END + 1)]
          for kind in ("sin", 1, 2)}


@lru_cache(maxsize=None)
def function_range(kind, low, high):
    # Both endpoints are integral grid sites. Distance to a nearest one <= 1/(2G).
    assert 0 <= low <= high <= TABLE_END
    entries = TABLES[kind][low:high + 1]
    debit = S // ((2 if kind == "sin" else 4) * G)
    return (max(-S, min(v[0] for v in entries) - debit),
            min(S, max(v[1] for v in entries) + debit))


@lru_cache(maxsize=None)
def reverse(low, high):
    sine = function_range("sin", low, high)
    gap = N10 * G - 10 * high
    # eta = .759*(high/G)/(12.9-high/G)^2, e = eta/(1-eta).
    eta_num, eta_den = 759 * high * 100 * G, 1000 * gap * gap
    assert eta_den > eta_num
    e = upper(S * eta_num, eta_den - eta_num)
    gamma2_num, gamma2_den = (N10 * G)**3, gap**3
    gamma = isqrt((S * S * gamma2_num) // gamma2_den) + 1
    lower, top = times((S, gamma), (sine[0] - e, sine[1] + e))
    if high <= LOW_T:
        lower = max(0, sine[0], lower)
    return lower, top


class AngleSlice:
    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi
        self.sinc = (S - upper(S * hi * hi, 6 * G * G), S)
        self.u = times((lo * S // G, hi * S // G), self.sinc)
        self.r = S - upper(S * hi * hi, 2 * G * G), S
        self.drift = times(self.r, (S - upper(5 * S * hi * hi, 4 * G * G), S))[0]
        self.error = {1: upper(9 * hi * hi * S, 32 * G * G - 9 * hi * hi),
                      2: upper(25 * hi * hi * S, 48 * G * G - 25 * hi * hi)}

    @lru_cache(maxsize=None)
    def forward(self, kind, a, b):
        # a,b are the arguments of the Bessel function after the degree shift.
        low, high = function_range(kind, max(0, a), max(0, b))
        error = self.error[kind]
        return max(-S, low - error), min(S, high + error)

    @lru_cache(maxsize=None)
    def a(self, a, b):
        return self.forward(1, a + 3*self.lo//2, b + 3*self.hi//2)

    @lru_cache(maxsize=None)
    def d(self, a, b):
        raised = self.forward(2, a + self.lo//2, b + self.hi//2)
        factor = times(self.sinc, (max(0, a-self.hi)*S//G, max(0, b-self.lo)*S//G))
        low, high = by(times(factor, raised), 1, 4)
        return -high, -low

    @lru_cache(maxsize=None)
    def masks(self, a, b):
        d1 = self.d(a, b)
        a_prev = self.forward(1, a-self.hi//2, b-self.lo//2)
        d12 = plus(d1, by(times(self.u, a_prev), 1, 4))
        previous = self.d(max(0, a-self.hi), max(0, b-self.lo))
        d2 = by(plus(d12, times(self.r, previous)), 1, 2)
        return d1, d2, d12

    def marked(self, a, b, c, d):
        A = self.a(max(0, c-b), d-a)
        left, right = reverse(a, b), reverse(c, d)
        early, late = self.masks(a, b), self.masks(c, d)
        result = []
        for f, h in zip(early, late):
            group_left = plus(times(f, minus(left, times(A, right))), times(h, right))
            group_right = plus(times(f, left), times(minus(h, times(f, A)), right))
            result.append(self.drift + max(group_left[0], group_right[0]))
        return tuple(result)

    def empty(self, a, b, c, d):
        left, right = reverse(a, b), reverse(c, d)
        first, late = self.a(a, b), self.a(c, d)
        short = self.a(max(0, c-b), d-a)
        cov_lo, cov_hi = minus(late, times(first, short))
        # Short semicircle covariance and upper one-sided angular derivative.
        width = min(b, d-a)
        cov_lo = max(cov_lo, -upper(S*width, 2*G))
        for size, other in ((b, short), (d-a, first)):
            # A_{k}-A_{k-j} <= .133 s and 1-A_j <= s(s+3theta)/(4(1+r)).
            diff = upper(133 * S * size, 1000 * G)
            defect = upper(size * (size+3*self.hi)*S*S,
                           G*G*4*(S+self.r[0]))
            cov_hi = min(cov_hi, diff + upper(max(0, other[1])*defect, S))
        assert cov_lo <= cov_hi
        return plus(times(first, left), times((cov_lo, cov_hi), right))[0]


def verify():
    marked_floor = [S, S, S]
    prefix_floor = S*S
    cells = marked_cells = empty_cells = 0
    for lo in range(0, G//4, STEP):
        sl = AngleSlice(lo, lo+STEP)
        for c in range(LOW_T, HIGH_T, STEP):
            d = min(c+STEP, HIGH_T)
            cumulative = 0
            for a in range(0, d, STEP):
                b = min(a+STEP, d)
                for i, val in enumerate(sl.marked(a, b, c, d)):
                    marked_floor[i] = min(marked_floor[i], val)
                marked_cells += 1
                if c < 4*G + 120:  # 4.9375, safely before 4.95
                    continue
                # For v in [a/G,b/G], the right endpoint s=j theta of
                # its lattice cell satisfies v<=s<=min(v+theta,t).
                top = min(b+sl.hi, d)
                row = sl.empty(a, top, c, d)
                if top <= G//2:
                    row = max(row, 3*S*a//(10*G))
                cumulative += (b-a)*row
                if a and a+STEP > G//2-sl.hi:
                    prefix_floor = min(prefix_floor, cumulative)
                empty_cells += 1
            cells += 1
        sl.a.cache_clear()
        sl.d.cache_clear()
        sl.masks.cache_clear()
        sl.forward.cache_clear()
    print("angle-frequency strips", cells, "marked cells", marked_cells,
          "empty integration cells", empty_cells)
    print("raw marked lower numerators, denominator", S, ":", *marked_floor)
    print("empty prefix lower numerator, denominator", G*S, ":", prefix_floor)
    assert min(marked_floor) > 0 and prefix_floor > 0


if __name__ == "__main__":
    verify()
