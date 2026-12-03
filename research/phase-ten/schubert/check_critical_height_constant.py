"""Enclose the unique maximizer of I(s)/s² using bounded binary64 arithmetic."""
from math import inf, nextafter
from sys import float_info


def down(x):
    return nextafter(x, -inf)


def up(x):
    return nextafter(x, inf)


def enclosure(s, derivative=0):
    if s == 0:
        assert derivative == 0
        return -0.125, -0.125
    assert 0 < s <= 13 and derivative in (0, 1, 2)
    low = high = 0.125
    total_low = total_high = 0.0
    square_low, square_high = down(s*s), up(s*s)
    for k in range(61):
        left, right = low, high
        for j in range(derivative):
            factor = max(0, 2*k-j)
            left = max(0.0, down(down(left*factor)/s))
            right = up(up(right*factor)/s)
        if k == 60:
            # The absolute ratios of all subsequent differentiated terms are < 1.
            return down(total_low-right), up(total_high+right)
        if k % 2:
            total_low, total_high = down(total_low+left), up(total_high+right)
        else:
            total_low, total_high = down(total_low-right), up(total_high-left)
        m = 2*k+1
        numerator = (2*m+3)*(2*m+5)
        denominator = m*(m+3)*(m+4)*(m+5)
        rate_low = down(down(square_low*numerator)/denominator)
        rate_high = up(up(square_high*numerator)/denominator)
        low, high = max(0.0, down(low*rate_low)), up(high*rate_high)
    raise AssertionError("unreachable")


def verify():
    assert (float_info.radix, float_info.mant_dig, float_info.rounds) == (2, 53, 1)
    separation = 105/4096
    max_exterior = -inf
    for start, end in ((0, 112), (128, 416)):
        for i in range(start, end+1):
            max_exterior = max(max_exterior, enclosure(i/32)[1])
    # max |F''| <= 2/3 and the linear-interpolation error is <= max |F''| h²/8.
    max_exterior = up(max_exterior+up(1/(12*32**2)))
    assert max_exterior < separation < enclosure(15/4)[0]
    curvature = -inf
    for i in range(224, 256):
        # max |F'''| < 1; the half panel has width 1/128.
        curvature = max(curvature, up(enclosure((2*i+1)/128, 2)[1]+1/128))
    assert curvature < 0
    lo, hi = 3.5, 4.0
    assert enclosure(lo, 1)[0] > 0 and enclosure(hi, 1)[1] < 0
    for _ in range(20):
        midpoint = (lo+hi)/2
        left, right = enclosure(midpoint, 1)
        if left > 0:
            lo = midpoint
        elif right < 0:
            hi = midpoint
        else:
            raise ArithmeticError(("stationary point enclosure", midpoint, left, right))
    middle = (lo+hi)/2
    left, right = enclosure(middle)
    # Taylor around the maximizer, where F' vanishes; |F''| <= 2/3.
    max_value = up(right+up((hi-middle)**2/3))
    constant_lo, constant_hi = down(1/max_value), up(1/left)
    assert 37140425 < down(10**7*lo) and up(10**7*hi) < 37140438
    assert 385391294 < down(10**7*constant_lo) and up(10**7*constant_hi) < 385391297
    print("outer compact upper", max_exterior.hex(), "central second derivative upper", curvature.hex())
    print("unique maximizing frequency", lo.hex(), hi.hex())
    print("critical constant", constant_lo.hex(), constant_hi.hex())


if __name__ == "__main__":
    verify()
