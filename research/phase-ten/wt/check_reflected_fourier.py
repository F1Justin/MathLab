"""Rational WT separation on the actual renewal interval."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json
import sys

NINE = Path(__file__).resolve().parents[2] / "phase-nine"
sys.path.insert(0, str(NINE))
from compute_guard import require_worker

sys.path.insert(0, str(NINE / "fourier"))
from check_separation import down, up, root_interval, square_roots


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    def __add__(self, other):
        other = interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-interval(other))

    def __rsub__(self, other):
        return interval(other) + (-self)

    def __mul__(self, other):
        other = interval(other)
        ends = [self.lo * other.lo, self.lo * other.hi,
                self.hi * other.lo, self.hi * other.hi]
        return Interval(down(min(ends)), up(max(ends)))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = interval(other)
        if other.lo <= 0 <= other.hi:
            raise ZeroDivisionError("Interval divisor contains zero.")
        return self * Interval(down(1 / other.hi), up(1 / other.lo))

    def __rtruediv__(self, other):
        return interval(other) / self

    def squared(self):
        lo = 0 if self.lo <= 0 <= self.hi else min(self.lo**2, self.hi**2)
        return Interval(down(lo), up(max(self.lo**2, self.hi**2)))


def interval(x):
    if isinstance(x, Interval):
        return x
    return Interval(F(x), F(x))


@lru_cache(maxsize=1024)
def point_trig(t):
    # Both Taylor polynomials through degree 20 have remainder <= |z|^21/21!.
    z = t / 64
    assert abs(z) <= 1
    term, sine, cosine = F(1), F(0), F(1)
    for k in range(1, 21):
        term *= z / k
        if k % 2:
            sine += (-1)**(k//2) * term
        else:
            cosine += (-1)**(k//2) * term
    error = abs(term*z/21)
    s = Interval(down(sine-error), up(sine+error))
    c = Interval(down(cosine-error), up(cosine+error))
    for _ in range(6):
        s, c = 2*s*c, c.squared()-s.squared()
    return s, c


def trig(t):
    t = interval(t)
    m = (t.lo + t.hi)/2
    s, c = point_trig(m)
    error = Interval(t.lo-m, t.hi-m)
    return s+error, c+error


def coefficients(t, s, c):
    b = 1 / interval(t)
    b2 = b.squared()
    b3 = b*b2
    return (1-s*b+(1-2*c)*b2+s*b3,
            (1+c)*b-2*s*b2+(1-c)*b3, -s*b+b2-s*b3)


def single_norm_squared(t):
    s, c = trig(t)
    a, b, z = coefficients(t, s, c)
    return ((a.squared()+b.squared())/2+(a.squared()-b.squared())*s*c/(2*t)
            +a*b*s.squared()/t+2*z*(a*s+b*(1-c))/t+z.squared())


def combined_norm_squared(step, slopes):
    # Integral of a product of finite Fourier sums by product-to-sum.
    degree = len(slopes)
    mean_cos, mean_sin = {0: interval(1)}, {0: interval(0)}
    for k in range(1, 2*degree+1):
        t = k*step
        s, c = point_trig(t)
        mean_cos[k] = mean_cos[-k] = s/t
        mean_sin[k] = (1-c)/t
        mean_sin[-k] = -mean_sin[k]
    cos_terms, sin_terms = [interval(0)], [interval(0)]
    for k, slope in enumerate(slopes, 1):
        t = k*step
        a, b, z = coefficients(t, *point_trig(t))
        cos_terms[0] += slope*z
        cos_terms.append(slope*a)
        sin_terms.append(slope*b)
    gram = interval(0)
    for i in range(degree+1):
        for j in range(degree+1):
            gram += (cos_terms[i]*cos_terms[j]*(mean_cos[i-j]+mean_cos[i+j])/2
                     +sin_terms[i]*sin_terms[j]*(mean_cos[i-j]-mean_cos[i+j])/2
                     +cos_terms[i]*sin_terms[j]*(mean_sin[j+i]+mean_sin[j-i]))
    return gram


def certificate():
    require_worker()
    gap = F(1, 12500)
    step = F(16, 5)
    # The old two-sided L1 estimate on [0,9] has squared constant < 16.
    assert min(F(25, 36)**4, (F(16, 81))**4) > 16*gap
    min_margin = F(1)
    for i in range(9*64, 16*64):
        t = Interval(F(i, 64), F(i+1, 64))
        s, c = trig(t)
        ramp = 4*((1-c).squared()+(t-s).squared()) / t.squared().squared()
        margin = ramp.lo**2 - 6*gap*max(F(1,4), single_norm_squared(t).hi)
        min_margin = min(min_margin, margin)
    assert min_margin > 0

    vector = [145, -493, 851, -1000, 851, -493, 145]
    norm = sum(map(abs, vector))**2
    weights = [F((1 if i == 0 else 2)*sum(a*b for a,b in zip(vector,vector[i:])), norm)
               for i in range(len(vector))]
    etas = {1: F(21,1000), 3: F(166,10000), 5: F(161,10000)}
    tilts = {2: F(527,500), 4: F(1213,1000), 6: F(1001,1000)}
    upper = weights[0]
    slopes = []
    samples = {}
    for k, w in enumerate(weights[1:], 1):
        t = step*k
        g0, g1 = root_interval(t)
        if k in etas:
            assert w < 0
            eta = etas[k]
            q2 = single_norm_squared(t).hi
            assert 6*gap*max(F(1,4), q2) < eta**2 < g0**2
            samples[k] = str(up(q2))
            low = Interval(*square_roots(g0*g0-eta, g1*g1-eta))
            high = Interval(*square_roots(g0*g0+eta, g1*g1+eta))
            chord = low+high
            upper += w*chord.lo/2
            slopes.append(w/chord)
        else:
            assert w > 0
            tangent = tilts[k]*g1
            upper += w*(g1*g1+tangent*tangent)/(2*tangent)
            slopes.append(interval(w/(2*tangent)))
    Q = sum(max(abs(v.lo), abs(v.hi)) for v in slopes)
    L = F(47, 100)
    gram = combined_norm_squared(step, slopes)
    assert gram.hi < L*L and L >= Q/20 and (F(1,20))**2 >= 36*3*gap/8
    objective = upper+L*square_roots(6*gap,6*gap)[1]
    assert objective < 0
    return dict(product_gap=str(gap), positive_phase_subintervals=7*64,
                phase_squared_margin_lower=str(down(min_margin)),
                odd_sample_squared_norm_upper=samples,
                odd_error_bounds={k: str(v) for k,v in etas.items()},
                combined_squared_norm_upper=str(up(gram.hi)), intercept_upper=str(up(upper)),
                kernel_supremum_bound=str(up(Q)), integral_upper=str(up(objective)))


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
