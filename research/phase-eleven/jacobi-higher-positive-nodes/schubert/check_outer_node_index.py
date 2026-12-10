"""Directed rational margins for the sharper outer-node index theorem."""

from fractions import Fraction as Q

from check_large_node_index import sqrt_lower, sqrt_upper, stretch


N = 900
U = Q(".177")
OUTER = Q(63, 64)
P14 = Q("1.027")
P225 = Q("1.55")


def base_comparisons():
    assert OUTER**2+U**2 > 1
    h = Q(".18")
    pi_low = Q("3.141")
    assert 1-h*h/2+h**4/24 < OUTER
    assert pi_low*(1-h*h/6)*289-Q(3, 2)*U > N
    assert stretch(Q(14,N))*(1+Q("1.7")/N) < P14
    assert stretch(Q(225,N))*(1+Q("1.7")/N) < P225
    assert 4*225 == N and 64*14 < N


def convolution():
    secant = Q("3.657")
    assert stretch(Q(1,2))-1 < secant/2
    constant = 2+2*sqrt_upper(2)
    linear = (2*secant-4)*sqrt_upper(2)
    concavity = secant*(4*sqrt_lower(2)-2-2*U)
    assert concavity > 0
    bracket = constant+linear**2/(4*concavity)
    assert 2*bracket < Q("10.6")
    print("Ordinary three-piece convolution constants: 10.6 on the first half and 21.2 in total.")


def lower_prefix(start):
    deficit = Q("3.35")*stretch(start/N)/sqrt_lower(start)
    return OUTER*(2-deficit-Q(5,N)-Q(1305,N*N))


def empty_pairs():
    short = Q(17, 20)
    shifted = 14-short
    derivative = sqrt_upper(3)+3/shifted+2*U/(1+OUTER)
    assert derivative < Q("2.2") and Q("2.2")+2*short == Q("3.9")
    assert P225*Q("3.9")/(shifted*sqrt_lower(shifted)) < Q(5, 8)

    middle = Q(3, 2)
    ordinary = 1-(middle**2+3*middle*U)/(4*(1+OUTER))
    reverse = 1-(middle/OUTER)**2/6
    assert min(ordinary, reverse) > Q(".61")
    assert Q(".61")**2/2 > Q(".18") and Q(".18")*short > Q(".1")
    root = sqrt_lower(14)
    denominator = 14*root
    assert 2*P14*(1/denominator+1/(Q("10.5")*sqrt_lower(Q("10.5")))) < Q(".1")
    assert Q(".0613")*2*OUTER > Q(".1206")
    assert Q(".1206")-Q("6.4")/N-87/(N*N*sqrt_lower(middle)) > Q(".11")

    assert 1/(2*Q("3.141")*Q(".9784")) < Q(".163")
    assert Q(7, 10)*OUTER*Q(".837") > Q(".576")
    assert Q(".576")-Q("6.4")*7/N-87*sqrt_upper(7)/(N*N) > Q(".525")
    assert P14*Q("24.6")/denominator < Q(".483")

    bands = (
        ("7", "7.2", ".700", ".699"),
        ("7.2", "7.6", ".717", ".715"),
        ("7.6", "8.3", ".749", ".742"),
        ("8.3", "9.5", ".799", ".790"),
        ("9.5", "11.5", ".873", ".868"),
        ("11.5", "225", ".969", ".965"),
    )
    for left, right, lower, upper in bands:
        if right == "225":
            loss = P14*(2/root+Q("21.2")/denominator)
        else:
            loss = P14*(2*Q(right)+Q("21.2"))/denominator
        value = lower_prefix(Q(left))
        assert loss < Q(upper) < Q(lower) < value, (left,float(loss),float(value))
    print("Every forward empty increment from k*u = 14 has its strict sign.")


def marked_pairs():
    assert OUTER*(1-Q(5,4)*U*U) > Q(".945")
    assert OUTER*(1-(2+Q(3,N-1))*U*U/4) > Q(".945")
    assert Q(".379")+U/4 < Q(".424")
    threshold = Q(28,3)
    assert stretch(2*U/threshold)*(sqrt_upper(3)+3/(threshold-2*U)+U/2) < Q("2.3")
    assert Q("2.3")/(Q(2,3)*sqrt_lower(Q(2,3))) < Q("4.41")
    assert Q(".848")/(Q(1,3)*sqrt_lower(Q(1,3))) < Q("4.41")
    assert Q(".424")*P225+Q("6.71")*P14/(14*sqrt_lower(14)) < Q(".945")
    print("Every forward marked pair from k*u = 14 has its strict sign.")


def reflected_heights():
    y = 450
    u = Q(".867")
    assert Q(5,8)*(y-Q(".85")) > 274
    assert (y-Q("1.5")-u)*Q(".085") > Q("13.7")
    assert (y-Q("3.5")-u)*Q(".0467") > Q("13.7")
    assert (y-Q("4.5")-u)*Q(".15") > Q("13.7")*Q("4.5")
    assert Q(".185")*(y-u)>82 and Q(".51")*(y-u)>123

    perturbation = 2*Q("2.83")*Q("3.4")
    small_moment = Q(".8")*(8+u)
    assert 2*Q("1.6")*small_moment/N+perturbation*small_moment/N**2+Q(4,N) < Q(".04")
    for secant, frequency in ((Q("1.68"),8),(Q("2.16"),75),(Q("3.657"),225)):
        moment = 22/sqrt_lower(frequency)
        assert 2*secant*moment/N+perturbation*moment/N**2+Q(4,N) < Q(".04")
    assert Q(".6")*(1-Q(2,450))-Q("18.8")/450 > Q(".16")
    assert Q(".16")*(y-u)-Q(3,4)*u-Q("18.8")-Q("48.3") > 0
    print("All reflected heights from n*u = 900 have their strict signs.")


if __name__ == "__main__":
    base_comparisons()
    convolution()
    empty_pairs()
    marked_pairs()
    reflected_heights()
    print("Every outer positive node of right-hand index at least 289 is covered.")
