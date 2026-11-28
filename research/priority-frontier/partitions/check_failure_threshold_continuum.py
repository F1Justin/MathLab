"""Uniform saddle certificate for every integer block threshold j >= 23."""

from math import factorial

from flint import acb, acb_poly, arb, ctx

ctx.prec = 88
ONE = arb(1)
PI = arb.pi()
I = acb(0, 1)
KAPPA = arb(151) / 100
TAYLOR = [acb_poly([ONE / factorial(h + order) for h in range(31)]) for order in (1, 2)]
FAMILIES = [('0', '.0154', -22, 27), ('.0154', '.025', -8, 10),
            ('.025', '.04', -3, 2), ('.04', '.067', -2, -2)]


def square(radius):
    return acb(arb(0, radius), arb(0, radius))


def exponential_tail(z, order=1):
    """The entire sum of z^h/(h+order)! over h >= 0."""
    z = acb(z)
    if abs(z).upper() < arb('1.9'):
        return TAYLOR[order - 1](z) + square(arb('1e-18'))
    if abs(z) > arb('.01'):
        if order == 1:
            return z.expm1() / z
        return (z.expm1() - z) / z**2
    return square(abs(z).upper().exp() / factorial(order))


def verify_box(s_left, s_right, d_real, d_imag):
    s = s_left.union(s_right)
    d = acb(d_real, d_imag)
    center = 2 * PI * I + s * d
    real_axis = s * d_real
    weights = [ONE]
    frequencies = [KAPPA]
    for h in range(1, 108):
        frequencies.append(KAPPA + h * s)
        weights.append(weights[-1] / frequencies[-1])
    moments = [acb_poly([w * b**p for w, b in zip(weights, frequencies)]) for p in range(4)]
    tail_error = arb('1e-14')
    denominator = moments[0](1).real + arb(0, tail_error)

    def mark(v, order=0):
        series = (KAPPA * v).exp() * moments[order]((s * v).exp())
        return (series + square(tail_error)) / denominator

    def scaled_exp(v):
        return v * exponential_tail(s * v)

    center_phase = d + center**2 * exponential_tail(s * center, 2)
    center_bell = scaled_exp(center_phase)
    roundoff = arb(0, (-1 / s_right).exp() / 2)
    w = (roundoff - scaled_exp(center_phase + center)) / mark(center, 1)
    marked_center = mark(center)
    if not (w.imag > 0 and (w * marked_center).imag < arb('-.02') and abs(w) < 100):
        return None

    limit = 25
    edge = real_axis + I * limit
    edge_phase = (d_real + edge**2 * exponential_tail(s * edge, 2)).real
    far = scaled_exp(edge_phase).real - center_bell.real
    far += abs(w).upper() * mark(acb(real_axis)).real - (w * marked_center).real
    if not far < arb('-.002'):
        return None

    def angular_count(left, right, local, depth):
        t = left.union(right)
        v = real_axis + I * t
        z = (s * v).exp()
        bell = (v + s * v**2 * exponential_tail(s * v, 2)).exp()
        if local:
            second = bell * z * (z + s) + s * w * mark(v, 2)
            third = bell * z * (z**2 + 3 * s * z + s**2) + s * w * mark(v, 3)
            if (second.real > arb('.4') and abs(second) < 5 and abs(third) < 15
                    and abs(w * mark(v, 1)) < 100 and abs(w * mark(v, 2)) < 240):
                return 1
        else:
            if abs(t - center.imag).upper() < arb('.35'):
                return 1
            mark_difference = w * (mark(v) - marked_center)
            if s_left > arb('.0005'):
                gap = (bell.real - 1) / s - center_bell.real + mark_difference.real
                if gap < arb('-.002'):
                    return 1
            if s_left < arb('.003'):
                # Any integer gives the identity; the nearest one tightens enclosures.
                multiple = round(float(t.mid()) / 6.283185307179586)
                angle = t - 2 * PI * multiple
                cosine_loss = -2 * ((angle / 2).sin()**2).nonnegative_part().lower() / s_right
                phase = d_real + v**2 * exponential_tail(s * v, 2)
                gap = cosine_loss + ((I * angle).exp() * scaled_exp(phase)
                                     - center_bell + mark_difference).real
                if gap < arb('-.002'):
                    return 1
        if depth >= 10:
            return 0
        mid = (left + right) / 2
        lower_count = angular_count(left, mid, local, depth + 1)
        if lower_count == 0:
            return 0
        upper_count = angular_count(mid, right, local, depth + 1)
        return lower_count + upper_count if upper_count else 0

    center_count = angular_count(center.imag.lower() - arb('.351'),
                                 center.imag.upper() + arb('.351'), True, 0)
    if not center_count:
        return None
    outer_count = angular_count(arb(-limit), arb(limit), False, -3)
    return center_count + outer_count if outer_count else None


def verify_family(left, right, d_real, d_imag, depth=0):
    angular_boxes = verify_box(left, right, d_real, d_imag)
    if angular_boxes is not None:
        return 1, angular_boxes
    if depth >= 17:
        raise ArithmeticError((left, right, d_real, d_imag))
    mid = (left + right) / 2
    a, b = verify_family(left, mid, d_real, d_imag, depth + 1)
    c, d = verify_family(mid, right, d_real, d_imag, depth + 1)
    return a + c, b + d


if __name__ == '__main__':
    s_max = arb('.067')
    tail_ratio = (1 + s_max / (KAPPA + 108 * s_max))**3 / KAPPA
    assert KAPPA**(-108) * (KAPPA + 108 * s_max)**3 / (1 - tail_ratio) < arb('1e-14')
    assert arb('1.9')**31 / factorial(32) / (1 - arb('1.9') / 33) < arb('1e-18')
    for low, high, dr, di in FAMILIES:
        counts = verify_family(arb(low), arb(high), dr, di)
        print(low, high, 'parameter and angular boxes:', *counts)
