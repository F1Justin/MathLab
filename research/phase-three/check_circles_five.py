"""Outward-rounded sign certificate on the compact radius range at threshold five."""
from math import factorial
from flint import acb, acb_poly, arb, ctx

ctx.prec = 80
ONE, PI = arb(1), arb.pi()
N = 4097
ANGLE_CAP = 81 / 128
SERIES = [acb_poly([120*ONE*(m+5)**k/factorial(m+5) for m in range(26)])
          for k in range(4)]
assert 2*120*31**3*2**26*10**19 < factorial(31)
ERROR = acb(arb(0, ONE/10**19), arb(0, ONE/10**19))


def interval(a, b):
    return arb(a).union(arb(b))


def values(r, angle, k, small):
    """D^k A and D^k B. All B derivatives use the same normalization."""
    sine, cosine = angle.sin_cos()
    unit = acb(cosine, sine)
    z = r*unit
    a = z*(1+z*(ONE*2**k/2+z*(ONE*3**k/6+z*(ONE*4**k/24))))
    if small:
        return a, unit**5*SERIES[k](z)+ERROR
    touchard = (1, z, z*(z+1), z*(1+z*(3+z)))[k]
    return a, touchard*z.exp()-(1 if k == 0 else 0)-a


def circle_box(left, right, u_left, u_right):
    radius = interval(left, right)
    u = interval(u_left, u_right)/N
    small = right <= 2

    def excluded(lo, hi):
        a, b = values(radius, interval(lo, hi), 1, small)
        if b.real > 0:
            return True
        equation = ((1-u*a)*b.conjugate()).imag
        return equation > 0 or equation < 0

    def extreme(lo, hi, depth, upper):
        if excluded(lo, hi):
            return None
        if depth == 0:
            return hi if upper else lo
        mid = (lo+hi)/2
        halves = ((mid, hi), (lo, mid)) if upper else ((lo, mid), (mid, hi))
        for a, b in halves:
            endpoint = extreme(a, b, depth-1, upper)
            if endpoint is not None:
                return endpoint
        return None

    low = extreme(0, ANGLE_CAP, 15, False)
    if low is None:
        return True
    high = extreme(0, ANGLE_CAP, 15, True)
    assert high is not None
    if high-low > 0.018:
        return False
    q = interval(low, high)
    if (radius*q.cos()).lower() >= 8:
        return True
    a, b = values(radius, q, 1, small)
    marking = ((u*a-1)/b).real
    if not marking > 0:
        return False
    a, b = values(radius, q, 2, small)
    curvature = u*a-marking*b
    h = ONE/16
    if not (q > h and q+h < PI):
        return False
    a, b = values(radius, q+interval(-h, h), 3, small)
    third = abs(u*a-marking*b)
    kappa = curvature.real-third*h/3
    if not kappa > 0:
        return False
    prefactor = (N*abs(curvature)/(2*PI)).sqrt()
    core_error = prefactor*(4*third/(6*N*kappa**2) +
                            2*(-N*kappa*h**2/2).exp()/(N*kappa*h))
    if not core_error < ONE/2:
        return False

    # The true saddle maximizes the real exponent, so a single trial angle
    # gives a valid lower bound for its height on this entire parameter box.
    base_a, base_b = values(radius, arb((low+high)/2), 0, small)

    def remote(lo, hi, depth):
        a, b = values(radius, interval(lo, hi), 0, small)
        gap = (u*(base_a-a)-marking*(base_b-b)).real
        if N*gap > ONE/2 and core_error+PI*prefactor*(-N*gap).exp() < 7*ONE/10:
            return True
        if depth == 0:
            return False
        mid = (lo+hi)/2
        return remote(lo, mid, depth-1) and remote(mid, hi, depth-1)

    return remote(0, arb(high)-h, 12) and remote(arb(low)+h, PI, 12)


def certify(left, right):
    stack = [(left, right, 0, 1)]
    count = 0
    while stack:
        l, r, u, v = stack.pop()
        if circle_box(l, r, u, v):
            count += 1
            continue
        if r-l < 1e-5 and v-u < 0.001:
            raise ArithmeticError(('unresolved radius and normalized inverse row', l, r, u, v))
        if (r-l)/max(1, l) > (v-u)*max(0.0001, (r/9)**4*0.07):
            mid = (l+r)/2
            stack.extend(((l, mid, u, v), (mid, r, u, v)))
        else:
            mid = (u+v)/2
            stack.extend(((l, r, u, mid), (l, r, mid, v)))
    return count


if __name__ == '__main__':
    assert arb(ANGLE_CAP) > PI/5 and 9+81+729*ONE/2+6561*ONE/6 < N
    radii = (3/16, 1/4, 1/2, 1, 2, 3, 4, 5, 6, 7, 8, 9)
    total = 0
    for a, b in zip(radii, radii[1:]):
        count = certify(a, b)
        total += count
        print(f'[{a},{b}] certified on {count} boxes', flush=True)
    print('compact sign certificate:', total, 'boxes')
