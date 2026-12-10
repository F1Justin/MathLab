"""Check the branch enclosures and the scalar WT repair inequalities."""

import json

from flint import arb, ctx


def branch_value(y):
    return y*y.cos()/y.sin()-1-(y/y.sin()).log()


def branch_height_equation(rho):
    return (2*rho).exp()-(1+rho)**2


def log_integral(numerator, width, tilt):
    lower = numerator-width
    log_top, log_lower = numerator.log(), lower.log()
    first = numerator*(log_top-1)-lower*(log_lower-1)
    second = (numerator**2*(log_top/2-arb(1)/4)
              - lower**2*(log_lower/2-arb(1)/4))
    return (1-tilt)*first/width + 2*tilt*(numerator*first-second)/width**2


def main():
    ctx.prec = 192
    y1_lo, y1_hi, y2_lo = map(arb, ("7.46148928", "7.46148930", "13.87905600"))
    rho_lo, rho_hi, rho2_lo = map(arb, ("2.0888430", "2.0888431", "2.6640680"))
    cut = arb(".5752")
    assert branch_value(y1_lo)>0 and branch_value(y1_hi)<0
    assert branch_value(y2_lo)>0
    assert branch_height_equation(rho_lo)<y1_lo**2
    assert branch_height_equation(rho_hi)>y1_hi**2
    assert branch_height_equation(rho2_lo)<y2_lo**2
    assert rho_hi+cut<rho2_lo and rho_hi+cut<(6*arb.pi()).log()

    B,H,X,s,e = map(arb, ("1.96482","1.527371","1.912541","1.912529",".035184"))
    A,C,mass,tilt = map(arb, ("1.105778","1.286261",".095688",".129446"))
    u_core,u_start,u_end = map(arb, ("1.025","1.10576","1.286275"))
    tau,zeta = map(arb, (".073486",".0000002"))
    w = C-A
    assert 1<u_core<u_start<A<C<u_end<H<X<B<2
    assert u_end<s<X and e>0 and zeta>0 and tau>0
    assert mass*(1+abs(tilt))/w<1<y1_lo/(2*arb.pi()) and abs(tilt)<arb(1)/2
    gain = mass*(log_integral(2*s+e-A,w,tilt)-log_integral(C+e,w,-tilt))

    def tangent_bound(t, linear):
        x = A+t*w
        N = 2*s-x-A
        ratio_log = (t/(1-t)).log()
        displaced = (N/(N-w)).log()
        entropy = -t*t.log()-(1-t)*(1-t).log()
        value = mass*(log_integral(N,w,tilt)+1-w.log()+entropy
                      +tilt*(t-arb(1)/2+t*(1-t)*ratio_log))
        slope = mass*(-(1-tilt)*displaced-2*tilt*(N*displaced/w-1)-ratio_log
                      +tilt*(2+(1-2*t)*ratio_log))
        return value-linear*(x-1)+abs(slope-linear*w)

    loss = tangent_bound(arb(".532655"),0)-gain
    assert loss>0
    physical = tangent_bound(arb(".012757"),rho_lo)
    v_min = (B-H)**2/(2*(rho_hi+zeta))
    v_max = (B-H)**2/(2*(rho_lo+zeta))
    outer = B+u_end-2*H
    assert outer>0
    margins = {
        "gain": gain-tau,
        "left_truncation": rho_lo*e-tau,
        "upper_contour": cut*(X-u_end)-loss-tau,
        "physical_cost": gain-physical,
        "reflected_pulses": rho_lo*(1+u_start)-tau,
        "gaussian_slope": v_min*(rho_lo+y1_lo)**2/2-rho_hi-zeta,
        "switch": tau-rho_hi*(2-B)-zeta,
        "coarse_at_H": rho_lo*(H-1)-loss,
        "coarse_at_X": rho_lo*(X-1)-(X-H)**2/(2*v_min)-loss,
        "outer_mixed": rho_lo*(H-1)-v_max*rho_hi**2/2-outer**2/(4*v_min),
    }
    assert all(value>0 for value in margins.values()), margins
    print(json.dumps({"radius_ratio": "98241/50000", "precision_bits": ctx.prec,
                      "margin_enclosures": {name: str(value) for name,value in margins.items()}}),
          flush=True)


if __name__ == "__main__":
    main()
