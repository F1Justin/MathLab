"""Rational bounds for gamma-medium.md, valid for every j >= 200."""
from fractions import Fraction as F
from math import factorial
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def exp_upper(x):
    return sum(x**h/factorial(h) for h in range(32)) + x**32/factorial(32)/(1-x/33)


J = 200
r, x, y = F(".693"), F(".694"), F(".694")/F(".4")
mu, eta, beta, tau = F("1.39"), F(".4"), F(".365"), F(".005")
e = exp_upper(F(1))
assert exp_upper(r) < 2 < sum(x**h/factorial(h) for h in range(1, 7)) + 1
assert 2*x < mu  # exp(x)>2, and t/(1-exp(-t)) increases up to x.
assert x*x*exp_upper(x)/2 < F(".49")/r
assert x*mu/2 < F(".49")
assert 1/F(12) - x*x/720 > F(".082")
assert F(".077")-x/6+F(".082")*x*x > 0 and 2*F(".082")*x < F(1,6)
assert x**(J-1)/factorial(J-1) < F(".001")
assert (1-x*J/(J-1)/(J+1))/e > beta
# The g error and its weighted first moment.
assert F(2,9)/(1-F(2,9)/16) < F(".23")
tail = 16*51**4*F("2.5")**51/factorial(51)
ratio = F("2.5")/52*F(52,51)**4
assert tail/(1-ratio) < F(".001")
assert F(".23")*mu + F(".001") < F(".34")
assert F(".34")*x < F(".25")
assert F(".23")/eta*y*(y+2)*exp_upper(y)+F(".001") < 24
assert exp_upper(F(".25")/J) < F("1.002")
# Maximum and pre-run estimates.
assert (1+2*exp_upper(2*x))*J/(beta*2**J) + F(2,J-2) < 1
assert x/(J-4) < tau
assert 1/(1-F(1,J)/eta) < F("1.013")
assert eta*(1-F(1,J)/eta)*F(J-1,J) >= F(".393")
assert eta*(1-F(1,J)/eta)*F(2,3) >= F(".26")
assert eta*(1-F(1,J)/eta)*F(J-2,J-1) >= F(".393")
# Transition. The early range uses x/rho=lambda<=a.
assert 1/(1-F(1,J)/r) < F("1.008")
assert r/2*(1-F(1,J)/r) > F(".343")
assert F("1.013") / (eta*F(J-2,J-1)-tau*F("1.013")) < 3
z = F(".393")
assert 1-(1+F(1,J))*x/(2*z) > F(".11")
assert z-(1+F(2,J))*x*x/(6*z) > F(".18")
assert 1-(1+F(1,J))*F("1.008")/2 > F(".11")
assert F(".343")-(1+F(2,J))*x*F("1.008")/6 > F(".18")
first = (1+F(3,J))*x**3/24
ratio = (1+F(1,J))*x/5
assert first/(1-ratio)/z+3*tau**3/(1-tau) < F(".045")
assert first/z+3*tau**3 < F(".037")
assert F(".045")/F(".29") < F(".156")
assert r-F("1.002")*F(".156") > F(".53")
assert r-F(".037")/(F(".53")*F(".29")) > eta
# Error bounds and the first two blocks.
err = F(".25")/J
assert (err+F(24,J**2))/(1-err) < F(".003")
assert err/(1-err)/(1-tau) < F(".003")
assert 1/(1-tau)+F(".003") < F("1.01")
loss = lambda p: F("1.01")/(p-eta)-F(".99")
assert loss(r) < F("2.46")
assert loss(F(".95")) < F(".86")
assert loss(F(".85")) < F("1.26")
assert F(".86") < F(".95")*(1-F(3,J))
assert exp_upper(F(".01"))**10 / J < F(".60")**10
assert exp_upper(F(".09"))**10 / J**3 < F(".23")**10
assert F(".60")*F("1.26") < F(".85")*(1-F(3,J))
assert F(".23")*F("2.46") < r*(1-F(3,J))
assert exp_upper(F("5.29")) < J
assert F(1,J) + 1/(F("4.29")*F("2.71")) < F(".092")
assert F("2.71") < sum(F(1,factorial(i)) for i in range(7))
assert mu*J/(J-1) < F("1.40")
assert F("2.46")*F("1.4")*F(".092") < r*(F(".5")-F(1,J))
assert F("2.46")*F("1.4")*3 < 20*r
assert 2*F("1.002")*J/(J-1) < F("2.02")
assert F("2.46")*F("2.02") < 20*F(".53")
ratio_min = min(F(".53")*(J-59)/(F("2.02")*56),
                r*(J-59)/(F("1.4")*(J+59)))
