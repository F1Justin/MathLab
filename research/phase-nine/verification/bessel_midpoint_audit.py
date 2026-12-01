"""Independent Arb check of the decorated Bessel bound using midpoint panels.

Proves positive margin by interpolation between the two integral endpoint
bounds, independent of the original Simpson/downward-slope checks.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import json
from flint import arb, ctx


def check(condition, where):
    if not condition:
        raise ArithmeticError(where)


def audit():
    ctx.prec = 144
    mesh = 128
    h = arb(1)/mesh
    gp_mid = []
    for k in range((160+1)*mesh):
        x = (k+arb(1)/2)*h
        gp_mid.append(-2*x.bessel_j(2)/x)
    total = 0
    for j in range(1, 52):
        # Our brackets have different endpoints and use the same spacing proof.
        sgn = (-1)**(j-1)
        left, right = j*arb.pi()+arb(2)/5, j*arb.pi()+arb(11)/10
        check(left.bessel_j(1)*sgn > 0 and right.bessel_j(1)*sgn < 0,
              ("bracket", j))
        for _ in range(85):
            middle = (left+right)/2
            sign = sgn*middle.bessel_j(1)
            if sign > 0:
                left = middle
            else:
                check(sign < 0, ("bisection", j))
                right = middle
        c = left.union(right)
        if j == 51:
            check(c > 160, "terminal root")
            break
        check(c < 160, "root below cutoff")
        denominator = -2*c.bessel_j(2)/c
        d = abs(denominator)
        # g'(0)=g(c)=0 and |g''|<=1 give a signed margin through 1/16.
        start = arb(1)/16
        check(start**2*(1+start/(2*d)) < arb(7)/8, ("start", j))
        count = int((c*mesh).upper().ceil().unique_fmpz())
        midpoint_sum = arb(0)
        previous_lower = arb(0)
        for n in range(1, count+1):
            t = n*h
            v = c-(t-h/2)
            gv = 2*v.bessel_j(1)/v
            midpoint_sum += h*gp_mid[n-1]*gv/denominator
            # Product has second derivative at most 4; midpoint error h^3/24.
            lower = 7*t/8-midpoint_sum-t*h**2/(6*d)
            if (n-1)*16 >= mesh:
                # For a twice differentiable function, its linear interpolant
                # on a panel is within h^2 ||f''||_infty/8. Here ||L''||<=2/d.
                cap = h*h/(4*d)
                check(previous_lower > cap and lower > cap, ("panel", j, n))
            previous_lower = lower
        total += count
    return {"roots": 50, "panels": total, "mesh": "1/128",
            "bits": ctx.prec, "method": "midpoint and chord error",
            "certified_strict_lower_bound": "L(T)>T/8 for 0<T<=c"}


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
