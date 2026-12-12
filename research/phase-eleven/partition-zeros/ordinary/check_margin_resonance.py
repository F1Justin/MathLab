"""Algebraic replay for the exact sign at a tied Airy rank."""
from fractions import Fraction as Q
from math import factorial as fact, comb


def binomial(x, n):
    a = Q(1)
    for j in range(n):
        a *= (x-j)/(j+1)
    return a


def conv(a, b, n):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(n+1)]


def series(x, s, n):
    return [binomial(x, i)*s**i for i in range(n+1)]


for v in [Q(m, 11) for m in range(-12, 13) if m]:
    J = [Q(), Q(1)]
    for j in range(7):
        J.append(2*v*J[j]+2*j*J[j-1])
    assert J == [0, 1, 0, 2*v, 4, 4*v*v, 24*v, 40+8*v**3, 96*v*v]
    p1prime = J[2]/2+v*J[3]/2-J[5]/24
    p2 = v*J[3]/6-J[5]/120+v*v*J[4]/8-v*J[6]/48+J[8]/1152
    dv = -p2-p1prime/6
    assert dv == -47*v*v/90
    # Coefficients of epsilon^4 in the moment recurrence at the limiting constants.
    m5 = 2*v*(2*v)
    m4 = 2*v*(4*v/3+2*v)-m5/3
    m3 = 2*dv+2*v*(4*v/3+v)-m4/3-m5/12
    m2 = 2*dv+2*v*(2*v/3+v/3)-m3/3-m4/12-m5/60
    assert (m5, m4, m3, m2) == (4*v*v, 16*v*v/3, 68*v*v/45, -8*v*v/135)
    for c in (Q(1), Q(11, 9)):
        for r in (Q(1, 11), Q(0)):
            b = Q(13, 7)
            v1 = c/6+r
            assert 2*v1-4*c/3-2*r == -c
            assert 2*v1+2*r*r+c*c/3-b/3 == (c+c*c-b)/3+2*r+2*r*r
print("Airy derivatives, shift and four moment equations; quartic coefficient -8/135")

n = 52
c = [-x for x in conv(series(Q(1, 3), -2, n), series(Q(-2, 3), -1, n), n)]
assert c[1] == 0 and c[2] == Q(1, 3)
for j in range(2, n):
    assert (j+1)*c[j+1] == 3*j*c[j]-(2*j-Q(4, 3))*c[j-1]
    assert 0 < c[j+1] < 3*c[j]
for k in range(1, 50):
    p = 3*k+2
    F = conv(series(k-Q(1, 3), p, k+1), [-v*(-1)**i for i, v in enumerate(c)], k+1)
    assert F[k+1] < 0
    if k == 1:
        assert F[1:3] == [Q(10, 3), Q(-28, 9)]
    for R in [Q(5, 2), Q(17), Q(23, 5)]:
        d = Q(7, 4)
        g = d*R*(R+p)**(p-1)
        X = p*d*(R+p)**(p-2)
        Dg = p*d*R*(R+1)*(R+p)**(p-2)
        N = g-Dg/(R+1)
        assert X == Dg/(R*(R+1)) and N == d*R**2*(R+p)**(p-2)
        def A(j):
            return d*comb(p-1, j-1)*fact(j-1)*(R+p)**(p-j)
        T = X-A(3)+2*N/R**3
        f2 = A(3)+2*(p-1)*N/R**3
        f3 = A(4)-6*(p-1)*N/R**4
        cc = (X-A(4)-6*N/R**4)/T
        assert T == p*d*(R+p)**(p-3)*(R+1)*(R+2)/R
        assert f2 == (p-1)*T/(R+1) and cc-f3/f2 == 1+2/(R+1)
        assert f2*(1-cc/3)+f3/3 == 2*(p-1)*R*T/(3*(R+1)**2)
        assert R**9*T/(R+1)**3 == (
            p*d*R**(3*k+6)*(1+p/R)**(3*k-1)*(1+2/R)/(1+1/R)**2)
assert Q(-8, 3)+Q(17, 9) < 0 and Q(25, 13) < Q(28, 9)
assert Q(16, 135) == Q(64, 9)*5/300
print("reference substitution, binomial sign recurrence and final coefficient at p=5")