assert 1-F("1.01")/(1+ratio_min) > F(".2")
assert (1+F(J,J-21))*F("1.4") < F("2.97")
assert (56*F(".2")-F(".49")*mu)/mu > F("2.46")*F("2.97")
assert (56*F(".2")*F(".84")-F(".49")*F("1.002"))/mu > F("2.46")*F("2.02")
assert 1-F(".156") > F(".84")
assert 5*F("1.002")/F(".84") < 7
assert 2*(1+F(7,J-1)) < F("2.08")
assert (56*F(".2")-F(".49")*7)/mu > F("2.46")*F("2.08")
# Short adjoint. u=rho-.693, K <= k0+k1*u.
assert F(".25")/J*F("1.002") < F(".002")
k0, k1 = (F("1.002")-r*F(".382"))/(1-eta), 2*r/(1-eta)
a, hole, slope = F(".395"), F(".025"), F(".409")
assert F("1.002")/(1-eta) == F("1.67")
assert (1-r)*k0+r*hole < a-F(".0003")
assert (1-r)*k1-k0+hole < 0
assert F(".34")*F("1.67")/J**2 < F(".0003")*r/2
tiny = eta**(J-2)
assert 3*J*tiny < F(".00001")
assert F("1.008")*z < x
assert a-F(".34")/J-eta*(a+tiny)>0
assert F(".34")*F("1.67")/J**2 + tiny < F(".0003")*r
assert hole-(eta-z)*F("1.67")/(1-z) > F(".005")
# Defect for k=0,1,2,...,r-1 and the missing argument k=r.
assert beta-F(".34") > F(".004")
assert beta*(r+z) > F(".392")
assert beta*(r+z*(r+z)) > F(".408")
assert beta*(r+z*(r+z*(r+z))) > F(".413")
assert all(beta*(2-p)*(p+z)-F(".4")-F(".34")*(1-p) > F(".004")
           for p in (r,F(1)))
assert F(".25")*F("1.67")/J + 3*J*tiny < F(".004")
# At N-5 and later the construction is on the .11/j floor.
floor = F(".11")
linear = lambda h: (a-slope)*J+slope*(h+2)-F(".322")
assert linear(7) <= F(".56")
assert linear(6) <= F(".16")
assert linear(5) < 0
assert eta*F(".56") <= F(".224")
assert eta*F(".224") <= floor
assert F(".3")*floor == F(".033")
assert (a+tiny)*J < floor+slope*(J-6)
# Z_{N-h}<= (.11+.409(h-5)_+)/j for h<=j.
lag5 = sum((l-4)*x**(l-1)/factorial(l) for l in range(5,25))
lag5 += 25*x**24/factorial(25)/(1-x/25)
assert slope*lag5 + F(".25")/J**2*(floor+slope*J) < F(".0016")
assert beta*F(".005") > F(".0016") + J*tiny
# Terminal steps. Use the weighted sum bound for h>j/4.
assert F(".26")*(1-eta)-F(".1") > F(".055")
assert F(".055")*floor > F(".006")
assert (F(".26")/eta)**3*(floor-eta**4*(floor+4*slope)) > F(".017")
assert floor+F(".0016")+J*tiny < beta*(a-eta*hole)
assert F(".033")*r+floor*(1-r)+F(".0016") < F(".060")
assert (1-eta)*(a-slope/4)-eta*(slope/J+tiny) > F(".17")
assert F(".060")+J*tiny < beta*F(".17")
assert (floor+slope*(1+y))*exp_upper(y)/eta < 25
assert 26*J*eta**(J//4) < F(".002") and eta*F(J+1,J)**4 < 1
assert beta*F(".006") > F(".002")
assert floor*tau+2*(tau/(1-tau)**2-tau) < F(".011")
print(json.dumps(dict(minimum_j=J, prefix_suffix_min=str(ratio_min),
                      missing_delay_margin=str(beta*F(".005")-F(".0016")-J*tiny),
                      terminal_margin=str(beta*F(".006")-F(".002")))))
