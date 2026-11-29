"""Compact interval certificates for the folding and closing contours, j=5,6,7,8."""
import argparse
from functools import partial
from math import comb, factorial

from flint import acb, arb, ctx

from check_fold_five import (E3, ER3, ER4, L3, DCOS, SINC, I, ONE, PI, ZERO,
                             beta, box, envelope_cover, horner, integral_cover, pos)

Y_MAX = 3217/1024
K_MAX = 0.62000000000001
TAYLOR_RADIUS = 22*ONE/7
SINC_ERROR = arb(0, TAYLOR_RADIUS**24/factorial(25))
COS_ERROR = arb(0, 26*TAYLOR_RADIUS**24/factorial(27))


def coefficients(m, p, y):
    t = (p*y)**2
    powers = [p**k for k in range(m+1)]
    real = [sum((-1)**k*comb(h, 2*k)*t**k for k in range(h//2+1)) for h in range(m)]
    imag = [sum((-1)**k*comb(h, 2*k+1)*t**k for k in range((h+1)//2)) for h in range(m)]
    k_scaled = sum(powers[m-1-h]*(real[h]+imag[h])/factorial(h) for h in range(m))
    sinc = horner(SINC, y*y)+SINC_ERROR
    d_scaled = (sinc+p*y.cos())/k_scaled
    return t, powers, imag, k_scaled, sinc, d_scaled


def model(m, p, y):
    t, powers, imag, _, sinc, d_scaled = coefficients(m, p, y)
    z = 1+I*p*y
    d = powers[m-2]*d_scaled
    q = sinc-d_scaled*sum(powers[m-1-h]*imag[h]/factorial(h) for h in range(1, m))
    real_correction = d_scaled*sum(
        powers[m-h]/factorial(h) * sum(
            (-1)**k*comb(h, 2*k)*2*k*ONE*t**(k-1)/(2*k+1) for k in range(1, h//2+1))
        for h in range(2, m-1))
    imag_correction = d_scaled*sum(powers[m-1-h]*imag[h]/factorial(h) for h in range(1, m-1))
    sc = horner(DCOS, y*y)+COS_ERROR
    curvature = (sc+real_correction-2*q*p*p/(1+t))*y + I*(imag_correction-sinc-2*p*q/(1+t))
    polynomial = [d_scaled*sum(powers[m-2-h]*z**h/factorial(h) for h in range(m-k+1))/factorial(k)
                  for k in range(3, m+1)]
    sine, cosine = y.sin_cos()
    return (z, curvature, polynomial, -acb(cosine, sine), -p*q*z.conjugate()/z**2,
            p/z, pos(1-y/(14*ONE/5))/2, d, q)


def remainder(b, polynomial, exp_factor, log_factor, pz):
    w = b*pz
    if not (abs(b) < 7 and abs(w) < 4*ONE/5):
        raise ValueError(('series domain', abs(b), abs(w)))
    return horner(polynomial, b)+exp_factor*(horner(E3, b)+ER3)+log_factor*(horner(L3, w)+ER4)


def scale_check(m, p, y):
    # Positivity of K is needed even before the saddle parametrization is invoked.
    if not coefficients(m, p, y)[3] > 0:
        return False
    z, c, poly, e, l, pz, delta, d, q = model(m, p, y)
    if beta(p, d) < 0:
        return True
    g = remainder(-I*y, poly, e, l, pz)
    return abs(c.imag/2-g.real) < PI*(31*ONE/50)**2


def polynomial_loss(m, p, v, t):
    """[A(at) - Re A(at+iv)]/a^(m-2), with p=1/a."""
    return sum((-1)**(k+1)*comb(h, 2*k)*v**(2*k)*p**(m-h+2*k-2)*t**(h-2*k)/factorial(h)
               for h in range(2, m+1) for k in range(1, h//2+1))


def closing(m, part, p, y, v):
    t2, _, _, ks, _, d0 = coefficients(m, p, y)
    if not ks > 0:
        return False
    if d0 < 0:
        return True
    d0 = pos(d0)
    rho = (1+t2).sqrt()
    cost = (2*ONE/5)*p+(ONE/10)*d0*p**(m-4)
    if p.lower() > 0:
        beta_hi = beta(p, p**(m-2)*d0).upper()
        if beta_hi <= 0:
            return True
        if beta_hi < 1:
            direct = beta_hi*((PI+1)*PI.sqrt()/((7*ONE/25)*p.lower()*beta_hi.sqrt())).log()
            cost = min(cost.upper(), direct.upper())

    if part in ('horizontal', 'near'):
        start = (1+p**2*(y**2-36)).sqrt()
        distance = (36-y**2)/(1+start)
        if part == 'near':
            if 6*p > rho*(PI/m).sin():
                return True
            v = ONE
        t = 1-v*p**2*distance
        loss = v*distance*sum(p**(m-h)*sum(t**j for j in range(h))/factorial(h)
                              for h in range(1, m+1))
        loss += polynomial_loss(m, p, 6*ONE, t)-polynomial_loss(m, p, y, ONE)
        if part == 'near':
            b = arb('1.29') if y.lower() >= 2 else arb(2)
            return loss > b*ks+p**(m-4)/10
        return -d0*loss+y.cos()-(-p*v*distance).exp()*arb(6).cos()+cost < 0

    theta = PI*(ONE/m+(1-ONE/m)*v)
    exponent = rho*theta.cos()-1
    if not exponent < 0:
        return False
    # p=0 denotes a compactifying endpoint; the upper bound on positive p is uniform.
    exp_bound = (exponent.upper()/p.upper()).exp()
    if p.lower() > 0:
        exp_bound = min(exp_bound.upper(), (-(exponent/p).exp()*(rho*theta.sin()/p).cos()).upper())
    peak, loss = ZERO, ZERO
    for h in range(1, m+1):
        difference = sum(rho**j for j in range(h))/(rho+1)
        difference += sum((-1)**(k+1)*comb(h, 2*k)*t2**(k-1) for k in range(1, h//2+1))
        peak += p**(m-h)*difference/factorial(h)
        power = p**(m-2-h) if h <= m-2 else (1/p.upper())**(h-m+2)
        loss += power*rho**h*pos(1-(h*theta).cos())/factorial(h)
    return (d0*y*y*peak+y.cos()+exp_bound+cost).upper() < max(ZERO, d0.lower())*max(ZERO, loss.lower())


def cover(test, intervals, weights):
    stack = [intervals]
    count = 0
    while stack:
        cell = stack.pop()
        if test(*(box(*pair) for pair in cell)):
            count += 1
            continue
        i = max(range(len(cell)), key=lambda j: weights[j]*(cell[j][1]-cell[j][0]))
        a, b = cell[i]
        if (b-a)*weights[i] < 1e-7:
            raise ArithmeticError(('unresolved parameter box', cell))
        mid = (a+b)/2
        for half in ((a, mid), (mid, b)):
            stack.append(cell[:i]+(half,)+cell[i+1:])
    return count


def competing_arc_example():
    # Proposed independently for j=6. This different contour rises above its saddle.
    a, n = arb(6), arb(336)
    q = (690-n)/(6-n*(-a).exp())
    scaled_n = n*(1-q*(-a).exp())
    radius = (36+4*PI**2).sqrt()
    w = acb(1, (radius**2-1).sqrt())

    def polynomial(z):
        return sum(z**h/factorial(h) for h in range(1, 6))

    at_w = polynomial(w).real-q*(w-a).exp().real-scaled_n*(radius/a).log()
    assert at_w-(polynomial(a)-q) > 120
    print('height-2pi return arc exceeds its real saddle by more than 120', flush=True)


def large_radius_bounds(m):
    """Scalar inequalities for the analytic closing proof on a >= 1024."""
    p = ONE/1024
    rho = (1+(PI*p)**2).sqrt()
    assert rho**m/(1-m*p) < 101*ONE/100
    assert 101*PI**2/200 < 5
    assert 2*(1-(PI/14).cos()) > ONE/20
    allowance = 202*ONE*m**2/(100*factorial(m))+p**(m-4)/10
    assert (m/(20*p)-5*m**2)/factorial(m) > allowance
    assert (m-1)*(6*p/(1-36*p**2).sqrt()).atan() < PI/2
    assert ((m-2)*(6*p).atan()).cos() > 99*ONE/100
    assert (99*ONE/100)*(36-PI**2)/2 > 12
    assert 12*ONE/factorial(m-2) > allowance
    assert 7*(PI/8).atan() < PI
    print('analytic closing estimates from a=1024 to infinity verified', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('threshold', type=int, choices=(5, 6, 7, 8))
    parser.add_argument('--bins', type=int, choices=(16, 32), default=16)
    parser.add_argument('--precision', type=int, choices=(96, 128), default=96)
    args = parser.parse_args()
    ctx.prec = args.precision
    m = args.threshold-1
    large_radius_bounds(m)
    if args.threshold == 6:
        competing_arc_example()
    assert PI < arb(Y_MAX) < TAYLOR_RADIUS and arb(K_MAX) > 31*ONE/50
    assert 2/arb(1).tan() < arb('1.29') and 8*(1-(-arb(13)/8).exp()) > arb('6.4')
    close = (PI+1)*PI.sqrt()*8*(8/(arb('0.8')*ONE.exp())).sqrt()*(-arb('6.4')).exp()
    assert close < arb('0.20')
    assert (16*ONE/15)*(5*ONE/4).sqrt()*(40*ONE/12)*(-arb(144)/40).exp() < arb('0.11')
    base = ((0, 1/8), (0, Y_MAX))
    print('K and phase-scale bounds:', cover(partial(scale_check, m), base, (8, 1)), flush=True)
    for part in ('horizontal', 'near', 'far'):
        last = (0, 0) if part == 'near' else (0, 1)
        print(part, cover(partial(closing, m, part), base+(last,), (8, 0.4, 3)), flush=True)
    parameters = partial(model, m)
    envelope_cover(parameters, remainder, Y_MAX)
    integral_cover(args.bins, parameters, remainder, Y_MAX, K_MAX)
