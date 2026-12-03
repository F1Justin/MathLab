#!/usr/bin/env python3
"""Exact rational check of a negative-mass lower bound for the even ramp root.

Only Python's standard library is used. The analytic Fourier-test identity is
proved in ramp-root.md. No floating point calculation enters the assertions.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt

if not __debug__:
    raise RuntimeError('Run without -O: this verifier uses checked assertions.')


def trig_bounds(t, degree=256):
    """Taylor's theorem: every real sine/cosine derivative has modulus <= 1."""
    sine = sum(((-1) ** k * t ** (2*k+1) / factorial(2*k+1)
                for k in range(degree//2)), F(0))
    cosine = sum(((-1) ** k * t ** (2*k) / factorial(2*k)
                  for k in range(degree//2+1)), F(0))
    remainder = abs(t) ** (degree+1) / factorial(degree+1)
    return (sine-remainder, sine+remainder), (cosine-remainder, cosine+remainder)


def sqrt_bounds(x, denominator=10**60):
    assert x > 0
    n = isqrt(x.numerator * denominator**2 // x.denominator)
    lo, hi = F(n, denominator), F(n+1, denominator)
    assert lo*lo <= x < hi*hi
    return lo, hi


def root_bounds(t):
    (sl, sh), (cl, ch) = trig_bounds(t)
    rad_lo = t*t-2*t*sh+2-2*ch
    rad_hi = t*t-2*t*sl+2-2*cl
    assert 0 < rad_lo <= rad_hi
    lo = 2*sqrt_bounds(rad_lo)[0]/(t*t)
    hi = 2*sqrt_bounds(rad_hi)[1]/(t*t)
    return lo, hi


def main():
    k = 18
    low = high = F(comb(2*k, k), 2**(2*k))
    for j in range(1, k+1):
        lo, hi = root_bounds(F(10*j, 3))
        coefficient = F(2*(-1)**j*comb(2*k, k+j), 2**(2*k))
        if coefficient > 0:
            low += coefficient*lo
            high += coefficient*hi
        else:
            low += coefficient*hi
            high += coefficient*lo
    target_lo = F(-14974531, 10**9)
    target_hi = F(-14974529, 10**9)
    assert target_lo < low <= high < target_hi
    # phi=sin^(36)(5x/3) lies in [0,1], so -integral(phi W)<=integral W_-.
    print('Fourier test: -0.014974531 < integral(phi W) < -0.014974529')
    print('Certified: integral(W_-) > 14974529/1000000000')

    # A finite, width-independent separation from every nonnegative even window.
    # g(t)>=201/2450 for 0<=t<=70/3; therefore f(t)>0 on this interval
    # whenever f(0)=1 and |f^2-g^2|<=eta0. The bound is proved in the note.
    eta0 = F(3, 500)
    assert F(201, 2450)**2 > eta0
    upper = F(comb(2*k, k), 2**(2*k))
    for j in range(1, k+1):
        gl, gh = root_bounds(F(10*j, 3))
        fhi = sqrt_bounds(gh*gh+eta0)[1]
        flo = sqrt_bounds(gl*gl-eta0)[0] if j <= 7 else -fhi
        coefficient = F(2*(-1)**j*comb(2*k, k+j), 2**(2*k))
        upper += coefficient*(fhi if coefficient > 0 else flo)
    assert upper < F(-2834, 10**6)

    # The sharp product deficit is invariant under the actual-energy dilation.
    delta0 = F(1, 20_000_000)
    assert eta0-31*delta0 > 0
    assert 24**2*delta0 < (eta0-31*delta0)**2
    print('If ||V*V-A||1 <= 3/500: integral(V_-) > 2834/1000000')
    print('AW stability: Delta <= 1/20000000 implies ||V*V-A||1 < 3/500')
    print('Certified nonnegative single-even WT gap: alpha beta > 8/9 + 1/20000000')

    # A shorter optimized test improves the last product floor by a factor of 3.
    # Here phi=sin^16(19x/12), and positivity is fixed through frequency 19.
    short_k = 8
    short_eta = F(93, 10_000)
    assert F(36, 361)**2 > short_eta
    short_upper = F(comb(2*short_k, short_k), 2**(2*short_k))
    for j in range(1, short_k+1):
        gl, gh = root_bounds(F(19*j, 6))
        fhi = sqrt_bounds(gh*gh+short_eta)[1]
        flo = sqrt_bounds(gl*gl-short_eta)[0] if j <= 6 else -fhi
        coefficient = F(2*(-1)**j*comb(2*short_k, short_k+j), 2**(2*short_k))
        short_upper += coefficient*(fhi if coefficient > 0 else flo)
    assert short_upper < F(-116, 10**6)
    sharp_delta = F(3, 20_000_000)
    assert short_eta-31*sharp_delta > 0
    assert 24**2*sharp_delta < (short_eta-31*sharp_delta)**2
    print('Short test eta<=93/10000: integral(V_-) > 116/1000000')
    print('Improved certified WT gap: alpha beta > 8/9 + 3/20000000')
    print('Arithmetic: exact rational Taylor remainders and integer square roots')
    print('ALL CHECKS PASSED')


if __name__ == '__main__':
    main()
