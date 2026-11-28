"""Verify the two-variable scalar inequality in the radius-ten Eulerian disk proof."""

from flint import acb, arb, ctx


def verify():
    ctx.prec = 96
    k = arb(29) / 10
    pi = arb.pi()

    def count(t0, t1, v0, v1, depth):
        t = t0.union(t1)
        angle = pi * v0.union(v1)
        lam = acb(t, angle)
        z = (lam.exp() - 1) / lam
        modulus = abs(z)
        if modulus > 0:
            cosine = z.real / modulus
            b = t.exp() * angle.sin() / (2 * (pi + angle) * modulus)
            linear = (2 * k * cosine - 1 - 2 * b).lower()
            constant = (k - 2 * b).lower()
            if constant > 0 and (linear >= 0 or linear**2 < 4 * (k - 1) * constant):
                return 1
        if depth == 32:
            raise ArithmeticError((t, angle))
        if depth % 2 == 0:
            mid = (t0 + t1) / 2
            return count(t0, mid, v0, v1, depth + 1) + count(mid, t1, v0, v1, depth + 1)
        mid = (v0 + v1) / 2
        return count(t0, t1, v0, mid, depth + 1) + count(t0, t1, mid, v1, depth + 1)

    boxes = count(arb(0), arb(51) / 20, arb(1) / 2, arb(1), 0)
    print('Certified the scalar inequality in', boxes, 'rectangles.')


if __name__ == '__main__':
    verify()
