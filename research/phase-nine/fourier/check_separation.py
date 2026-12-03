"""Exact centered Fourier separation. Run with Python 3, without -O."""
from fractions import Fraction as F
from math import comb, factorial, isqrt
import json

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled.")

ETA = F(139, 10000)
DELTA = F(1, 3_000_000)
STEP = F(16, 5)
VEC = [14, -48, 85, -100, 85, -48, 14]
Q = 10**12

def down(x):
    return F(x*Q//1, Q)

def up(x):
    return -down(-x)

def square_roots(a, b):
    assert 0 < a <= b
    lower = F(isqrt(a.numerator*Q**2//a.denominator), Q)
    upper = F(isqrt(b.numerator*Q**2//b.denominator)+1, Q)
    assert lower**2 <= a <= b <= upper**2
    return lower, upper

def root_interval(t):
    # Taylor through degree 120 about zero, with a Lagrange remainder.
    sin = sum((-1)**k*t**(2*k+1)/factorial(2*k+1) for k in range(60))
    cos = sum((-1)**k*t**(2*k)/factorial(2*k) for k in range(61))
    err = t**121/factorial(121)
    center = t*t-2*t*sin+2-2*cos
    e = (2*t+2)*err
    return square_roots(4*(center-e)/t**4, 4*(center+e)/t**4)

def chebyshev(d):
    polys = [[1], [0, 1]]
    for _ in range(1, d):
        t = [0]+[2*x for x in polys[-1]]
        for k, a in enumerate(polys[-2]):
            t[k] -= a
        polys.append(t)
    return polys

def bernstein_bounds(poly, lo, hi):
    d = len(poly)-1
    # Shift to x=lo+(hi-lo)y, then convert monomials in y to Bernstein.
    mono = [sum(poly[j]*comb(j,k)*lo**(j-k) for j in range(k,d+1))*(hi-lo)**k
            for k in range(d+1)]
    b = [sum(mono[k]*F(comb(i,k),comb(d,k)) for k in range(i+1)) for i in range(d+1)]
    return min(b), max(b)

def main():
    d = len(VEC)-1
    norm = sum(map(abs,VEC))**2
    weights = [F((1 if j==0 else 2)*sum(a*b for a,b in zip(VEC,VEC[j:])), norm)
               for j in range(d+1)]
    assert all((-1)**j*w>0 for j,w in enumerate(weights))
    # Uniform sign of f on [0,16], using the ramp's imaginary part.
    assert 5*STEP == 16 and (F(25,36))**2 > ETA
    assert (F(28,225))**2 > ETA and (2*(16-F(3,4))/16**2)**2 > ETA
    assert 15-5*F(22,7) > -F(3,4) and 16-5*F(314,100) < F(3,4)
    upper = weights[0]
    slopes = [F(0)]
    residual = 0
    for j, w in enumerate(weights[1:], 1):
        g0,g1 = root_interval(j*STEP)
        if w > 0:  # tangent majorant
            upper += w*g1
            slo,shi = 1/(2*g1), 1/(2*g0)
        else:  # lower chord, multiplied by the negative weight
            minus = square_roots(g0**2-ETA,g1**2-ETA)
            plus = square_roots(g0**2+ETA,g1**2+ETA)
            upper += w*(minus[0]+plus[0])/2
            slo,shi = 1/(minus[1]+plus[1]),1/(minus[0]+plus[0])
        s = down(w*(slo+shi)/2)
        residual += max(abs(s-w*slo),abs(s-w*shi))
        slopes.append(s)
    # A single signed measure E of total mass zero generates all Fourier errors.
    polys = chebyshev(d)
    kernel = [sum(w*p[k] for w,p in zip(slopes,polys) if len(p)>k) for k in range(d+1)]
    pieces = [bernstein_bounds(kernel, F(i,32), F(i+1,32)) for i in range(-32,32)]
    lower = min(a for a,_ in pieces)-residual
    higher = max(b for _,b in pieces)+residual
    objective = upper+ETA*(higher-lower)/2
    assert objective < 0
    assert ETA-31*DELTA > 0 and 24**2*DELTA < (ETA-31*DELTA)**2
    return dict(step=str(STEP), vector=VEC, eta=str(ETA), wt_product_gap=str(DELTA),
                constant_upper=str(up(upper)), oscillation_upper=str(up(higher-lower)),
                test_integral_upper=str(up(objective)), bernstein_subintervals=len(pieces))

if __name__ == '__main__':
    print(json.dumps(main(),indent=2))
