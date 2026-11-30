"""Python standard-library replay of both threshold-nine Laguerre witnesses.

Arithmetic and error bounds are from the MathLab threshold-nine certificate
at commit 27c089e. All computations use integer dyadic disks.
"""
from math import factorial, isqrt

S = 1 << 144
N = 1 << 17


def up(a, b):
    return -(-a // b)


class Ball:
    """The complex disk of center (x+i y)/S and radius e/S."""
    __slots__ = ("x", "y", "e")

    def __init__(self, x, y=0, e=0):
        self.x, self.y, self.e = x, y, e

    def __add__(a, b):
        return Ball(a.x+b.x, a.y+b.y, a.e+b.e)

    def __sub__(a, b):
        return Ball(a.x-b.x, a.y-b.y, a.e+b.e)

    def scale(a, n):
        return Ball(a.x*n, a.y*n, a.e*abs(n))

    def div(a, n):
        return Ball(a.x//n, a.y//n, up(a.e, n)+2)

    def norm(a):
        return isqrt(a.x*a.x+a.y*a.y)+1

    def __mul__(a, b):
        radius = a.norm()*b.e + b.norm()*a.e + a.e*b.e
        return Ball((a.x*b.x-a.y*b.y)//S, (a.x*b.y+a.y*b.x)//S, up(radius, S)+2)

    def exp(a):
        k = 0
        z = a
        while 2*(z.norm()+z.e) > S:
            k += 1
            z = a.div(1 << k)
        v = ONE
        for h in range(24, 0, -1):
            v = ONE+(z*v).div(h)
        v.e += up(2*S, (1 << 25)*factorial(25))
        for _ in range(k):
            v = v*v
        return v


ONE = Ball(S)
ZERO = Ball(0)


def roots():
    # Half-angle identities from the exact quarter turn.
    def sqrt_real(h):
        lo = isqrt((h.x-h.e)*S)
        hi = isqrt((h.x+h.e)*S)+1
        return (lo+hi)//2, up(hi-lo, 2)
    c = ZERO
    for _ in range(N.bit_length()-3):
        a, ae = sqrt_real((ONE+c).div(2))
        b, be = sqrt_real((ONE-c).div(2))
        c = Ball(a, e=ae)
    # Floor-rounded successive powers.  N*(ae+be+2)/S < 1/2.
    step = ae+be+2
    assert 2*N*step < S
    err = 2*N*step
    assert err <= S
    x, y = S, 0
    out = []
    for _ in range(N):
        out.append(Ball(x, y, err))
        x, y = (x*a-y*b)//S, (x*b+y*a)//S
    return out


def coeffs(rot, n, j, x, denom, offset, derivatives):
    """Fourier coefficients multiplied by exp(-offset) 9^n/n!."""
    assert j == 9 and 0 < n < N and 0 < denom
    # A(10)<7400; e^10<23000; |x/denom|<=.53.
    assert 100*(x.norm()+x.e) <= 53*denom*S
    assert n+N >= 10*(16000-offset+96)
    assert (ONE.scale(10).exp().x+ONE.scale(10).exp().e) < 23000*S
    max_order = derivatives
    sums = [ZERO for _ in range(max_order+1)]
    far_error = [0 for _ in sums]

    def visit(lo, hi):
        mid = (lo+hi-1)//2
        z = rot[mid].scale(9)
        z.e += up(63*S*max(mid-lo, hi-1-mid), N)
        # Horner form of 1+A(z).
        small = ONE
        for h in range(j-1, 0, -1):
            small = ONE+(z*small).div(h)
        large = z.exp()-small
        exponent = small-ONE+(x*large).div(denom)-ONE.scale(offset)
        if exponent.x+exponent.e <= -48*S:
            for k in range(max_order+1):
                far_error[k] += (hi-lo)*(S >> (64-14*k))
        elif hi-lo > 1:
            cut = (lo+hi)//2
            visit(lo, cut)
            visit(cut, hi)
        else:
            term = exponent.exp()*rot[(-n*mid) % N]
            for k in range(max_order+1):
                sums[k] = sums[k]+term
                if k < max_order:
                    term = term*large

    visit(0, N)
    for k in range(max_order+1):
        sums[k].e += far_error[k]
        sums[k] = sums[k].div(N)
        sums[k].e += S >> 96  # Cauchy alias tail, also for derivatives 1 and 2.
    return sums


def check(rotations, n, a, b, offset, millionth):
    p, d, h = coeffs(rotations, n, 9, ONE.scale(a), b, offset, 2)
    assert all(abs(value.y) <= value.e for value in (p, d, h))
    products = [x*y for x in (p.x-p.e, p.x+p.e) for y in (h.x-h.e, h.x+h.e)]
    product = min(products)
    assert product > 0
    assert 10**6*(abs(d.x)+d.e)**2 < millionth*product
    print(f"n={n}, t={a}/{b}: PP'' > 0, 10^6 (P')^2/(PP'') < {millionth}", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    rotations = roots()
    check(rotations, 18420, -41, 85, 2285, 437561)
    check(rotations, 18420, -60293, 125000, 2285, 38162)
    check(rotations, 18517, -1, 2, 2310, 191069)
