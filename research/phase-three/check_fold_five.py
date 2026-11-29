"""Threshold-five fold and closing-contour certificate. Requires python-flint 0.9.0.

All pass/fail decisions use outward-rounded Arb bounds. Binary endpoints only
generate a cover. See all_rows_five.md for the normalization and definitions.
"""

import math
from collections import Counter
from flint import arb, acb, ctx

ctx.prec = 72
ONE = arb(1)
ZERO = arb(0)
I = acb(0, 1)
PI = arb.pi()


def box(a, b):
    return arb(a).union(arb(b))


def pos(z):
    return max(z.lower(), ZERO).union(max(z.upper(), ZERO))


def horner(c, z):
    t = c[-1]
    for a in reversed(c[:-1]):
        t = a + t * z
    return t


def abserr(t):
    return acb(arb(0, t), arb(0, t))


SINC = [(-1) ** i * ONE / math.factorial(2 * i + 1) for i in range(12)]
DCOS = [(-1) ** i * (2 * i + 2) * ONE / math.factorial(2 * i + 3) for i in range(12)]
ER1 = arb(0, PI**24 / math.factorial(25))
ER2 = arb(0, 26 * PI**24 / math.factorial(27))
E3 = [ONE / math.factorial(3 + i) for i in range(25)]
ER3 = abserr(2 * arb(7) ** 25 / math.factorial(28))
L3 = [(-1) ** i * ONE / (i + 3) for i in range(30)]
ER4 = abserr((ONE * 4 / 5) ** 30 / (33 * (1 - ONE * 4 / 5)))


# All remainder bounds are for |b|<=7 and |b/z|<=4/5; below algebraically or checked.
def parameters(p, y):
    y2 = y * y
    ss = horner(SINC, y2) + ER1
    sc = horner(DCOS, y2) + ER2
    sy, cy = y.sin(), y.cos()
    z = 1 + I * p * y
    den = 2*ONE/3+3*p/2+2*p**2+p**3-(2*p**2/3+p**3/2)*y2
    d0 = (p*cy+ss)/den
    d = p**2*d0
    Q = ss-d0*(ONE/2+p+p**2*(1-y2/6))
    curvature_over_y=(sc-d/3-2*Q*p**2/(1+(p*y)**2))*y + I*((p+p**2)*d0-ss-2*p*Q/(1+(p*y)**2))
    expo=acb(cy,sy)
    G1=((d+p*d0*z)/6, d/24)
    G2=-expo
    G3=-p*Q*z.conjugate()/z**2
    delta=pos(1-y/(14*ONE/5))/2
    return z, curvature_over_y, G1, G2, G3, p / z, delta, d, Q


def cubic_factor(b, A, B, C, pz):
    w = b * pz
    if not (abs(b) < 7 and abs(w) < 4 * ONE / 5):
        raise ValueError(("series domain", abs(b), abs(w)))
    e = horner(E3, b) + ER3
    return A[0] + b*A[1] + B * e + C * (horner(L3, w) + ER4)


def profile(ad):
    if ad.upper() <= 1:
        return ONE, ONE
    if ad.lower() >= 2:
        return ZERO, ZERO
    # profile factor and negative displacement slope
    if ad.lower() >= 1 and ad.upper() <= 2:
        return 2 / ad - 1, -ONE
    if ad.lower() >= 1:
        return pos(2 / ad - 1), box(-1, 0)
    if ad.upper() <= 2:
        v = box(1, ad.upper())
        return (2 / v - 1).union(ONE), box(-1, 1)
    return box(0, 1), box(-1, 1)


