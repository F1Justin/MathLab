"""Finite base 10 <= j <= 22 of the failure theorem for block thresholds."""

from math import factorial

from flint import acb, arb, ctx

ctx.prec = 112
PI, I = arb.pi(), acb(0, 1)
# n, j, Re w, Im w, central radius, outer radius, anchor angle, transition angle
CASES = '''
26685 10 -1.6543938568 0.0248893694 9.2638347389 9.0239621561 -0.139679388 0.4796150506
31578 11 -2.168845776 0.0323387947 9.1846769249 8.9062258061 -0.1344069724 0.4482334527
42720 12 -2.9192676892 0.0438058464 9.2769203315 9.0022091368 -0.1316383454 0.4215229465
94133 13 -2.7625657876 0.0414851483 10.1444146356 9.7419905505 -0.1039348476 0.3801298436
206193 14 -2.7823029823 0.0418304726 10.9359822595 10.4451616639 -0.0854941326 0.3477482184
449351 15 -2.8598182213 0.0428524304 11.7001277123 11.1388917276 -0.0713338919 0.3207292836
974908 16 -2.9699263866 0.0445227423 12.4489179981 11.8293234272 -0.0598577365 0.2975953886
2106889 17 -3.1028601554 0.0465537977 13.1878355758 12.5188291545 -0.0502189342 0.2774444845
4537476 18 -3.254254173 0.0488136025 13.9195291591 13.2084300133 -0.0418912546 0.2596547041
9741919 19 -3.4220238484 0.0513254464 14.645057111 13.8985862806 -0.0345046505 0.2437635237
20857871 20 -3.6050606011 0.0540749615 15.3643599501 14.5895259313 -0.0277595998 0.229402595
44545965 21 -3.8027292203 0.0570399051 16.0755817052 15.2813641764 -0.0213790101 0.2162581602
94920679 22 -4.014442714 0.0602170276 16.7722023199 15.9741781332 -0.0151104191 0.2040613242
'''.strip().splitlines()


def unit(angle):
    sine, cosine = angle.sin_cos()
    return acb(cosine, sine)


def verify(data):
    fields = data.split()
    n, j = map(int, fields[:2])
    wr, wi, central, outer, anchor, cut = map(arb, fields[2:])
    w, scale = acb(wr, wi), 10000
    assert wi > 0 and outer < central
    coeff = [arb(1) / factorial(k) for k in range(j)]

    def tail(z, ez, order):
        truncated = acb(0)
        for c in reversed(coeff[:order]):
            truncated = truncated * z + c
        return ez - truncated

    z0 = central * unit(anchor)
    e0 = z0.exp()
    b0 = tail(z0, e0, j)
    base = e0 + w * b0
    value_bound = abs(w) * (tail(acb(central), central.exp(), j).real + abs(b0)) / scale
    total, weighted = acb(0), acb(0)
    total_error, weighted_error = arb(0), arb(0)
    cutoff = (-arb(32)).exp()

    def arc(left, right, radius, depth=0):
        nonlocal total, weighted, total_error, weighted_error
        radial_log = n * (radius / central).log()
        z = radius * unit(left.union(right))
        ez = z.exp()
        b = tail(z, ez, j)
        width = right - left
        if (ez + w * b - base).real - radial_log < -32:
            total_error += width * cutoff
            weighted_error += width * cutoff * value_bound
            return
        mid = (left + right) / 2
        half = width / 2
        db = z * tail(z, ez, j - 1)
        d2b = db + z**2 * tail(z, ez, j - 2)
        quad = abs((z + z**2) * ez + w * d2b).upper() * half**2 / 2
        variation = abs(w * db).upper() * half / scale
        if quad < arb('.0001') and variation < arb('.0001'):
            zm = radius * unit(mid)
            em = zm.exp()
            bm = tail(zm, em, j)
            exponent = em + w * bm - base - radial_log - I * n * (mid - anchor)
            g = w * (bm - b0) / scale
            slope = I * (zm * em + w * zm * tail(zm, em, j - 1) - n) * half
            if abs(slope) < arb('1e-5'):
                factor = 1 + slope**2 / 6
                eps = arb('1e-21')
            else:
                factor = slope.sinh() / slope
                eps = arb(0)
            integral = width * exponent.exp() * factor
            envelope = width * (exponent.real + abs(slope.real)).exp()
            error = envelope * (quad.expm1() + eps)
            total += integral
            weighted += g * integral
            total_error += error
            weighted_error += abs(g) * error + envelope * quad.exp() * variation
            return
        if depth >= 43:
            raise ArithmeticError((left, right))
        arc(left, mid, radius, depth + 1)
        arc(mid, right, radius, depth + 1)

    def join(left, right, angle, depth=0):
        nonlocal total_error, weighted_error
        radius = left.union(right)
        z = radius * unit(angle)
        ez = z.exp()
        height = (ez + w * tail(z, ez, j) - base).real - n * (radius / central).log()
        if height < -32:
            error = (right / left).log() * cutoff
            total_error += error
            weighted_error += error * value_bound
            return
        if depth >= 32:
            raise ArithmeticError(radius)
        mid = (left + right) / 2
        join(left, mid, angle, depth + 1)
        join(mid, right, angle, depth + 1)

    arc(-PI, -cut, outer)
    arc(-cut, cut, central)
    arc(cut, PI, outer)
    join(outer, central, -cut)
    join(outer, central, cut)
    total += acb(arb(0, total_error), arb(0, total_error))
    weighted += acb(arb(0, weighted_error), arb(0, weighted_error))
    assert abs(total) > 0
    ratio = w * b0 / scale + weighted / total
    assert ratio.imag < 0
    print(n, j, 'upper bound for normalized imaginary part:', ratio.imag.upper().str(8))


if __name__ == '__main__':
    assert [int(line.split()[1]) for line in CASES] == list(range(10, 23))
    for case in CASES:
        verify(case)
