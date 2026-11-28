"""Isolate a nonreal root of the block-count polynomial P_{20000,9} with Arb."""

from math import factorial

from flint import acb, arb, ctx


def verify():
    ctx.prec = 192
    n, j = 20_000, 9
    count = 131_072
    radius, outer = arb('9.04'), arb('10.1')
    center = acb(arb('-0.51445632717'), arb('0.00113548603'))
    delta = arb('1e-10')
    coeffs = [arb(1) / factorial(k) for k in range(j)]

    def blocks(z):
        small = coeffs[-1]
        for coeff in reversed(coeffs[:-1]):
            small = small * z + coeff
        return small - 1, z.exp() - small

    def root_of_unity(power):
        angle = 2 * arb.pi() * (power % count) / count
        sine, cosine = angle.sin_cos()
        return acb(cosine, sine)

    value, derivative, curvature = acb(0), acb(0), arb(0)
    advance = root_of_unity(1)
    fourier = root_of_unity(-n)
    block_size = 32
    assert count > n and count % block_size == 0
    for first in range(0, count, block_size):
        z = radius * root_of_unity(first)
        weight = root_of_unity(-n * first)
        for _ in range(block_size):
            small, large = blocks(z)
            term = (small + center * large).exp() * weight
            value += term
            derivative += term * large
            abs_large = abs(large)
            curvature += abs(term) * abs_large**2 * (delta * abs_large).exp()
            z *= advance
            weight *= fourier

    small, large = blocks(outer)
    ratio = radius / outer
    tail = (small + (abs(center) + delta) * large + (n + count) * ratio.log()).exp()
    tail /= 1 - ratio**count

    value_upper = abs(value / count) + tail
    derivative_lower = abs(derivative / count) - large * tail
    curvature_upper = curvature / count + large**2 * tail
    assert derivative_lower > 0
    residual = value_upper / derivative_lower
    remainder = delta * curvature_upper / (2 * derivative_lower)
    assert center.imag > delta
    assert residual < arb('1e-12') and remainder < arb('1e-5')
    assert residual + delta * remainder < delta
    print('n = 20000, j = 9, degree =', n // j)
    print('|F(center)| / |F\'(center)| <=', residual.upper().str(10))
    print('delta sup|F\'\'| / (2 |F\'(center)|) <=', remainder.upper().str(10))
    print('one simple root in each of the two conjugate disks of radius 1e-10')


if __name__ == '__main__':
    verify()
