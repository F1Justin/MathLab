"""Rational bounds and exact resultants for the two-step Gamma theorem. Python 3."""
from fractions import Fraction as Q
from math import comb, factorial
from hashlib import sha256
import json

N = 22
K = 50


def estimates():
    # V=exp(5z/9 + 10/3 sum_{k>=2}(5z/18)^k/k).
    v = [Q(1)]
    for i in range(1, K + 1):
        v.append((Q(5, 9)*v[-1] + sum(Q(10, 3)*Q(5, 18)**k*v[i-k]
                                        for k in range(2, i+1))) / i)
    # Bound V(2) by exp(5/2) < 16. For k>=3 use 1/k <= 1/3.
    x = Q(5, 9)
    assert Q(10, 9)+Q(10, 3)*(x**2/2+x**3/(3*(1-x))) < Q(5, 2)
    assert 3**5 < 16**2  # e < 3
    assert sum(Q(2)**i/factorial(i) for i in range(6)) > 6  # mean bound
    norm, error = Q(1), Q(0)
    eps = Q(1, 4*N*(N+1))
    for i in range(1, K+1):
        m = max(N, i)
        A = Q(i, 4*(N-i)) if i < N else Q(i)
        product = Q(1)
        for k in range(1, i+1):
            ell = m-k+1
            product *= 1+(i-k+1)*(Q(1, 4*ell*(ell-1)) if ell > 1 else Q(1))
        assert product <= 2*i
        norm += (2*i+1)*v[i]
        error += (2*i+1)*v[i]*((1+A)*product*(1+eps)-1)
    # Both summands for i>K are at most 384 i^3/2^i.
    ratio = Q(K+2, K+1)**3/2
    tail = Q(384*(K+1)**3, 2**(K+1))/(1-ratio)
    norm += tail
    error += tail
    assert norm < Q(29, 5) and error < Q(1, 6)
    assert Q(29, 5)*Q(1, 6) < 1
    print(json.dumps(dict(start=N, retained=K, norm_lt="29/5", error_lt="1/6",
                          product_lt="29/30", tail=str(tail))))


def rows(k):
    # P_n = k^(n-1) R_{n,2}^(k)(2x/k), low coefficient first.
    p = [None, [1], [1+k, 2]]
    for m in range(2, N+1):
        r = [0]*((m+1)//2+1)
        for h, a in enumerate(p[m]):
            r[h] += (k+m+(k+1)*h)*a
        for h, a in enumerate(p[m-1]):
            r[h] -= m*k*h*a
            r[h+1] += 2*m*(k+h)*a
        p.append(r)
    return p


def resultant(p, q):
    d, e = len(p)-1, len(q)-1
    mat = [[0]*i+p[::-1]+[0]*(e-1-i) for i in range(e)]
    mat += [[0]*i+q[::-1]+[0]*(d-1-i) for i in range(d)]
    old = sign = 1
    for j in range(d+e-1):
        if mat[j][j] == 0:
            t = next((i for i in range(j+1, d+e) if mat[i][j]), None)
            if t is None:
                return 0
            mat[t], mat[j] = mat[j], mat[t]
            sign = -sign
        pivot = mat[j][j]
        for i in range(j+1, d+e):
            u = mat[i][j]
            for l in range(j+1, d+e):
                mat[i][l], rem = divmod(pivot*mat[i][l]-u*mat[j][l], old)
                assert rem == 0
        old = pivot
    return sign*mat[-1][-1]


def power(values):
    # D! times the interpolating polynomial on 0,...,D, by forward differences.
    D = len(values)-1
    first = []
    while values:
        first.append(values[0])
        values = [b-a for a, b in zip(values, values[1:])]
    a = [first[D]]
    scale = 1
    for i in reversed(range(D)):
        scale *= i+1
        a = [x-i*y for x, y in zip([0]+a, a+[0])]
        a[0] += scale*first[i]
    assert scale == factorial(D)
    return a


def prefix():
    for n in range(2, N):
        for shift in (1, 2):
            m = n+shift
            d, e = n//2, m//2
            D = e*(n-1)+d*(m-1)-d*e
            values = []
            for k in range(D+2):
                r = rows(k)
                values.append(resultant(r[n], r[m]))
            a = power(values[:-1])
            assert sum(v*(D+1)**i for i, v in enumerate(a)) == factorial(D)*values[-1]
            b = [sum(a[i]*comb(D-i, j-i) for i in range(j+1)) for j in range(D+1)]
            assert min(b) > 0 or max(b) < 0, (n, m)
            digest = sha256((' '.join(map(str, b))+'\n').encode()).hexdigest()
            print(json.dumps(dict(n=n, m=m, degree_bound=D, sign=1 if b[0] > 0 else -1,
                                  transformed_sha256=digest)), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    estimates()
    prefix()
