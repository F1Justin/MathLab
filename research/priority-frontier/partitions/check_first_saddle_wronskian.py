"""The small-radius angular Wronskian for block thresholds five through eight."""

from math import factorial

from flint import arb, arb_poly, ctx

ctx.prec = 80
ONE = arb(1)
SIN = arb_poly([(-1)**k * ONE / factorial(2*k + 1) for k in range(10)])
KERNEL = arb_poly([(-1)**k * 2*(k+1) * ONE / factorial(2*k + 3) for k in range(10)])
ERROR = arb(0, '1e-17')


def kernels(x):
    if abs(x).upper() < arb('1.25'):
        return SIN(x**2) + ERROR, KERNEL(x**2) + ERROR
    if x > 0:
        sine, cosine = x.sin_cos()
        return sine / x, (sine - x * cosine) / x**3
    return arb(0, 1), arb(0, 1) / 3


def verify(j):
    cutoff = 60
    ratio = (1 + ONE/cutoff)**4 * j / (cutoff+1)
    tail = (cutoff**4 * arb(j)**(cutoff-j) * factorial(j) / factorial(cutoff)) / (1-ratio)
    assert tail < arb('1e-15')

    def count(left, right, low, high, depth=0):
        radius = left.union(right)
        angle = low.union(high) * arb.pi() / j
        small_weight, large_weight = ONE, arb(j)
        s_small, k_small = arb(0), arb(0)
        s_large, k_large = arb(0, tail), arb(0, tail)
        for m in range(1, cutoff):
            sinc, k = kernels(m * angle)
            if m < j:
                s_small += small_weight * m * sinc
                k_small += small_weight * m**3 * k
                small_weight *= radius / m
            else:
                s_large += large_weight * m * sinc
                k_large += large_weight * m**3 * k
                large_weight *= radius / m
        if s_small * k_large - k_small * s_large > 0:
            return 1
        if depth >= 25:
            raise ArithmeticError((radius, angle))
        if depth % 2:
            mid = (left + right) / 2
            return count(left, mid, low, high, depth+1) + count(mid, right, low, high, depth+1)
        mid = (low + high) / 2
        return count(left, right, low, mid, depth+1) + count(left, right, mid, high, depth+1)

    print('threshold',j,'positive Wronskian boxes', count(arb(0), arb(j), arb(0), ONE))


if __name__ == '__main__':
    assert arb('1.25')**20/factorial(21) < arb('1e-17')
    for threshold in range(5,9):
        verify(threshold)
