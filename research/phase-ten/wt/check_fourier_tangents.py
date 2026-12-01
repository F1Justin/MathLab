"""A rational spectral-factor separator with three independently tilted tangents."""
import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path
import sys

NINE = Path(__file__).resolve().parents[2] / 'phase-nine'
sys.path.insert(0, str(NINE))
from compute_guard import require_worker

spec = importlib.util.spec_from_file_location('centered_separator', NINE / 'fourier/check_separation.py')
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)


def certificate():
    require_worker()
    eta, step, gap = F(711, 50000), F(16, 5), F(7, 20_000_000)
    vector = [145, -493, 851, -1000, 851, -493, 145]
    tilts = [F(1054, 1000), F(1213, 1000), F(1001, 1000)]
    norm = sum(map(abs, vector))**2
    weights = [F((1 if j == 0 else 2) * sum(a*b for a, b in zip(vector, vector[j:])), norm)
               for j in range(len(vector))]
    assert all((-1)**j*w > 0 for j, w in enumerate(weights))
    # The negative weights require a positive Fourier root through 5h.
    # On [15,63/4] sin(t) <= 3/4. Beyond 63/4 it is nonpositive through 16.
    boundary = F(63, 4)
    assert 5*step == 16 and 5*F(22,7) < boundary < 16 < 6*F(314,100)
    assert 5*F(22,7)-15 < F(3,4) and boundary-5*F(314,100)<F(3,4)
    assert min((F(25,36))**2, (F(28,225))**2,
               (2*(boundary-F(3,4))/boundary**2)**2, F(1,8)**2) > eta
    upper = weights[0]
    slopes = [F(0)]
    residual = F(0)
    for j, w in enumerate(weights[1:], 1):
        g0, g1 = base.root_interval(j*step)
        if w > 0:
            s = tilts[j//2-1]*g1
            upper += w*(g1*g1 + s*s)/(2*s)
            lo = hi = w/(2*s)
        else:
            m0, m1 = base.square_roots(g0*g0-eta, g1*g1-eta)
            p0, p1 = base.square_roots(g0*g0+eta, g1*g1+eta)
            upper += w*(m0+p0)/2
            lo, hi = w/(m0+p0), w/(m1+p1)
        approx = base.down((lo+hi)/2)
        residual += max(abs(approx-lo), abs(approx-hi))
        slopes.append(approx)
    polynomials = base.chebyshev(len(vector)-1)
    kernel = [sum(w*p[k] for w,p in zip(slopes,polynomials) if k < len(p))
              for k in range(len(vector))]
    ranges = [base.bernstein_bounds(kernel, F(i,128), F(i+1,128)) for i in range(-128,128)]
    oscillation = max(b for _,b in ranges) - min(a for a,_ in ranges) + 2*residual
    objective = upper + eta*oscillation/2
    assert objective < 0 and eta-31*gap > 0 and (eta-31*gap)**2 > 24**2*gap
    return dict(eta=str(eta), gap=str(gap), step=str(step), vector=vector,
                tangents=[str(v) for v in tilts], pieces=len(ranges),
                constant_upper=str(base.up(upper)), oscillation_upper=str(base.up(oscillation)),
                integral_upper=str(base.up(objective)))


if __name__ == '__main__':
    print(json.dumps(certificate(), indent=2))
