"""Rational parameter certificate for the WT Green criterion at B=1.9652."""
from fractions import Fraction as Q
import json

B, H, X, s, e = map(Q, ("1.9652", "1.527036", "1.912710", "1.912620", ".035277"))
A, C, mass, tilt = map(Q, ("1.105456", "1.282481", ".094851", ".146427"))
u_core, u_start, u_end = map(Q, ("1.025", "1.1054", "1.2825"))
rho_lo, rho_hi, y_lo, b = map(Q, ("2.088", "2.09", "7.46", ".57"))
tau, zeta = map(Q, (".072742", ".000005"))
width = C-A
debit = Q(1, 10**12)


def log_near(x):
    z = (x-1)/(x+1)
    return 2*sum(z**(2*j+1)/(2*j+1) for j in range(32))


log_two = log_near(Q(2))


def log(x):
    exponent = 0
    while x >= 2:
        x /= 2
        exponent += 1
    while x < 1:
        x *= 2
        exponent -= 1
    assert abs(exponent) <= 10
    return log_near(x) + exponent*log_two


def log_integral(numerator, sigma):
    a, c = numerator, numerator-width
    la, lc = log(a), log(c)
    f = a*la-a-(c*lc-c)
    g = a*a*(la/2-Q(1,4))-c*c*(lc/2-Q(1,4))
    return (1-sigma)*f/width + 2*sigma*(a*f-g)/width**2


def potential(t):
    x = A+t*width
    ratio_log = log(t/(1-t))
    entropy = -t*log(t)-(1-t)*log(1-t)
    numerator = 2*s-x-A
    logarithm = log(numerator/(numerator-width))
    slope = (1-tilt)*logarithm + 2*tilt*(numerator*logarithm/width-1)
    value = mass*(log_integral(numerator,tilt) + 1-log(width) + entropy
                  + tilt*(t-Q(1,2)+t*(1-t)*ratio_log))
    deriv = mass*(-slope-ratio_log+tilt*(2+(1-2*t)*ratio_log))
    return value, deriv


def main():
    assert 1 < u_core < u_start < A < C < u_end < H < X < B < 2
    assert u_end < s < X and mass*(1+abs(tilt))/width < 1
    assert abs(tilt) < Q(1,2) and width > Q(17,100)
    assert 11*2*Q(1,3)**65/(65*(1-Q(1,9))) < Q(1,10**25)
    gain = mass*(log_integral(2*s+e-A,tilt)-log_integral(C+e,-tilt))
    gain_lo = gain-debit
    value, slope = potential(Q(".541528"))
    loss = max(Q(0), value+abs(slope)+debit-gain_lo)
    t = Q(".0128713")
    value, slope = potential(t)
    physical_max = value-rho_lo*(A+t*width-1)+abs(slope-rho_lo*width)+debit
    v_lo = (B-H)**2/(2*(rho_hi+zeta))
    v_hi = (B-H)**2/(2*(rho_lo+zeta))
    margins = {
        "gain": gain_lo-tau,
        "left_truncation": rho_lo*e-tau,
        "upper_contour": b*(X-u_end)-loss-tau,
        "physical_cost": gain_lo-physical_max,
        "reflected_pulses": rho_lo*(1+u_start)-tau,
        "gaussian_slope": v_lo*(rho_lo+y_lo)**2/2-rho_hi-zeta,
        "switch": tau-rho_hi*(2-B)-zeta,
        "coarse_at_H": rho_lo*(H-1)-loss,
        "coarse_at_X": rho_lo*(X-1)-(X-H)**2/(2*v_lo)-loss,
        "outer_mixed": (rho_lo*(H-1)-v_hi*rho_hi**2/2
                        - max(Q(0),B+u_end-2*H)**2/(4*v_lo)),
    }
    assert min(margins.values()) > 0, margins
    print(json.dumps({"radius_ratio": str(B),
                      "certified_margin_floors_times_1e8":
                      {key: int(value*10**8) for key,value in margins.items()}}, sort_keys=True))


if __name__ == "__main__":
    main()
