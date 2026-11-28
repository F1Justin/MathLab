"""Certify a nonreal root pair for P_(800000,17) with python-flint 0.9.0."""
import math

from flint import acb, arb, ctx


ctx.prec = 96
one = arb(1)
pi = arb.pi()
n = 800_000
threshold = 17
rho = arb("11.140718")
angle = arb("0.53069533")
delta = arb("0.006")
scale = arb(100_000)
coefficients = [one / math.factorial(h) for h in range(threshold)]


def unit(t):
    return acb(t.cos(), t.sin())


def bell_tail(z, exponential, start):
    polynomial = acb(0)
    for h in range(start-1, -1, -1):
        polynomial = polynomial*z + coefficients[h]
    return exponential - polynomial


z0 = rho*unit(angle)
e0 = z0.exp()
b0 = bell_tail(z0, e0, threshold)
w = (n-z0*e0)/(z0*bell_tail(z0, e0, threshold-1))
action0 = e0 + w*b0
assert w.imag > 0
target = -(w*b0).imag/scale
assert target > arb("0.00684")


def certify_outer(lo, hi, level=0):
    z = z0*unit(lo.union(hi))
    exponential = z.exp()
    loss = action0.real - (exponential + w*bell_tail(z, exponential, threshold)).real
    if loss > 28:
        return 1
    if level >= 30:
        raise AssertionError("The outer arc did not certify")
    mid = (lo+hi)/2
    return certify_outer(lo, mid, level+1) + certify_outer(mid, hi, level+1)


def certify_central():
    curvature = None
    slope = None
    for k in range(-96, 96):
        t = (delta*k/96).union(delta*(k+1)/96)
        z = z0*unit(t)
        exponential = z.exp()
        d_b = z*bell_tail(z, exponential, threshold-1)
        d2_b = d_b + z*z*bell_tail(z, exponential, threshold-2)
        kappa = (z+z*z)*exponential + w*d2_b
        derivative = abs(w*d_b)/scale
        if curvature is None:
            curvature, slope = kappa, derivative
        else:
            curvature = acb(curvature.real.union(kappa.real), curvature.imag.union(kappa.imag))
            slope = slope.union(derivative)
    return curvature, slope.upper()


def verify():
    boxes = certify_outer(-pi, -delta) + certify_outer(delta, pi)
    curvature, derivative = certify_central()
    lo, hi = curvature.real.lower(), curvature.real.upper()
    imag = abs(curvature.imag).upper()
    assert lo > 0
    gaussian = (2*pi).sqrt()
    outer = 2*pi*arb(-28).exp()
    lost_gaussian = 2*(-hi*delta**2/2).exp()/(hi*delta)
    denominator = gaussian/hi.sqrt() - lost_gaussian - imag*gaussian/(2*lo*lo.sqrt()) - outer
    radial = abs(w)*bell_tail(acb(rho), rho.exp(), threshold).real/scale
    numerator = 2*derivative/lo + 2*radial*outer
    assert denominator > arb("0.00059")
    assert numerator/denominator < arb("0.00181")
    assert numerator < denominator*target
    print(f"{boxes} certified outer intervals. The normalized negative imaginary part exceeds 0.00503.")
    print("P_(800000,17) has a nonreal conjugate root pair.")


if __name__ == "__main__":
    verify()
