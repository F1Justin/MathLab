"""Integer Fourier enclosures for the gamma row, using the published disk primitive."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import sys

sys.dont_write_bytecode = True
repo = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("published_dyadic",
    repo / "papers/editions/large-blocks/check_laguerre_dyadic.py")
disks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(disks)
Ball, S, N, ONE, ZERO, up = (getattr(disks, s) for s in
                            ("Ball", "S", "N", "ONE", "ZERO", "up"))
ROW, A, OFFSET, MARK = 18420, 20_000_000, 2285, 10_000
BASE = Q(-482341158783, 10**12)
DRIFT = Q(371, 1000)
ALIAS = S >> 96
ORDER = 15


def disk(x, radius=0):
    x, radius = Q(x), Q(radius)
    v = ONE.scale(x.numerator).div(x.denominator)
    v.e += up(S * radius.numerator, radius.denominator)
    return v


def interval(v):
    return Q(v.x-v.e, S), Q(v.x+v.e, S)


def upper_abs(z):
    return z.norm()+z.e


def mag(interval_):
    return max(map(abs, interval_))


def ceil_q(x):
    return up(x.numerator, x.denominator)


def expand(v, e):
    return Ball(v.x, v.y, v.e+e)


def reciprocal(w):
    # |center|, |w| >= 3/4 implies Lipschitz factor at most 16/9 < 2.
    assert 4*(w.x-w.e) >= 3*S
    den = w.x*w.x+w.y*w.y
    return Ball((S*S*w.x)//den, -(S*S*w.y)//den, 2+2*w.e)


def validate_constants():
    from math import factorial
    for r, small_max, exp_max in [(9,3692,8104),(10,7400,23000)]:
        small = sum(Q(r**k,factorial(k)) for k in range(1,9))
        assert small < small_max and upper_abs(ONE.scale(r).exp()) < exp_max*S
        if r == 9:
            assert exp_max-1-small < 4500
    assert 47*3692 + 53*(8104-1) < 6100*100
    assert 47*7400 + 53*(23000-1) < 16000*100
    # |x|<=15, |v|<=13, with either moving or fixed central marks used here.
    assert abs(BASE)+((15*DRIFT+13)/MARK) < Q(53,100)
    assert 15*6100*200 < A
    assert Q(15*16000**2,2*(A-15*16000)) < 100
    # Alias via log(10/9)>1/10 and denominator >1/2.
    assert (ROW+N)//10 > 16000+300-OFFSET+132
    # For |x|<=10 and |mark displacement|<=1 from the moving center,
    # the exponent shift relative to BASE is less than 13 on |z|=9.
    assert (10*DRIFT+1)*Q(4500,MARK) + Q(10*6100**2,2*(A-10*6100)) < 13
    # Other fold boxes, allowing unit Cauchy radii in x and the scaled mark.
    assert 43*6100*64<A and Q(43*16000**2,2*(A-43*16000))<300
    assert Q(21,10000)*4500+Q(43*6100**2,2*(A-43*6100)) < 51
    assert interval(ONE.scale(96).exp())[0] > 2**130


def grid(wide=False, row=ROW):
    """Precompute retained upper-half nodes and weights; rejected nodes are bounded."""
    validate_constants()
    assert ROW <= row <= ROW+1
    rot = disks.roots()
    nodes = []
    base = disk(BASE)
    def visit(lo, hi):
        middle = (lo+hi-1)//2
        z = rot[middle].scale(9)
        z.e += up(63*S*max(middle-lo,hi-1-middle),N)
        small = ONE
        for k in range(8,0,-1):
            small = ONE+(z*small).div(k)
        large = z.exp()-small
        small = small-ONE
        b0 = small+base*large
        ex = b0-ONE.scale(OFFSET)
        if ex.x+ex.e <= (-160 if wide else -110)*S:
            return
        if hi-lo>1:
            cut=(lo+hi)//2
            visit(lo,cut)
            visit(cut,hi)
            return
        weight = 1 if middle in (0,N//2) else 2
        nodes.append((small,large,rot[(-row*middle)%N].scale(weight),weight))
    visit(0,N//2+1)
    return nodes


def terms(b, large, x, need_x):
    """Analytic gamma power, scaled mark logarithmic derivative and x derivative."""
    u = (b*x).div(A)
    denominator = 200 if 200*upper_abs(u)<S else 64
    assert upper_abs(u)*denominator < S
    qr = reciprocal(ONE-u)
    ex_tail = up(2*S,denominator**(ORDER+1))
    v = ZERO
    for k in range(ORDER,0,-1):
        v = u*(ONE.div(k+1)+v)
    expf = (b-ONE.scale(OFFSET)+b*expand(v,ex_tail)).exp()
    d = large.div(MARK)*qr
    if not need_x:
        return expf,d,None,None
    w = ZERO
    for k in range(ORDER, -1, -1):
        w = ONE.scale(k+1).div(k+2)+u*w
    dx = (b*b).div(A)*expand(w,ex_tail)
    # Partial x derivative at fixed mark of log(d).
    qx = (b*qr).div(A)
    return expf,d,dx,qx


def finish(value):
    # The conjugate grid values sum to twice their real parts.
    # No imaginary-cancellation assertion is needed for a half-circle sum.
    v=value.div(N)
    return Ball(v.x,e=v.e+ALIAS+(S>>120))


def fixed_jet(nodes, x, t):
    sums = [ZERO for _ in range(5)]
    factor = ONE+x.div(A)
    for small,large,phase,_ in nodes:
        expf,d,dx,qx=terms(small+t*large,large,x,True)
        f = expf*phase
        for i,term in enumerate((f, f*d, f*d*d*factor, f*dx, f*d*(dx+qx))):
            sums[i] = sums[i]+term
    return [interval(finish(v)) for v in sums]


def readable(q, places=16, upper=False):
    scale=10**places
    n = ceil_q(q*scale) if upper else (q*scale).__floor__()
    sign='-' if n<0 else ''
    return f"{sign}{abs(n)//scale}.{abs(n)%scale:0{places}d}"


def outward(ab, places=16):
    return [readable(ab[0],places),readable(ab[1],places,True)]
