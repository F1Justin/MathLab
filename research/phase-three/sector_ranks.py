"""Directed-rounding checks for sector_ranks.md (python-flint 0.9.0)."""
from flint import arb, ctx

ctx.prec = 160
pi = arb.pi()
one = arb(1)


def constants(j, large):
    a, cut, n, e, eps = ((arb(43)/200, arb(j)/5, 10000, arb(3)/10, arb(75)/1000)
                         if large else
                         (arb(2)/25, arb(j)/13, 2000, one/8, arb(15)/1000))
    z = a*j
    nu = arb(n)/j
    mu = 1+arb(n)/(j*(j+1))
    alpha = pi/j
    v0 = a/(1-a)
    kap = z*z.exp()/n
    jlog = -(1-kap).log()-(1-v0).log()
    d = (jlog/j).exp()
    assert cut*d < z and jlog < arb(323)/1000
    if large:
        x = arb(4)/5*a
        tail = 2*x/(1-x)**3-2*x-6*x*x
        num = arb(3)/5*a + arb(4)/25*a*a + tail/5
        den = a*a/(j*(1-a)**2)
        eta = (num+den)/(1-den)
    else:
        eta = (arb(3)/5*a + a/(1-a)**2-a)/(1-v0)
    deriv = (d*z.exp()-1)/mu+(d-1)+d*(eta+kap*(1+eta))
    assert deriv < e and e < alpha.sin()

    M = kap+(1+kap)/(1-v0)*a/(j*(1-a)**2)
    b = arb(2)/pi**2
    assert b-M/2 > arb(15)/100
    scale = (2*pi/nu).sqrt()
    def tail_ratio(rate):
        return (-rate*nu).exp()/(rate*nu*scale)
    a0 = arb(11)/24
    # Uniform after division by the Gaussian mass, decreasing for nu >= n/j.
    base_error = 1/(6*a0**2*nu*scale)+tail_ratio(b)+tail_ratio(one/2)
    assert base_error < one/20
    peak = 2*(z.exp()-1)/nu-2*(2-jlog.exp()*(1+v0))+jlog
    assert peak < -one/10
    integral = M/(2*arb("0.95")*(arb(11)/12-M)**arb("1.5"))
    connectors = 2*jlog*(-nu/10).exp()/(arb("0.95")*scale)
    outer = 2*tail_ratio(arb("0.15"))/arb("0.95")
    assert integral+connectors+outer < eps

    k = 6 if large else 1
    sin = alpha.sin()
    debris = (-2*pi*k*(sin-e)/(1+e)).exp()+5*(-2*pi*k*((2*alpha).sin()-e)/(1+e)).exp()
    h = arb(3)/4 if large else one/2
    assert debris+eps*(1+h+debris) < 1-h
    assert debris+eps*(2+debris) < 1
    yb = -h.log()*(alpha/sin)/(2*(sin-e))
    ylo = pi*k/((1+e)*sin)
    bmax = min(alpha, yb/ylo)
    assert yb*(sin*bmax+2*e) < pi/2
    if large:
        # The first five cuts already lie in the small disk at n >= 10000.
        assert (1-one/8)*mu*(arb(j)/13)*sin > pi*(5+arb(j-1)/j)
    return float(deriv), float(integral+connectors+outer)


if __name__ == "__main__":
    for j in range(5,9):
        for large in (False,True):
            d, err = constants(j, large)
            print(f"j={j}, {'large' if large else 'small'} disk, derivative {d:.6f}, sector error {err:.6f}")