def envelope(p_range, y_range, offset_range, negative_offset, model=parameters, remainder=cubic_factor):
    p = box(*p_range)
    y = box(*y_range)
    x = box(*offset_range)
    z, C, A, B, L, pz, D, bb, Q = model(p, y)
    if bb < 0:
        return True
    if negative_offset:
        dr = -y * x
    else:
        dr = x
        if dr.lower() + y.lower() > 6:
            return True
    k, _ = profile(abs(dr))
    t = I - D * k
    b = dr * t
    try:
        g = remainder(b, A, B, L, pz)
    except ValueError:
        return False
    a = (C * t * t / 2).real
    b3 = (t**3 * g).real
    if negative_offset:
        return a - x * b3 < -ONE / 40
    if b3 <= 0 and a < -ONE / 40:
        return True
    return (a + ONE / 40) * y + dr * b3 < 0


def envelope_cover(model=parameters, remainder=cubic_factor, y_max=2):
    co = Counter()
    for negative_offset in (True, False):
        st = [
            (
                (0, 1 / 8),
                (0, y_max),
                (0, 1 if negative_offset else 6),
            )
        ]
        while st:
            seg = st.pop()
            if envelope(*seg, negative_offset, model, remainder):
                co["boxes"] += 1
                continue
            weights = [7, 1, 2.3 if negative_offset else 0.8]
            idx = max(range(3), key=lambda i: (seg[i][1] - seg[i][0]) * weights[i])
            a, b = seg[idx]
            m = (a + b) / 2
            if b - a < 1e-5:
                raise ArithmeticError(("envelope", seg, negative_offset))
            for w in ((a, m), (m, b)):
                st.append(seg[:idx] + (w,) + seg[idx + 1 :])
    print("envelope", dict(co), flush=True)


def beta(p, d):
    if p.lower() <= 0:
        e = box(0, (-1 / p.upper()).exp().upper())
    else:
        e = (-1 / p).exp()
    return d - e


def central_integral(seg, sn=8, model=parameters, remainder=cubic_factor):
    p, y, h = [box(*a) for a in seg]
    z, C, A, B, L, pz, D, d, Q = model(p, y)
    bta = beta(p, d)
    eta = h * y
    if (
        bta < 0
        or bta.upper() < (y**3 * h**2).lower()
        or bta.lower() > (y**3 * h**2).upper()
    ):
        return "empty"
    if not (12 * eta + y < 6):
        return None
    lowest = arb(0)
    for j in range(-12 * sn, 12 * sn):
        s = arb(2 * j + 1, 1) / (2 * sn)
        vcheck = 1 + h * s
        if vcheck.upper() < 0:
            continue
        ad = abs(s * eta)
        k, sl = profile(ad)
        sc = (I - D * k) * s
        b = sc * eta
        try:
            g = remainder(b, A, B, L, pz)
        except ValueError:
            return None
        H = C * sc**2 / 2 + h * sc**3 * g
        e = H.real
        emax = (-(s**2) / 40).upper()
        # global envelope certificate allows this one-sided clipping
        if e.upper() > emax:
            e = box(min(e.lower(), emax), emax)
        amp = (1 + I * D * sl) / (z + p * b)
        val = (amp.real * H.imag.cos() - amp.imag * H.imag.sin()) * e.exp()
        lo = val.lower()
        if vcheck.lower() < 0:
            lo = min(ZERO, lo)
        lowest += lo
    return lowest / sn


def integral_cover(N=16, model=parameters, remainder=cubic_factor, y_max=2, k_max=0.54000000000001):
    co = Counter()
    st = [((0, 1 / 8), (0, y_max), (0, k_max))]
    while st:
        seg = st.pop()
        v = central_integral(seg, N, model, remainder)
        if v == "empty":
            co["empty"] += 1
            continue
        if v is not None and v > ONE / 2:
            co["integral"] += 1
            continue
        weights = [10, 1, 3.5]
        idx = max(range(3), key=lambda i: (seg[i][1] - seg[i][0]) * weights[i])
        a, b = seg[idx]
        m = (a + b) / 2
        if b - a < 1e-5:
            raise ArithmeticError(("int", seg, v))
        for w in ((a, m), (m, b)):
            st.append(seg[:idx] + (w,) + seg[idx + 1 :])
        co["split"] += 1
    print("integral", dict(co), flush=True)


