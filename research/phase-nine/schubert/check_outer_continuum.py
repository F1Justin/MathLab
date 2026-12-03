"""Enclose all finite-prefix Jacobi node inequalities over continuous reciprocal-rank strips."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse
from fractions import Fraction as F
from functools import lru_cache
import json
from math import comb, factorial

from flint import arb, ctx

from check_bessel import root


DEGREE = 4
TAYLOR = 8


def ball(q):
    return arb(q.numerator) / q.denominator if isinstance(q, F) else arb(q)


def poly_add(left, right, scale=F(1)):
    out = dict(left)
    for k, v in right.items():
        out[k] = out.get(k, F(0)) + scale * v
    return {k: v for k, v in out.items() if v}


def poly_mul(left, right):
    out = {}
    for k, v in left.items():
        for m, w in right.items():
            out[k+m] = out.get(k+m, F(0)) + v*w
    return {k: v for k, v in out.items() if v}


@lru_cache(maxsize=None)
def shoulder_polynomials(sphere):
    """Coefficients of sinc(theta(1+v)/2)^p sinc(theta(1-v)/2)^p."""
    raw = []
    for k in range(DEGREE+1):
        row = {}
        for i in range(k+1):
            j = k-i
            left = {v: F(comb(2*i, v)) for v in range(2*i+1)}
            right = {v: F((-1)**v*comb(2*j, v)) for v in range(2*j+1)}
            factor = F((-1)**k, 4**k*factorial(2*i+1)*factorial(2*j+1))
            row = poly_add(row, poly_mul(left, right), factor)
        raw.append(row)
    # If P=S^p and S(0)=1, S P'=p P S' determines successive coefficients.
    p = F(2*sphere-1, 2)
    power = [{0: F(1)}]
    for k in range(1, DEGREE+1):
        row = {}
        for i in range(1, k+1):
            row = poly_add(row, poly_mul(raw[i], power[k-i]), ((p+1)*i-k)/k)
        power.append(row)
    if any(v % 2 for row in power for v in row):
        raise ArithmeticError("odd coefficient in an even Mehler weight")
    return power


@lru_cache(maxsize=None)
def sphere_derivative_coefficients(sphere, order):
    """Bessel coefficients for d^order E_sphere cos(xv), with v=cos(alpha)."""
    # Multiply cos(alpha)^order by (1-cos(alpha)^2)^sphere. The constant
    # Fourier coefficient of sin(alpha)^(2*sphere) normalizes the measure.
    normal = F(comb(2*sphere, sphere), 4**sphere)
    out = {}
    for j in range(sphere+1):
        m = order+2*j
        prefactor = F((-1)**j*comb(sphere, j), 2**m) / normal
        for step in range(m+1):
            k = abs(m-2*step)
            sign = (-1)**((order+k)//2)
            out[k] = out.get(k, F(0)) + prefactor * comb(m, step)*sign
    return tuple((k, ball(v)) for k, v in out.items() if v)


@lru_cache(maxsize=None)
def basis(anchor, sphere):
    x = arb(anchor)/4
    maximum = TAYLOR+2*DEGREE
    bessel = [x.bessel_j(k) for k in range(maximum+2*sphere+1)]
    return tuple(sum((weight*bessel[k] for k, weight in sphere_derivative_coefficients(sphere, order)), arb(0))
                 for order in range(maximum+1))


class Mehler:
    def __init__(self, theta):
        self.theta = theta
        self.coefficients = {}
        for sphere in (1, 2):
            moments = [arb(0) for _ in range(DEGREE+1)]
            power = arb(1)
            for row in shoulder_polynomials(sphere):
                for v, q in row.items():
                    moments[v//2] += ball(q)*((-1)**(v//2))*power
                power *= theta*theta
            self.coefficients[sphere] = moments
        ratio = theta.abs_upper()/2
        self.weight_error = 8*ratio**(2*DEGREE+2)/(1-ratio**2)
        self.anchors = {}

    def value(self, x, sphere):
        anchor = round(4*float(x.mid()))
        key = (anchor, sphere)
        if key not in self.anchors:
            values = basis(anchor, sphere)
            factors = self.coefficients[sphere]
            coefficients = []
            for k in range(TAYLOR+1):
                approx = sum((q*values[k+2*j] for j, q in enumerate(factors)), arb(0))
                coefficients.append((approx+arb(0, self.weight_error))/factorial(k))
            self.anchors[key] = coefficients
        step = x-arb(anchor)/4
        result = arb(0)
        for coeff in reversed(self.anchors[key]):
            result = result*step+coeff
        remainder = step.abs_upper()**(TAYLOR+1)/factorial(TAYLOR+1)
        return result+arb(0, remainder)


def covers(index, lo, hi, mesh, c):
    d = ball(lo).union(ball(hi))
    z = d/(1+3*d/2)
    lam = c.union(c/(1-z*z).sqrt())
    ell = lam/(1+3*d/2)
    theta = ell*d
    u, r = theta.sin(), theta.cos()
    phi = Mehler(theta)
    # Normalization from A contributes (theta/sin(theta))^2, positive and
    # bounded at theta=0. The analogous factors for B cancel identically.
    scale = arb(1).union(1/(1-theta**2/6)**2)
    den = phi.value(ell*(1+d/2), 2)
    if den.contains(0):
        raise ArithmeticError(f"denominator root {index} strip {lo}..{hi}")
    scale /= (1-d)*den
    b = 1-5*u*u/4
    alpha = (2+d)/(1-d)
    drifts = [arb(1), (1+alpha*b)/3, 1-alpha*u*u/4]
    margins = [arb(0) for _ in drifts]
    # Subtract the exact constant loss at height zero, normalized by m n.
    offsets = [d, d*(1+2*alpha*b)/3, 2*d*(1-alpha*u*u/4)]
    minimum = [None]*3
    hmin = max(F(1, 8), 129*lo)
    for k in range(mesh):
        left, right = F(k, mesh), F(k+1, mesh)
        # For t in this panel, the j belonging to ((j-1)/n,j/n] satisfies
        # t <= j/n <= t+d. Truncation of this range at 1 would only sharpen it.
        x = ball(left).union(ball(right+hi))
        left_b = phi.value(ell*(x+d/2), 2)
        shifted_b = phi.value(ell*(x-d/2), 2)
        a = phi.value(ell*(1-x+3*d/2), 1)
        common = scale*a
        costs = [common*(x-d)*left_b,
                 common*((7*x-10*d)*left_b+5*(x-2*d)*r*shifted_b)/12,
                 common*(x-2*d)*(3*left_b+r*shifted_b)/4]
        if left <= hi:
            costs = [v.union(arb(0)) for v in costs]  # j=1 is absent
        for group in range(3):
            lower_slope = (drifts[group]-costs[group]).lower()
            start = margins[group]
            end = (start+lower_slope/mesh).lower()
            if right >= hmin:
                first = (start+ball(max(left, hmin)-left)*lower_slope).lower()
                for value in (first, end):
                    lower = (value-offsets[group]).lower()
                    if minimum[group] is None or lower < minimum[group]:
                        minimum[group] = lower
                    if not lower > 0:
                        return False, (k, group, str(lower))
            margins[group] = end
    return True, tuple(str(v) for v in minimum)


def run(first, last, strips, mesh, depth):
    ctx.prec = 96
    work = []
    for index in range(first, last+1):
        c = root(index)
        if not c < 53:
            raise ArithmeticError(f"unexpected root {index}")
        pending = [(F(j,257*strips), F(j+1,257*strips), 0) for j in range(strips)]
        leaves = 0
        min_margin = None
        while pending:
            lo,hi,level = pending.pop()
            ok, info = covers(index,lo,hi,mesh,c)
            if ok:
                leaves += 1
                lower = min(arb(v).lower() for v in info)
                if min_margin is None or lower < min_margin:
                    min_margin = lower
            elif level < depth:
                mid = (lo+hi)/2
                pending.extend([(lo,mid,level+1),(mid,hi,level+1)])
            else:
                raise ArithmeticError(f"unresolved root {index} strip {lo}..{hi}, panel/group/bound {info}")
        work.append({"index":index,"parameter_strips":leaves,"certified_margin":str(min_margin)})
    return {"mesh":mesh,"initial_strips":strips,"precision":ctx.prec,"nodes":work}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--first",type=int,default=2)
    parser.add_argument("--last",type=int,default=16)
    parser.add_argument("--strips",type=int,default=4)
    parser.add_argument("--mesh",type=int,default=512)
    parser.add_argument("--depth",type=int,default=4)
    args = parser.parse_args()
    print(json.dumps(run(args.first,args.last,args.strips,args.mesh,args.depth),sort_keys=True))
