#!/usr/bin/env python3
"""Optional numerical illustration, NOT an arithmetic proof.

Discretize the ramp into midpoint masses on m equal cells and take the
positive Laurent spectral root by an FFT. The canonical continuous W is
approached as m grows. Double precision and finite grid make these numbers
diagnostic only. The theorems and exact verifier do not depend on this file.
Requires numpy. No network or external API is used.
"""
import numpy as np


def root_coefficients(m, length=2**19):
    p = (2*m-2*np.arange(m)-1)/m**2
    return np.fft.ifft(np.abs(np.fft.fft(p, n=length))).real


print('Numerical grid proxies for integral(W_-):')
for m in (32, 64, 128, 256):
    a = root_coefficients(m)
    tail = a[1:20*m]
    negative_mass = -2*np.minimum(tail, 0).sum()
    print(f'm={m:3d}  negative mass proxy={negative_mass:.12f}')

print('\nHard cutoff square, m=64; these finite-grid signs are diagnostic:')
m = 64
a = root_coefficients(m)
for radius in (2, 3, 4, 5, 6, 7, 8):
    n = m*radius
    b = np.concatenate((a[n:0:-1], a[:n+1]))
    b /= b.sum()
    squared = np.convolve(b, b)*m
    x = np.arange(-2*n, 2*n+1)/m
    choices = np.flatnonzero(x>1)
    i = choices[np.argmin(squared[choices])]
    print(f'R={radius:d}  minimum outside target={squared[i]:.12g}'
          f'  at lag={x[i]:.6f}')
