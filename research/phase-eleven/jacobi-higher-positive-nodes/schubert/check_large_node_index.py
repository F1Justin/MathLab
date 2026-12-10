"""Directed rational bounds for the uniform high-index Jacobi signs."""

from fractions import Fraction as Q
from math import isqrt


N = 2650
MIN_HEIGHT = 87
U = Q(".867")
COMPACT_SLOPE = Q("1.54")
GLOBAL_SLOPE = Q("1.7")
SCALE = 10**9


def sqrt_lower(value):
    value = Q(value)
    return Q(isqrt(value.numerator*SCALE**2//value.denominator), SCALE)


def sqrt_upper(value):
    return sqrt_lower(value) + Q(1, SCALE)


def stretch(fraction):
    return sqrt_upper((1-fraction)**-3)


def reverse_margins():
    for frequency, limit in ((38, COMPACT_SLOPE), (225, GLOBAL_SLOPE)):
        fraction = Q(frequency, N)
        gamma = stretch(fraction)
        slope = (gamma-1)/fraction
        assert slope + Q("3.4")*gamma/N < limit
    assert stretch(Q(225, N))*(1+Q("1.7")/N) < Q("1.15")
    assert stretch(Q(38, N))*(1+Q("1.7")/N) < Q("1.023")
    assert 4*225 < N and 64*38 < N


def empty_mass(frequency):
    return 2+2*sqrt_upper(2)-4/sqrt_upper(frequency)


def empty_moment(frequency):
    return 4/sqrt_lower(frequency)-(4*sqrt_lower(2)-2)/frequency+Q(2, MIN_HEIGHT)


def mark_turn(beta):
    if beta == 18:
        lo, hi = Q("5.02074"), Q("5.02076")
    else:
        assert beta == 11
        lo, hi = Q("3.61561"), Q("3.61562")
    assert lo**3 < (beta/Q("1.6"))**2 < hi**3
    return lo, hi


def compact_band(left, right, frequencies, beta, empty_limit, mark_limit, margin):
    y_min = frequencies[0]
    assert y_min**2 < MIN_HEIGHT**2*(1-right**2)
    max_u = sqrt_upper(1-left**2)
    min_ru2 = min(r*(1-r*r) for r in (left, right))
    min_ru = min(sqrt_lower(r*r*(1-r*r)) for r in (left, right))
    assert y_min > (2*sqrt_upper(2)-1)**2
    for y_low, y_high in zip(frequencies, frequencies[1:]):
        y_moment = 4*sqrt_upper(y_high)-(4*sqrt_lower(2)-2)+2*max_u
        value = COMPACT_SLOPE*y_moment*(1+2*empty_mass(y_low)/y_low)/(N*min_ru2)
        assert value < empty_limit < margin, (left,right,y_high,float(value))

    turn_low, turn_high = mark_turn(beta)
    assert y_min > Q(9, 4)*turn_high
    y_moment = 2*beta*sqrt_upper(38)-Q("2.4")*turn_low**2+Q("1.6")*turn_high*max_u
    moment = 2*beta/sqrt_lower(y_min)-Q("2.4")*turn_low**2/y_min+Q("1.6")*turn_high/MIN_HEIGHT
    cross = moment*(2+2*sqrt_upper(2))+min(18, Q("4.8")*turn_high)*empty_moment(y_min)
    value = COMPACT_SLOPE*(y_moment+cross)/(N*min_ru)+Q(3*38, 8)/(N-U)
    assert value < mark_limit < margin, (left,right,float(value))
    print(f"[{left},{right}]: empty transfer < {float(empty_limit):g}, "
          f"marked transfer < {float(mark_limit):g}, free margin > {float(margin):g}.")


def compact_margins():
    assert 87**2*(1-Q(3, 4)**2) > 38**2
    compact_band(Q(3, 4), Q(15, 16), (Q("30.274"), Q(38)), 18,
                 Q(".15"), Q(".365"), Q(".383"))
    compact_band(Q(15, 16), Q(63, 64), (Q("15.319"), Q(25), Q(32), Q(35), Q(75, 2), Q(38)), 11,
                 Q(".508"), Q(".475"), Q(".509"))


def small_first():
    x = Q(17, 20)
    u = Q(17, 60)
    drift = 3*u*u/(4*(N-1))
    assert Q("1.15")/2 < Q(5, 8)
    loss = GLOBAL_SLOPE*(x*x/2+(Q(".93")+x/2)*20)/N+drift
    assert loss < Q(".0177") < Q(".01848")
    covariance = (11+x*stretch(x/20))/sqrt_lower(20)
    loss = GLOBAL_SLOPE*(x*x/2+covariance)/N+drift
    assert loss < Q(".0021") < Q(".01848")
    print("Short-first marked pairs retain a strict margin in both frequency ranges.")


def empty_increment():
    y = 38
    p = Q("1.023")
    small_covariance = 4*p/(30*sqrt_lower(30))
    assert small_covariance < Q(".025")
    assert Q(17, 200) > Q(".04")
    assert Q(".0613")-Q("6.4")/N-87/(N*N*sqrt_lower(Q(3, 2))) > Q(".04")
    assert Q(".215")-32/Q(N)-87*sqrt_upper(5)/(N*N) > Q(".04")*5

    frequency_root = sqrt_lower(y)
    bounds = (
        (5, Q(".246"), 8*small_covariance, Q(".200")),
        (8, Q(".403"), p*84/(y*frequency_root), Q(".368")),
        (12, Q(".51"), p*104/(y*frequency_root), Q(".455")),
        (22, Q(".63"), p*(2/frequency_root+60/(y*frequency_root)), Q(".596")),
    )
    for start, lower, covariance, upper in bounds:
        prefix = (2-Q("3.35")*stretch(Q(start,N))/sqrt_lower(start)-Q(5,N)-Q(1305,N*N))/2
        assert covariance < upper < lower < prefix, (start,float(prefix),float(covariance))


def marked_increment():
    moment = max(Q(".8")*(8+U), 22/sqrt_lower(8))
    assert Q("3.4")*moment/N+Q(4,N) < Q(".012")
    for threshold, coefficient in ((Q("23.75"), Q(7)), (Q(38), Q("6.4"))):
        shifted = threshold-2*U
        bound = stretch(2*U/threshold)*(3*(sqrt_upper(3)+3/shifted)+U/2)
        assert bound < coefficient
    for part, coefficient in ((Q(5, 8), Q(7)), (Q(3, 8), Q("3.2"))):
        assert coefficient/(part*sqrt_lower(part)) < Q("14.2")
    assert Q("41.2")*Q("1.023")/(38*sqrt_lower(38)) < Q(".181") < Q(".188")
    print("All actual second-height increments are positive from k*u = 38.")


if __name__ == "__main__":
    reverse_margins()
    compact_margins()
    small_first()
    empty_increment()
    marked_increment()
    assert Q(27, 4)*Q(2041, 2)**2 > N*N
    print("Every positive node of right-hand index at least 1021 is covered.")
