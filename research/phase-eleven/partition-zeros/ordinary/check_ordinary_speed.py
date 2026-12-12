"""Replay the insertion and positive-mark identities with rational coefficients.

These finite checks are independent of the Fourier and weak convergence arguments.
"""
from fractions import Fraction as F
from math import comb, factorial as fac
from hashlib import sha256

N = 26
digest = sha256()


def record(row):
    digest.update((" ".join(map(str, row)) + "\n").encode("ascii"))


def conv(a, b):
    return [sum((a[h]*b[k-h] for h in range(k+1)), F()) for k in range(N+1)]


def labelled(j, c, ordinary):
    # Recursively choose the other members of the block containing label 1.
    # A second index counts singletons, independently marking d/dc.
    rows = [{(0, 0): F(1)}]
    for n in range(1, N+1):
        out = {}
        for h in range(1, n+1):
            w = F(1) if ordinary or h == 1 or h >= j else F(h+2, h+1)
            for (k, l), value in rows[n-h].items():
                index = k + (h >= j), l + (h == 1)
                out[index] = out.get(index, F()) + comb(n-1, h-1)*w*value
        rows.append(out)
    C = []
    for n, row in enumerate(rows):
        T = [F()]*(N+1)
        dc = [F()]*(N+1)
        for (k, l), value in row.items():
            T[k] += value*c**l/fac(n)
            if l:
                dc[k] += value*l*c**(l-1)/fac(n)
        assert not n or dc == C[n-1]
        record(T[:n//j+1])
        C.append(T)
    for n in range(N):
        for k in range(1+(n+1)//j):
            # C'_{n} in the mark, multiplied by t, plus boundary and short blocks.
            rhs = c*C[n][k] + k*C[n][k]
            for h in range(1, min(n, j-2)+1):
                w = F(1) if ordinary else F(h+3, h+2)
                rhs += w*C[n-h][k]/fac(h)
            if k and n >= j-1:
                rhs += C[n-j+1][k-1]/fac(j-1)
            assert (n+1)*C[n+1][k] == rhs
            # Phi(A' + t z^(j-1)/(j-1)! - (n+1)/z) = -t Phi(B).
            phi_J = rhs - k*C[n][k] - (n+1)*C[n+1][k]
            t_phi_B = sum((C[n-h][k-1]/fac(h) for h in range(j, n+1)), F()) if k else F()
            assert phi_J == -t_phi_B
    return C


def moments(j, c, C):
    # Bell moments of Poisson(1), followed by the shift and beta convolutions.
    bell = [1]
    for n in range(N):
        bell.append(sum(comb(n, k)*bell[k] for k in range(n+1)))
    A = conv([F(v, fac(n)) for n, v in enumerate(bell)],
             [(c-1)**n/fac(n) for n in range(N+1)])
    beta = [sum((F(j*comb(j-1, i)*(-1)**i, (i+n+1)*fac(n))
                 for i in range(j)), F()) for n in range(N+1)]
    assert beta == [F(fac(j), fac(j+n)) for n in range(N+1)]
    for k in range(N//j+1):
        for n in range(N+1):
            lhs = sum(comb(i, k)*C[n][i] for i in range(k, n//j+1))
            rhs = A[n-j*k]/fac(k)/fac(j)**k if n >= j*k else F()
            assert lhs == rhs
        A = conv(A, beta)


for j in range(3, 13):
    for c in (F(1), F(7, 5), F(13)):
        moments(j, c, labelled(j, c, True))
        labelled(j, c, False)
    for d in range(j, N+1):
        H = lambda n, k: fac(n)//fac(n-k)
        for h in range(1, j-1):
            assert H(d, h)**j*fac(j)**h <= H(j, h)**j*H(d, j)**h
x = F(243, 4)  # n=1 by homogeneity
u = x/2
assert (x/(x+u))**3 == 3**3/(3*u)
for k in range(-64, 65):
    # Laurent exponents in q v H(q^2 v) and H(-1/q).
    assert 1 + k*k + 2*k == (k+1)**2
    assert k*k-k == (1-k)**2-(1-k) and (1-2*k) % 2
for i in range(1, 14):
    for l in range(1, 14):
        u, e = F(i, 5), F(l, 8)
        y = (1+u)/((1+u)**2+e**2)
        assert e**2/((1-(1+u)*y)**2+e**2*y**2) == (1+u)**2+e**2
print("labelled ordinary and weighted coefficients 0..26 j=3..12 sha256", digest.hexdigest())
print("insertion, Laurent multiplier, singleton derivative, translated beta-Poisson coefficients,")
print("falling factorial bounds, cubic cutoff, theta indices and boundary majorant verified")
