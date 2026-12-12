#!/usr/bin/env python3
"""Integer arithmetic for unequal generalized quadrangles, 2 <= s < 30."""

from math import isqrt


def ceil_div(a, b):
    return -(-a // b)


def union_lower(size, order):
    """Lower bound on the open neighborhood of size lines of length order+1."""
    k = order + 1
    # h^2 + k(order-1) h >= order k^2 size, with h an integer.
    a = k * (order - 1)
    disc = a * a + 4 * order * k * k * size
    root = isqrt(disc)
    root += root * root < disc
    return max(ceil_div(root - a, 2),
               k * size - size * (size - 1) // 2,
               ceil_div(k * k * size, order + size))


def local_lower(a, b, s, t):
    """Lower bound on the number of point vertices of N[U]."""
    offset = (s + 1) * t + 1 - a
    if offset <= 0:
        return 0
    return (s + 1) * (s * t + 1) - a - s * b - b // offset


def check(s, t, counts):
    p = s * t
    k = 2 * p + 1
    P, Q = s + 1, t + 1
    C = P * Q
    for r in range(2, min(4 * t, k)):
        m = k - r
        cap = (4 * C * (p + 1) * r) // k
        # E = C(p+1) - Qa - Pb - ab, a+b=m. Minimize over the reals.
        low_E = C * (p + 1) - P * m - (m + t - s) ** 2 // 4
        if (3 * t + 1) * low_E > t * cap:
            continue
        counts[1] += 1
        for a in range(m + 1):
            b = m - a
            E = C * (p + 1) - Q * a - P * b - a * b
            x0 = max(0, P * (p + 1 - b) - a)
            y0 = max(0, Q * (p + 1 - a) - b)
            W0 = max(E, Q * x0 + P * y0)
            if (t - 1) * W0 + 2 * Q * E > t * cap or 2 * W0 > cap:
                continue
            np = max(x0, local_lower(a, b, s, t))
            nl = max(y0, local_lower(b, a, t, s))
            if W0 + Q * np + P * nl > cap:
                continue
            Z = cap - W0
            umax = Z * ((s - 1) * C + Z) // (s * C * C)
            if umax < max(r, x0 + y0) or Q * umax < W0:
                continue
            counts[2] += 1
            for x in range(x0, min(umax - y0, cap // (2 * Q)) + 1):
                h_l = union_lower(x, t)
                ymin = max(y0, r - x, ceil_div(W0 - Q * x, P))
                ymax = min(umax - x, (cap // 2 - Q * x) // P)
                for y in range(ymin, ymax + 1):
                    W = Q * x + P * y
                    inside = min(x * y, W - E)
                    h_p = union_lower(y, s)
                    bp = max(x, np, h_p, x + h_p - inside)
                    bl = max(y, nl, h_l, y + h_l - inside)
                    if W + Q * bp + P * bl > cap:
                        continue
                    counts[3] += 1
                    print("unresolved", (s, t, r, a, b, x, y), flush=True)
                    if counts[3] >= 20:
                        raise SystemExit("at least 20 unresolved tuples")


def main():
    counts = [0, 0, 0, 0]
    for s in range(2, 30):
        for t in range(s + 1, s * s + 1):
            if (s * t * (s + 1) * (t + 1)) % (s + t):
                continue
            counts[0] += 1
            check(s, t, counts)
    print("orders={}, remaining_r={}, remaining_splits={}, unresolved={}".format(*counts))
    if counts[3]:
        raise SystemExit("unresolved tuples")


if __name__ == "__main__":
    main()
