"""Exact scalar inputs for a negative marked pair in the fourth half-wave."""

from fractions import Fraction as F


def bessel(kind, x):
    term = F(1)
    result = term
    for m in range(40):
        term *= -x*x / (4*(m+1)*(m+kind+1))
        result += term
    # Result ends at index 40; the next term is negative.
    next_term = -term*x*x / (4*41*(41+kind))
    assert abs(next_term) <= abs(term)
    return result+next_term, result


def g(x):
    return bessel(1,F(x))


def gp(x):
    x=F(x)
    lo,hi=bessel(2,x)
    return -x*hi/4,-x*lo/4


def main():
    assert g(4)[1]<0 and g(8)[0]>0 and g(11)[1]<0
    assert g("13.323")[1]<0 and g("13.324")[0]>0
    for x,lo,hi in (("10","-0.0510","-0.0508"),
                    ("12.5","0.0272","0.0285"),
                    ("13.3235","0.0320","0.0332")):
        left,right=gp(x)
        assert F(lo)<left<=right<F(hi)
    assert 0<g("3.3235")[0]<=g("3.3235")[1]<F("0.130")
    assert g("2.5")[0]>F("0.3975")
    upper=F("1.001")*F(".034")+F(".052")*F(".131")-(F(".0265")+F(".050")*F(".396"))*F(".91")
    assert upper < F("-0.001")
    print("J1 fourth zero in (13.323, 13.324); all scalar enclosures verified")
    print("common scaled triple-mask upper bound",upper)


if __name__=="__main__":
    main()
