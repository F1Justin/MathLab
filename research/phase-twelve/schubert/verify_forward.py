"""Independent checks for forward.md and theorem.md. Python 3, no libraries.

--receipt does only file identification and checks of the reported inequalities.
--full independently covers continuous variables, with integer outward bounds.
--spot is a small diagnostic, not a substitute for --full.

The scales for angles and function values are different. At discrete midpoints
we use the scalar Jacobi recurrence and the scalar sine recurrence. For small
angles we evaluate the Bessel Taylor polynomial EXACTLY at rational midpoints.
The comparison thresholds below include those needed by the reflected proof.
"""
import argparse
import hashlib
import re
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = (HERE.parents[3] / "publication/main/research/phase-eleven"
       / "full-height-columns/schubert/check_forward_triangle.py")
if (HERE / "check_forward_triangle.py").is_file():
    OLD = HERE / "check_forward_triangle.py"
DIGEST = "62bf5967633819644fcb1821ed7486e999521e43e03900336e197d90a0dea8bb"
R = 10**9                         # units per radian
W = 10**12                        # units per value
P = 10**40                        # intermediate scalar recurrence scale
DT = R // 50
MIN_T = 438 * R // 10
BORDERS = [40, 120, 250, 400, 600, 800, 1048]   # milliradians
XBOX = [(80, 150), (150, 300), (300, 600), (600, 1200), (1200, 1400)]


def required(mode):
    # Per mille. The stronger middle bounds are used only in theorem.md.
    lower = [210, 687, 1049, 1250, 1410] if mode <= 3 else [210, 500, 500, 650, 780]
    req = {("prefix", x): v for (x, _), v in zip(XBOX, lower)}
    if mode <= 3:
        req["step", 0] = 0
    else:
        for typ in range(3):
            req["marked", typ] = 160 if mode <= 5 else 80
    return req


def receipt():
    lines = (HERE / "forward-receipt.txt").read_text().splitlines()
    assert lines[0] == DIGEST + "  check_forward_triangle.py"
    if OLD.exists():
        assert hashlib.sha256(OLD.read_bytes()).hexdigest() == DIGEST
        print("historical source matches SHA-256")
    else:
        print("historical source unavailable, digest not independently checked")
    assert lines[-1] == "checked_exit=0"
    got = {}
    bounds = []
    edges = []
    for line in lines[1:-1]:
        if line.startswith("marked intermediate cost / W "):
            bounds.append(int(line.split()[-1]))
        elif line.startswith("angle "):
            edges.append(int(line.split()[-1]))
        elif line == "continuous done":
            edges.append(40_000_000)
        else:
            m = re.fullmatch(r"(prefix|step|marked) (\d+) (\d+) (\d+) \([0-9, ]+\)", line)
            assert m, line
            kind, mode, key, value = m.groups()
            idx = int(mode), kind, int(key)
            assert idx not in got
            got[idx] = int(value) - (20 if kind == "marked" else 0)
    assert edges == [j * 10**6 for j in BORDERS]
    assert len(bounds) == 2 and bounds[0] < 928100000 and bounds[1] < 660000000
    for mode in range(7):
        for (kind, key), lim in required(mode).items():
            assert got.pop((mode, kind, key)) > 10**6 * lim, (mode, kind, key)
    assert not got
    print("recorded bounds imply the forward and reflected thresholds (no replay)")


