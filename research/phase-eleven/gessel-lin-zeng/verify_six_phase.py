"""Certify the phase inequality for six retained Jacobi–Stirling letters."""

from fractions import Fraction as Q
from math import ceil, floor


def outward(lower, upper):
    scale = 2**40
    return Q(floor(scale * lower), scale), Q(ceil(scale * upper), scale)


def small_atan(value):
    """Enclose arctan on [-1/2,1/2] by alternating rational partial sums."""
    if value < 0:
        lo, hi = small_atan(-value)
        return -hi, -lo
    assert value <= Q(1, 2)
    value = Q(value)
    power = value
    total = Q(0)
    for index in range(16):
        total += (-1)**index * power / (2 * index + 1)
        power *= value * value
    return total, total + power / 33


atan_five = small_atan(Q(1, 5))
atan_239 = small_atan(Q(1, 239))
PI_LO, PI_HI = outward(16 * atan_five[0] - 4 * atan_239[1],
                       16 * atan_five[1] - 4 * atan_239[0])


def atan_bounds(value):
    if value < 0:
        lo, hi = atan_bounds(-value)
        return -hi, -lo
    if value <= Q(1, 2):
        return outward(*small_atan(value))
    if value <= 2:
        lo, hi = small_atan((value - 1) / (value + 1))
        return outward(PI_LO / 4 + lo, PI_HI / 4 + hi)
    lo, hi = small_atan(1 / value)
    return outward(PI_LO / 2 - hi, PI_HI / 2 - lo)


def log_between_one_and_two(value):
    ratio = (value - 1) / (value + 1)
    assert 0 <= ratio <= Q(1, 3)
    power = ratio
    total = Q(0)
    for index in range(10):
        total += 2 * power / (2 * index + 1)
        power *= ratio * ratio
    error = 2 * power / (21 * (1 - ratio * ratio))
    return total, total + error


LOG_TWO_LO, LOG_TWO_HI = outward(*log_between_one_and_two(Q(2)))


def log_bounds(value):
    exponent = 0
    while value < 1:
        value *= 2
        exponent -= 1
    while value >= 2:
        value /= 2
        exponent += 1
    low, high = log_between_one_and_two(value)
    shifts = sorted((exponent * LOG_TWO_LO, exponent * LOG_TWO_HI))
    return outward(low + shifts[0], high + shifts[1])


def argument_bounds(value):
    endpoints = [number / pi for number in value for pi in (PI_LO, PI_HI)]
    lo, hi = outward(min(endpoints), max(endpoints))
    return outward(PI_LO / 2 - atan_bounds(hi)[1], PI_HI / 2 - atan_bounds(lo)[0])


def phases(a):
    lo, hi = log_bounds(a)
    left, right = -1 - a - hi, -1 - a - lo
    shift = (1 + a)**2 / 2
    return argument_bounds((left, right))[0], argument_bounds((left - shift, right - shift))[1]


def main():
    mesh = 512
    interval = range(mesh // 128, 6 * mesh + 1)
    bounds = [phases(Q(k, mesh)) for k in interval]
    minimum = min((7 * left[0] - 6 * right[1], k)
                  for k, left, right in zip(interval, bounds[:-1], bounds[1:]))
    assert minimum[0] > Q(1, 125), minimum
    print(f"{len(interval) - 1} intervals: lower bound {minimum[0]} at a={Q(minimum[1], mesh)}")


if __name__ == "__main__":
    main()
