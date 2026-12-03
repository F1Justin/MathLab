"""Directed binary64 enclosures for the fixed cutoff-three to six inequalities."""

from math import comb, factorial, inf, nextafter
from sys import float_info


def down(x):
    return nextafter(x, -inf)


def up(x):
    return nextafter(x, inf)


def powers(x_lo, x_hi, degree):
    bounds = [(1.0, 1.0)]
    for _ in range(degree):
        lo, hi = bounds[-1]
        bounds.append((down(lo * x_lo), up(hi * x_hi)))
    return bounds


def lower_at_midpoint(b, m, width):
    # b is dyadic. Each factor below is nonnegative before its indicated sign.
    y = width * b
    v = b / (2.0 - b)
    y_power = powers(down(y), up(y), 14)
    v_power = powers(down(v), up(v), 2 * m)
    value = 0.0
    for k in range(8):
        for ell in range(m + 1):
            integer = comb(m, ell)
            denominator = factorial(2 * k) * (2 * k + 2 * ell + 1)
            assert denominator < 2**53
            if (k + ell) % 2 == 0:
                term = down(y_power[2 * k][0] * v_power[2 * ell][0])
                term = down(down(term * integer) / denominator)
                value = down(value + term)
            else:
                term = up(y_power[2 * k][1] * v_power[2 * ell][1])
                term = up(up(term * integer) / denominator)
                value = down(value - term)
    return value


def verify_strip(j, width):
    pending = [(0.5, 1.0, 0)]
    leaves = visits = max_depth = 0
    minimum = inf
    while pending:
        lo, hi, depth = pending.pop()
        visits += 1
        if visits > 511:
            raise ArithmeticError("fixed check budget exhausted")
        mid = (lo + hi) / 2.0
        lower = down(lower_at_midpoint(mid, j - 1, width) - 19.0 * (hi - mid))
        if lower > 1.0 / 512:
            leaves += 1
            max_depth = max(max_depth, depth)
            minimum = min(minimum, lower)
        elif depth < 9:
            pending.extend([(lo, mid, depth + 1), (mid, hi, depth + 1)])
        else:
            raise ArithmeticError((lo, hi, lower))
    print(f"cutoff={j} strip leaves={leaves} visits={visits} depth={max_depth} "
          f"lower={minimum.hex()} > 1/512")


def mean_lower(j, x):
    if x == 0:
        return down(1.0 / (j + 1))
    term = total = 1.0
    for k in range(1, 14):
        term = up(up(term * x) / (j + k))
        if k <= 12:
            total = up(total + term)
    denominator = down(1.0 - up(x / (j + 14)))
    assert denominator > 0
    upper = up(total + up(term / denominator))
    return down(down(1.0 - up(j / x)) + down(j / up(x * upper)))


def verify_means(j, width, radius, q_numerator, q_denominator):
    q = up(q_numerator / q_denominator)
    minimum = inf
    cells = 0
    for k in range(512):
        lo, hi = k / 64, (k + 1) / 64
        if lo * lo > radius * radius - width * width:
            break
        alpha = mean_lower(j, lo)
        assert alpha > 0
        t = up(q / alpha)
        gap = down(down(width * width - 10.0 - up(2.0 * hi * t)) - up(t * t))
        if gap <= 0:
            raise ArithmeticError(("middle radius", j, k, gap))
        minimum = min(minimum, gap)
        cells += 1
    else:
        raise ArithmeticError("fixed mean-check budget exhausted")
    print(f"cutoff={j} mean cells={cells} squared gap={minimum.hex()} > 0")


if __name__ == "__main__":
    assert (float_info.radix, float_info.mant_dig, float_info.rounds) == (2, 53, 1)
    for cutoff, width, radius, q_numerator, q_denominator in [
        (3, 4.75, 7.25, 8, 15),
        (4, 5.25, 8.25, 9, 20),
        (5, 5.5, 8.25, 9, 20),
        (6, 5.5, 8.25, 3, 8),
    ]:
        verify_strip(cutoff, width)
        verify_means(cutoff, width, radius, q_numerator, q_denominator)
