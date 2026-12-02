"""Check third-half-wave increments with the telescoped reverse perturbation."""

from functools import lru_cache
from math import isqrt

from check_true_second_wave import AngleSlice, G, S, STEP, by, minus, plus, point_table, times, upper

LOW, HIGH = 804, 1207  # outward endpoints for 2pi and 3pi in units of 1/128
N10 = 127
LAST = 10*G + 4


class RangeTable:
    def __init__(self, kind):
        self.debit = S // ((2 if kind == "sin" else 4) * G)
        points = [point_table(kind, z) for z in range(LAST + 1)]
        self.low, self.high = [[v[0] for v in points]], [[v[1] for v in points]]
        width = 1
        while 2*width <= LAST+1:
            previous_l, previous_h = self.low[-1], self.high[-1]
            self.low.append([min(x, y) for x, y in zip(previous_l, previous_l[width:])])
            self.high.append([max(x, y) for x, y in zip(previous_h, previous_h[width:])])
            width *= 2

    def range(self, a, b):
        assert 0 <= a <= b <= LAST
        power = (b-a+1).bit_length()-1
        end = b-(1 << power)+1
        low, high = self.low[power], self.high[power]
        return max(-S, min(low[a], low[end])-self.debit), min(S, max(high[a], high[end])+self.debit)


TABLE = {kind: RangeTable(kind) for kind in ("sin", 1, 2)}


@lru_cache(maxsize=None)
def wave(a, b):
    sin = TABLE["sin"].range(a, b)
    gap = N10*G - 10*b
    # sigma < .770 t/[12.7(12.7-t)] for theta <= 3/8.
    num, den = 770*b*100*G, 1000*N10*G*gap
    assert num < den
    loss = upper(S*num, den-num)
    stretch = isqrt((S*S*(N10*G)**3)//gap**3)+1
    low, high = times((S, stretch), (sin[0]-loss, sin[1]+loss))
    if b <= 402:
        low = max(0, sin[0], low)
    return low, high


class ThirdSlice(AngleSlice):
    @lru_cache(maxsize=None)
    def forward(self, kind, a, b):
        low, high = TABLE[kind].range(max(0, a), max(0, b))
        error = self.error[kind]
        return max(-S, low-error), min(S, high+error)

    @lru_cache(maxsize=None)
    def derivative(self, a, b):
        a, b = max(0, a)+3*self.lo//2, b+3*self.hi//2
        val = by(times((a*S//G, b*S//G), TABLE[2].range(a,b)), 1, 4)
        error = upper(3*self.error[1], 8)
        return -val[1]-error, -val[0]+error

    def marked(self, a, b, c, d):
        A = self.a(max(0,c-b), d-a)
        early, late = self.masks(a,b), self.masks(c,d)
        left, right = wave(a,b), wave(c,d)
        floors = []
        for f, h in zip(early, late):
            l = plus(times(f, minus(left, times(A,right))), times(h,right))
            r = plus(times(f,left), times(minus(h,times(f,A)),right))
            floors.append(self.drift+max(l[0],r[0]))
        return floors

    def slope(self, a, b, c, d):
        # First duration in [a,b], total in [c,d]. Return covariance / first duration.
        low, high = max(0,c-b), d-a
        derivative = self.derivative(low,d)
        defect = upper((b+3*self.hi)*S*S, G*4*(S+self.r[0]))
        return plus(derivative, times((0,defect), self.a(low,high)))

    def origin(self, c, d):
        half = G//2
        # For 0 < s <= 1/2, R_j/s >= 1-s^2/6. Retain the unit Gegenbauer atom.
        a_floor = S - upper((2*half+3*self.hi)**2*S, 32*G*G)
        sinc_floor = S - upper(half**2*S, 6*G*G)
        return a_floor*sinc_floor//S + times(self.slope(0,half,c,d),wave(c,d))[0]

    def empty(self, a, b, c, d):
        A, late = self.a(a,b), self.a(c,d)
        gap_low, gap_hi = max(0,c-b), d-a
        D = self.a(gap_low,gap_hi)
        first_c = times((a*S//G,b*S//G),self.slope(a,b,c,d))
        second_c = times((gap_low*S//G,gap_hi*S//G),
                         self.slope(gap_low,gap_hi,c,d))
        direct = minus(late, times(A,D))
        half_short = upper(min(b,gap_hi)*S,2*G)
        low = max(direct[0], first_c[0], second_c[0], -half_short)
        high = min(direct[1], first_c[1], second_c[1], half_short)
        assert low <= high
        return plus(times(A,wave(a,b)), times((low,high),wave(c,d)))[0]


def verify():
    # Record the lowest result and its cell for each mathematical quantity.
    worst = [(S, None) for _ in range(5)]
    safe_frequency = HIGH
    marked_count = 0
    for lo in range(0,3*G//8,STEP):
        obj = ThirdSlice(lo,lo+STEP)
        for c in range(LOW,HIGH,STEP):
            d = min(c+STEP,HIGH)
            cumulative = 0
            origin = obj.origin(c,d)
            if origin < worst[0][0]:
                worst[0] = origin, (lo,c)
            if origin <= 0:
                safe_frequency = min(safe_frequency,c)
            for a in range(0,d,STEP):
                b = min(a+STEP,d)
                for i, value in enumerate(obj.marked(a,b,c,d), start=1):
                    if value < worst[i][0]:
                        worst[i] = value, (lo,c,a)
                    if value <= 0:
                        safe_frequency = min(safe_frequency,c)
                top = min(b+obj.hi,d)
                row = obj.empty(a,top,c,d)
                if top <= G//2 and origin > 0:
                    row = max(row,origin*a//G)
                cumulative += (b-a)*row
                if a and a+STEP > G//2-obj.hi:
                    if cumulative < worst[4][0]:
                        worst[4] = cumulative, (lo,c,a)
                    if cumulative <= 0:
                        safe_frequency = min(safe_frequency,c)
                marked_count += 1
        for f in (obj.forward,obj.a,obj.d,obj.derivative,obj.masks):
            f.cache_clear()
    print("sample boxes",marked_count,"first unproved frequency grid index or endpoint",safe_frequency)
    print("origin, three raw pairs, integrated prefix",worst)
    print("first four denominators",S,"last denominator",G*S)
    assert all(value > 0 for value, _ in worst)


if __name__ == "__main__":
    verify()