def up(a, b):
    return -((-a) // b)


def products(x, y):
    a, b = x
    c, d = y
    return a*c, a*d, b*c, b*d


def mul(x, y):
    p = products(x, y)
    return min(p)//W, up(max(p), W)


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def sub(x, y):
    return x[0]-y[1], x[1]-y[0]


def scale(x, divisor):
    return x[0]//divisor, up(x[1], divisor)


def around(v, pad, denominator=P):
    return v*W//denominator-pad, up(v*W, denominator)+pad


def cut(x):
    return max(-W, x[0]), min(W, x[1])


def reverse(sine, t, T):
    # Allowed gamma lies between one and the cap. Only angles with j <= n/2.
    cap = max(T-t, T//2)
    amp = isqrt(W**2*T**3//cap**3)+1
    eps = up(101*W*t*R, 100*T*max(T-t, t))
    return mul((W, amp), add(cut(sine), (-eps, eps)))


@lru_cache(None)
def trig(numer, denom):
    # Rational Taylor polynomial at y=x/64, followed by six doublings.
    assert 0 <= numer <= 33 * denom
    y = F(numer, 64*denom)
    c, s = F(1), y
    cterm, sterm = c, s
    for i in range(2, 46, 2):
        cterm *= -y*y/(i*(i-1))
        sterm *= -y*y/(i*(i+1))
        c += cterm
        s += sterm
    # 0.52^46 / 46! < 10^-70. The subsequent absolute errors stay < 1e-35.
    a, b = int(c*P), int(s*P)
    for _ in range(6):
        a, b = (a*a-b*b)//P, 2*a*b//P
    return a, b


@lru_cache(None)
def bessel(m):
    """g(m/100), g'(m/100), as scaled integers within two units of W."""
    if m == 0:
        return W, 0
    assert 0 < m <= 3300
    # Common denominator 40000^100 100! 101!, divisible at every step.
    den = 40000**100 * factorial(100) * factorial(101)
    summand, total, deriv = den, den, 0
    for i in range(1, 101):
        summand, rem = divmod(-summand*m*m, 40000*i*(i+1))
        assert rem == 0
        total += summand
        deriv += 2*i*summand
    return total*W//den, deriv*100*W//(den*m)


def mehler(a, b):
    # Arguments in hundredths. Keep the same explicit 0.0006 Mehler allowance.
    a = max(a, 0)
    mid = (a+b)//2
    g, gp = bessel(mid)
    width = max(mid-a, b-mid)
    pad = (6*W//10000 + 4 + up((abs(gp)+2)*width, 100)
           + up(W*width**2, 80000))
    return cut((g-pad, g+pad))


def small_angle():
    # Integrate the actual step function on t in (0,X]. Y and t are binned
    # independently. Sine midpoints are at the centres of their entire ranges.
    a, q, ak, qk, diff = [], [], [], [], []
    for i in range(1601):
        a.append(mehler(2*i, 2*i+12))
        ak.append(mehler(2*i, 2*i+8))
        diff.append(mehler(2*i-2, 2*i+8))
        q.append(reverse(around(trig(2*i+3, 100)[1], 3*W//100+1),
                         (i+3)*DT, MIN_T))
        qk.append(reverse(around(trig(2*i+1, 100)[1], W//100+1),
                          (i+1)*DT, MIN_T))
    return a, q, ak, qk, diff


def fixed_angle(left, right):
    """Positive h. Scalar recurrences are evaluated at the exact midpoint.

    A scalar local error e changes (A_j,D_j) by (e,-cot(h)*e). The exact
    transition is contractive. Likewise the sine state has error norm |e|/u.
    Here u>0.039, every local error is below 1e-33, and j <= 800. The forward
    error is below 1e-26, for which one unit of W already suffices.
    """
    r, u = trig(left+right, 2*R)
    w = right-left
    T = max(MIN_T, 545*left)
    a, q = [(W, W)], [(0, 0)]
    v, z = 0, P
    prev, sinj = -u, 0
    for j in range(1, 32*R//left+1):
        v, z = z, ((2*j+1)*r*z - (j-1)*P*v)//((j+2)*P)
        prev, sinj = sinj, 2*r*sinj//P-prev
        # D_j = (a_{j-1}-r a_j)/u
        deriv = abs((v*P-r*z)//u)
        radius = j*w
        pad = (2 + up(W*radius*deriv, 2*R*P) + up(W*radius**2, 8*R**2))
        a.append(cut(around(z, pad)))
        q.append(reverse(around(sinj, 2+up(W*radius, 2*R)), j*right, T))
    return a, q, a, q, a


def remember(out, label, val):
    if label not in out or val < out[label]:
        out[label] = val


def marks(out, left, right, a, q):
    r, u = trig(left+right, 2*R)
    w = up((right-left)*W, 2*R)+1
    ir, iu = around(r, w), around(u, w)
    assert iu[0] > 0
    one = (W, W)
    alpha = (2*W, 2006*W//1000)
    v = scale(sub((0, 0), mul(iu, iu)), 4)
    b = add(one, mul((5*W, 5*W), v))
    d = [ir, mul(ir, add(one, mul(alpha, v))),
         scale(mul(ir, add(one, mul(alpha, b))), 3)]
    scores = [0, 0, 0]
    for j in range(2, 24*R//left+1):
        delta = sub(a[j], mul(ir, a[j-1]))
        uf = [delta, sub(delta, mul(v, a[j-2])),
              scale(add(delta, sub(a[j], mul(b, a[j-2]))), 3)]
        for typ in range(3):
            if typ == 1 and j == 2:
                continue
            special = typ == 2 and j == 2
            pick = 0 if special else typ
            lo = mul(uf[pick], q[j])[0]
            term = d[pick][0]+lo*W//(iu[0] if lo < 0 else iu[1])
            scores[typ] += term//3 if special else term
            remember(out, ("marked", typ), scores[typ]//(j-1-int(typ == 1)))


def tile(out, mode, left, right):
    integral = mode == 0
    a, q, ak, qk, diff = small_angle() if integral else fixed_angle(left, right)
    start = 0 if integral else 1
    dx = DT if integral else left
    right_x = (lambda j: (j+1)*DT) if integral else (lambda j: j*right)
    first = [min(products(v, t))//W for v, t in zip(a, q)]
    total = 0
    for j in range(start, len(a)):
        for x, y in XBOX:
            if 100*right_x(j) >= R*x and 100*j*dx <= R*y:
                end = total + (min(first[j], 0) if integral else first[j])
                assert end > 0
                remember(out, ("prefix", x), end*dx//R)
        total += first[j]
    if mode >= 4:
        marks(out, left, right, a, q)
        return
    for k in range(40 if integral else 87, len(ak)):
        if right_x(k) < 4*R//5:
            continue
        rolling = 0
        for j in range(start, k+int(integral)):
            # Common k, outward addition, both possible endpoints of
            # the terminal partial cell. No minimization by separate terms.
            row = first[j]+mul(sub(ak[k], mul(a[j], diff[k-j])), qk[k])[0]
            if right_x(j) >= 4*R//5:
                val = rolling + (min(row, 0) if integral else row)
                remember(out, ("step", 0), val)
            rolling += row


def intermediate(T, initial, cap):
    def envelope(i, c):
        if i == 0:
            return W
        return isqrt(c*c*W**2*20**3//(100**2*i**3))+1

    amp = [reverse((-W, W), (i+1)*R//20, T)[1] for i in range(641)]
    f = [W//2 if i < 80 else envelope(i, 262) for i in range(641)]
    a = [min(W, envelope(i, 195)) for i in range(641)]
    worst = 0
    for i in range(641):
        for k in range(max(initial, i), 641):
            value = (f[i]*amp[i]*W + f[k]*amp[k]*W
                     + f[i]*a[max(0, k-i-1)]*amp[k])
            worst = max(worst, value)
    assert 10000*worst < cap*W**3
    print("intermediate", initial, F(up(worst, W**2), W))


def full():
    intermediate(MIN_T, 154, 9281)
    intermediate(8175*R//100, 260, 6600)
    for mode, upper in enumerate(BORDERS):
        out = {}
        if mode == 0:
            tile(out, 0, 0, upper*R//1000)
        else:
            left = BORDERS[mode-1]*R//1000
            while left < upper*R//1000:
                right = min(upper*R//1000, 221*left//220)
                tile(out, mode, left, right)
                left = right
        print("mode", mode, "integer minima, scale", W, out, flush=True)
        assert out.keys() == required(mode).keys()
        for label, bound in required(mode).items():
            assert out[label]*1000 > bound*W, (mode, label)


def spot():
    # A few normalization anchors only. No angular sweep or triangular sum.
    c, s = trig(1, 2)
    assert abs(c*c+s*s-P*P) < 10**7*P
    assert bessel(0) == (W, 0)
    g, dg = bessel(1)
    assert W-13_000_000 < g < W-12_000_000 and -W//399 < dg < -W//401
    # At x=cos(1/2), A_1=x, A_2=(5x^2-1)/4.
    a = fixed_angle(R//2, R//2)[0]
    assert a[1][0] <= c*W//P <= a[1][1]
    assert a[2][0] <= (5*c*c-P*P)*W//(4*P*P) <= a[2][1]
    assert scale((-5, -3), 4) == (-2, 0)
    print("point identities and outward division checked")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group(required=True)
    actions.add_argument("--receipt", action="store_true")
    actions.add_argument("--spot", action="store_true")
    actions.add_argument("--full", action="store_true")
    args = parser.parse_args()
    if args.receipt:
        receipt()
    elif args.spot:
        spot()
    else:
        full()
