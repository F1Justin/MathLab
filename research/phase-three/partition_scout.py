"""Floating Laguerre-inequality scout for exceptional rows. NumPy and SciPy."""
from math import factorial
import numpy as np
from scipy.fft import fft


def search(j, radii, markings, points=65536):
    theta = 2*np.pi*np.arange(points)/points
    unit_circle = np.exp(1j*theta)
    best = None
    retained = 0
    for radius in radii:
        z = radius*unit_circle
        exponential = np.exp(z)
        truncated = np.polynomial.polynomial.polyval(z, [1/factorial(i) for i in range(j)])
        tail = exponential-truncated
        derivative = truncated-z**(j-1)/factorial(j-1)
        for x in markings:
            action = truncated-1-x*tail
            peak = np.argmax(action.real[:points//2+1])
            center = np.real(z*((1+x)*derivative-x*exponential))[peak]
            spread = np.sqrt(max(500, center*radius))
            if center < 0 or center+15*spread >= points:
                continue
            lo = max(2001, int(center-12*spread))
            hi = min(points//2, int(center+12*spread))
            if lo > hi:
                continue
            weight = np.exp(action-np.max(action.real))
            marking_factor = tail-tail[peak].real
            coefficients, norms = [], []
            for k in range(3):
                integrand = weight*marking_factor**k
                coefficients.append(fft(integrand).real[lo:hi+1])
                norms.append(np.abs(integrand).sum())
            f, g, h = coefficients
            keep = (np.abs(f) > 2e-8*norms[0]) & (np.abs(h) > 2e-8*norms[2]) & (f*h>0)
            ids = np.flatnonzero(keep)
            if not len(ids):
                continue
            retained += len(ids)
            scores = g[ids]**2 / (f[ids]*h[ids])
            index = np.argmin(scores)
            candidate = (float(scores[index]), lo+int(ids[index]), float(radius), float(x))
            if best is None or candidate < best:
                best = candidate
    print(f"threshold={j}, retained triples={retained}, best (ratio,n,r,x)={best}")


if __name__ == "__main__":
    search(9, [9], [.5, 10/19])
    search(8, np.arange(5,12.01,.15), np.geomspace(.035,2,57))
