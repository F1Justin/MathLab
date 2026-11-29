"""Outward-rounded compact-radius sign certificates for thresholds five through eight."""
import argparse
from functools import cache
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


@cache
def coefficients(threshold, k):
    a = acb_poly([ONE*h**k/factorial(h) for h in range(1, threshold)])
    b = acb_poly([factorial(threshold)*ONE*(h+threshold)**k/factorial(h+threshold)
                  for h in range(56)])
    assert 2*factorial(threshold)*(56+threshold)**3*9**56*10**17 < factorial(56+threshold)
    return a, b


def values(r, angle, k, small, threshold=5):
    """D^k A and D^k B. All B derivatives use the same normalization."""
    sine, cosine = angle.sin_cos()
    unit = acb(cosine, sine)
    z = r*unit
    if threshold != 5:
        a, b = coefficients(threshold, k)
        epsilon = arb(0, ONE/10**17)
        return z*a(z), unit**threshold*b(z)+acb(epsilon, epsilon)
    a = z*(1+z*(ONE*2**k/2+z*(ONE*3**k/6+z*(ONE*4**k/24))))
    if small:
        return a, unit**5*SERIES[k](z)+ERROR
    touchard = (1, z, z*(z+1), z*(1+z*(3+z)))[k]
    return a, touchard*z.exp()-(1 if k == 0 else 0)-a


def circle_box(left, right, u_left, u_right, threshold=5, first_row=N):
    radius = interval(left, right)
    u = interval(u_left, u_right)/first_row
    small = right <= 2
    cap = ANGLE_CAP if threshold == 5 else 3.15/threshold

    def at(t, k):
        return values(radius, t, k, small, threshold)

    def excluded(lo, hi):
        t = interval(lo, hi)
        if threshold != 5 and (radius*t.cos()).lower() >= 8:
            return True
        a, b = at(t, 1)
        if b.real > 0 and (threshold == 5 or u*a.real < 1):
            return True
        equation = ((1-u*a)*b.conjugate()).imag
        if equation > 0 or equation < 0:
            return True
        if threshold != 5 and hi < 0.24:
            # The equation vanishes at zero. Exclude additional roots using
            # the sign of its derivative throughout [0, hi].
            t = interval(0, hi)
            a, b = at(t, 1)
            aa, bb = at(t, 2)
            slope = (-u*aa*b.conjugate()-(1-u*a)*bb.conjugate()).real
            return slope > 0 or slope < 0
        return False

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

    low = extreme(0, cap, 15, False)
    if low is None:
        return True
    high = extreme(0, cap, 15, True)
    assert high is not None
    if high-low > 0.018:
        return False
    q = interval(low, high)
    if (radius*q.cos()).lower() >= 8:
        return True
    a, b = at(q, 1)
    marking = ((u*a-1)/b).real
    if not marking > 0:
        return False
    a, b = at(q, 2)
    curvature = u*a-marking*b
    h = ONE/16
    if not (q > h and q+h < PI):
        return False
    if threshold == 5:
        a, b = at(q+interval(-h, h), 3)
        third = abs(u*a-marking*b)
    else:
        bounds = []
        for j in range(-4, 4):
            a, b = at(q+h*interval(j, j+1)/4, 3)
            bounds.append(abs(u*a-marking*b).upper())
        third = max(bounds)
    kappa = curvature.real-third*h/3
    if not kappa > 0:
        return False
    prefactor = (first_row*abs(curvature)/(2*PI)).sqrt()
    core_error = prefactor*(4*third/(6*first_row*kappa**2) +
                            2*(-first_row*kappa*h**2/2).exp()/(first_row*kappa*h))
    if not core_error < ONE/2:
        return False

    # The true saddle maximizes the real exponent, so a single trial angle
    # gives a valid lower bound for its height on this entire parameter box.
    base_a, base_b = at(arb((low+high)/2), 0)

    def remote(lo, hi, depth):
        a, b = at(interval(lo, hi), 0)
        gap = (u*(base_a-a)-marking*(base_b-b)).real
        if first_row*gap > ONE/2 and core_error+PI*prefactor*(-first_row*gap).exp() < 7*ONE/10:
            return True
        if depth == 0:
            return False
        mid = (lo+hi)/2
        return remote(lo, mid, depth-1) and remote(mid, hi, depth-1)

    depth = 12 if threshold == 5 else 15
    return remote(0, arb(high)-h, depth) and remote(arb(low)+h, PI, depth)


def certify(left, right, threshold=5, first_row=N):
    stack = [(left, right, 0, 1)]
    count = 0
    while stack:
        l, r, u, v = stack.pop()
        if circle_box(l, r, u, v, threshold, first_row):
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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('threshold', type=int, nargs='?', choices=range(5, 9), default=5)
    parser.add_argument('--first-row', type=int)
    args = parser.parse_args()
    if args.first_row is None:
        args.first_row = 4500 if args.threshold == 8 else N
    assert args.first_row >= N
    assert arb(3.15/args.threshold) > PI/args.threshold
    assert arb(ANGLE_CAP) > PI/5 and 9+81+729*ONE/2+6561*ONE/6 < N
    radii = (3/16, 1/4, 1/2, 1, 2, 3, 4, 5, 6, 7, 8, 9)
    if args.threshold != 5:
        radii = radii[1:]
    total = 0
    for a, b in zip(radii, radii[1:]):
        count = certify(a, b, args.threshold, args.first_row)
        total += count
        print(f'[{a},{b}] certified on {count} boxes', flush=True)
    print('compact sign certificate:', total, 'boxes')
