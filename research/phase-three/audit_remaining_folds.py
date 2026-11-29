"""Exact symbolic audit of the compactified polynomial and contour identities."""
from fractions import Fraction
from math import comb, factorial
import sympy as sp


def check_large_radius(m):
    p = Fraction(1, 1024)
    pi_lo, pi_hi = Fraction(157, 50), Fraction(22, 7)
    rho_hi = 1+(p*pi_hi)**2
    assert rho_hi**m/(1-m*p) < Fraction(101, 100)
    assert 101*pi_hi**2/200 < 5
    angle = pi_lo/14
    assert angle**2-angle**4/12 > Fraction(1, 20)
    allowance = Fraction(202*m**2, 100*factorial(m))+p**(m-4)/10
    assert (m/(20*p)-5*m**2)/factorial(m) > allowance
    assert (m-1)*6*p/(1-36*p**2) < pi_lo/2
    assert 1-((m-2)*6*p)**2/2 > Fraction(99, 100)
    assert Fraction(99, 200)*(36-pi_hi**2) > 12
    assert Fraction(12, factorial(m-2)) > allowance


def check(m):
    p, y, t, v, b = sp.symbols('p y t v b', real=True, nonzero=True)
    z = 1/p+sp.I*y
    Z = 1+sp.I*p*y
    x = sp.Symbol('x')
    A = sum(x**h/factorial(h) for h in range(1, m+1))

    def components(expr):
        return sp.expand(expr).as_real_imag()

    def equal(left, right):
        assert sp.cancel(sp.expand(left-right)) == 0

    real = [sum((-1)**k*comb(h, 2*k)*(p*y)**(2*k) for k in range(h//2+1))
            for h in range(m)]
    imag = [sum((-1)**k*comb(h, 2*k+1)*(p*y)**(2*k) for k in range((h+1)//2))
            for h in range(m)]
    r1, i1 = components(A.diff(x).subs(x, z))
    r2, i2 = components(A.diff(x, 2).subs(x, z))
    L = i1/y
    equal(p**(m-1)*(r1+L/p),
          sum(p**(m-1-h)*(real[h]+imag[h])/factorial(h) for h in range(m)))
    equal(p**(m-2)*L, sum(p**(m-1-h)*imag[h]/factorial(h) for h in range(1, m)))
    equal(p**(m-2)*i2/y, sum(p**(m-1-h)*imag[h]/factorial(h) for h in range(1, m-1)))
    equal(p**(m-2)*(r2-L)/y**2,
          sum(p**(m-h)/factorial(h)*sum(
              (-1)**k*comb(h, 2*k)*sp.Rational(2*k,2*k+1)*(p*y)**(2*k-2)
              for k in range(1, h//2+1)) for h in range(2,m-1)))
    taylor = sum(A.diff(x,k).subs(x,z)*b**k/factorial(k) for k in range(3))
    compact = sum(b**k/factorial(k)*sum(p**(m-2-h)*Z**h/factorial(h)
                  for h in range(m-k+1)) for k in range(3,m+1))
    equal((A.subs(x,z+b)-taylor)*p**(m-2), compact)
    direct = A.subs(x,t/p)-components(A.subs(x,t/p+sp.I*v))[0]
    loss = sum((-1)**(k+1)*comb(h,2*k)*v**(2*k)*p**(m-h+2*k-2)*t**(h-2*k)/factorial(h)
               for h in range(2,m+1) for k in range(1,h//2+1))
    equal(p**(m-2)*direct, loss)
    # Difference quotient of A(a)-A(at) used on the horizontal part.
    equal(p**(m-2)*(A.subs(x,1/p)-A.subs(x,t/p)),
          (1-t)/p**2*sum(p**(m-h)*sum(t**k for k in range(h))/factorial(h)
                          for h in range(1,m+1)))
    # Radius deficit at the saddle. Set T=(py)^2=rho^2-1 symbolically.
    rho = sp.Symbol('rho')
    for h in range(1, m+1):
        T = rho**2-1
        H = sum(rho**j for j in range(h))/(rho+1)
        H += sum((-1)**(k+1)*comb(h,2*k)*T**(k-1) for k in range(1,h//2+1))
        equal(T*H, rho**h-sum((-1)**k*comb(h,2*k)*T**k for k in range(h//2+1)))
    print(f'threshold {m+1}: exact saddle, Taylor and remote-loss identities verified')


if __name__ == '__main__':
    for m in (4, 5, 6, 7):
        check_large_radius(m)
        check(m)
