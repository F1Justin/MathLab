"""Exact algebra in the fixed-shape singularity and real-mass tests.

The branch independence theorem invokes Ax analytically. The identities
here check normalizations, implicit derivatives and the two endpoint scales.
"""
from fractions import Fraction as Q
from math import factorial as fac, comb

for j in range(2, 51):
    p = j-1
    for kappa in [Q(1), Q(1, 7), Q(13, 5)]:
        for t in [Q(-4), Q(-1, 13), Q(7, 3)]:
            for w in [Q(2), Q(1, 7), Q(-3, 10)]:
                X = sum(w**h/fac(h) for h in range(1, p+1))
                Xp = 1+X-w**p/fac(p)
                Y = (kappa-X)/t
                exp_w = 1+kappa/t+(1-1/t)*X
                Yp = exp_w-Xp
                assert exp_w-1-X == Y and Yp == Y+w**p/fac(p)
                # t H now stands for the derivative of the inverse, not a new root.
                slope = Xp+t*Yp
                if Y and slope:
                    fp = (-Xp*Y-(kappa-X)*Yp)/(Y*Y)
                    assert -Y/slope == 1/fp
                # At a common root the following is the affine denominator ratio.
                Xp_common = 1+kappa-w**p/fac(p)
                assert Xp_common/(w**p/fac(p)) == (1+kappa)*fac(p)/w**p-1
            # In equation X(hW)-Y(hW)/h^j=kappa reduce (u omega)^j=-kappa*j!.
            c = -(1/kappa+Q(1, j+1))/j
            assert 1+kappa*j*c+kappa/(j+1) == 0
            coeff = [1+kappa/t]+[(1-1/t)/fac(h) for h in range(1, p+1)]
            shift = Q(4, 5)
            assert sum(coeff[h]*comb(h, p-1)*shift**(h-p+1)
                       for h in (p-1, p)) == coeff[p-1]+p*shift*coeff[p]
            assert coeff[p] != 0
    # (1-z)E_p(pz), and coefficients in H=p! E_p(w)/w^p.
    a = [Q(p**h, fac(h)) for h in range(p+1)]
    assert all(a[i] <= a[i+1] for i in range(p))
    for k in range(1, p+1):
        assert fac(p)//fac(p-k) == p*comb(p-1, k-1)*fac(k-1)
for x in [Q(1), Q(2), Q(11, 5)]:
    for y in [Q(-3), Q(1, 7), Q(19)]:
        # H=x+iy and E'/E=1-1/H.
        norm = x*x+y*y
        u, v = 1-x/norm, y/norm
        assert u*u+v*v-u == (1-x)/norm
        # Transform of (1+|t|)e^(-|t|).
        assert 2/(1+y*y)+2*(1-y*y)/(1+y*y)**2 == 4/(1+y*y)**2
print("inverse polynomial and implicit derivative, fixed-pair poles and exterior series")
print("constant-level polynomial, integral coefficients and Fourier identities")