def closing_and_middle():
    """Scalar estimates for the quartic term, circular closing arcs and local errors."""
    assert arb(3217)/1024 > PI
    assert (22*ONE/7)**26 / math.factorial(27) < ONE/10**14
    p = arb(1,1)/16
    # [2/3,889/1000], slightly enlarged
    k0 = arb(4667,667)/6000   # lower = 2/3, upper = 0.889
    for i in range(3217):
        Y = arb(2*i+1,1)/2048
        s = arb(0)
        for k in reversed(range(13)):
            s = (-Y**2)*s + arb(1)/math.factorial(2*k+1)
        s += arb(0,1)/10**14   # (22/7)^26 / 27!
        co = Y.cos()
        assert (arb(45)/100*Y**2-arb(160)/100)*(s+p*co)+(arb(1)/5+co)*k0 < 0
        if i >= 2048:
            assert s-co > arb(86)/100 and Y*Y.sin() < 2

    def dec(text):
        return arb(text)
    # Horizontal and low-angle circle. Their normalized losses are concave
    # quadratics in p=1/a; test their endpoints after using xi/a>=sqrt(1-d/64).
    for ymax, shift, target in [(PI, 32, dec('1.33')), (arb(2), 36, dec('2.64'))]:
        for p in (ZERO, ONE/8):
            xi_low = (1-ONE*shift/64).sqrt()
            loss = 9*(1-shift*p*p)+18*p*xi_low-36*p*p-ymax**2*(p*p+p+ONE/2)/2
            assert loss > target
    assert 8*(1-(-arb(13)/8).exp()) > dec('6.4')
    assert 2/arb(1).tan() < dec('1.29')
    assert (8*((1+(PI/8)**2).sqrt()/arb(2).sqrt()-1)).exp() < dec('0.15')
    # Far circle near pi/2, then away from both multiples, then near pi.
    for l, h in [('0','0.11'),('0.11','0.20'),('0.20','0.30')]:
        l,h = dec(l),dec(h)
        assert 64*(1-(4*l).cos())/24 + 8*(1-(3*h).sin())/6 + (1+(2*h).cos())/2 > dec('1.70')
    assert 64*(1-dec('1.2').cos())/24 > dec('1.70')
    assert 8*(1+dec('0.9').cos())/6 > dec('1.70')
    assert ONE/3 + (dec('1.5')*(1+(PI/8)**2).sqrt()+3)/(6*8) + ONE/64 + ONE/1024 < dec('0.45')
    # Positive Gaussian curvature and main term in the vertical region.
    assert 1+dec('0.684')*(1+arb(100).sqrt())/64+2*dec('0.456')*(1+(PI/8)**2)/8 < dec('1.27')
    assert dec('0.78')-dec('1.27')/4 > dec('0.46')
    assert 1/((1+(PI/8)**2)*2).sqrt() > dec('0.65')
    k,h,L = dec('0.46'),dec('0.75'),arb(93)
    err = 4*dec('1.27')/(6*L*k*k)+2/(8*L*k)+(6+2/(L*k*h))*(-L*k*h*h/2).exp()
    assert L.sqrt()*err/2 < dec('0.25')
    close = (PI+1)*8*(8/(dec('0.8')*ONE.exp())).sqrt()*(-dec('6.4')).exp()
    assert close/2 < dec('0.055') and close*PI.sqrt() < dec('0.20')
    assert (16*ONE/15)*(5*ONE/4).sqrt()*(40*ONE/12)*(-arb(144)/40).exp() < dec('0.11')
    assert dec('1.25')/2+dec('0.052')+ONE/6+ONE/18 < PI*dec('0.54')**2
    print('closing arcs, curvature and scalar integral errors verified', flush=True)


if __name__ == '__main__':
    assert arb(0.54000000000001) > 27*ONE/50
    closing_and_middle()
    envelope_cover()
    integral_cover()
