"""Directed balls for Theorems 1 and 2 at theta = pi/2."""
import flint
from flint import arb as R, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 320
pi = R.pi()


def bisect(f, lo, hi, iterations):
    # Exact dyadic endpoints. Require a certified sign at every step.
    lo, hi = R(lo), R(hi)
    assert f(lo) < 0 and f(hi) > 0
    for _ in range(iterations):
        mid = (lo+hi)/2
        assert mid.is_exact()
        y = f(mid)
        if y < 0:
            lo = mid
        else:
            assert y > 0
            hi = mid
    return lo, hi


def angle(t, k):
    assert t.is_exact() and t >= 0
    if k == 2:
        return pi
    if k == 0 and t <= 1:
        return R(0)
    # For t > 1, t sin(x)>x for x=2^-100 at all queried dyadics.
    lo = R(2)**(-100) if k == 0 else R(0)
    a, b = bisect(lambda x: x-t*x.sin()-k*pi/2, lo, 4, 178)
    # For phi=0 or pi/2 the sign at pi is positive, so the
    # bisection isolates the required zero below pi.
    assert b < pi
    return a.union(b)


def diff(t, k):
    return t*(angle(t, k-1).cos()-angle(t, k).cos())


def switch(B, k, side):
    # k=1 or 2. side=1 before t=1, side=-1 afterwards.
    f = lambda t: side*(diff(t, k)-(2*k-1)*B)
    left, right = (0, 1) if side == 1 else (1, 257)
    a, b = bisect(f, left, right, 98)
    print("switch", k, side, "t", a.union(b))
    return a, b


def v(box, k):
    # v_phi increases with t.
    return angle(box[0], k).union(angle(box[1], k))


def example(B):
    print("B", B)
    # Phases repeat modulo four. All k>=3 lose by cost.
    assert B < diff(R(1), 1)
    l, r = switch(B, 1, 1), switch(B, 1, -1)
    assert l[1] < 1 and r[0] > 1
    mass = v(r, 0)-v(r, 1)+v(l, 1)
    if 3*B < diff(R(1), 2):
        u, w = switch(B, 2, 1), switch(B, 2, -1)
        assert l[1] < u[0] and u[1] < 1 and w[0] > 1 and w[1] < r[0]
        mass += v(w, 1)-v(u, 1)
        print("real_components", 2)
    else:
        assert 3*B > diff(R(1), 2)
        print("real_components", 1)
    mass /= pi
    assert 0 < mass < 1 and mass.rad() < R(2)**(-80)
    print("nonreal_fraction", mass)


if __name__ == "__main__":
    print("python-flint", flint.__version__, "prec", ctx.prec)
    print("h(pi/2)", diff(R(1), 1))
    print("G", min(diff(R(1), 2)/3, R(1)/2))
    example(R(1)/2)
    example(R(1)/16)
