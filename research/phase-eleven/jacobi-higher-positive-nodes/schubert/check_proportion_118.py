"""Exact numerical margins for upper Jacobi transfer at rank n >= 118 K."""

from fractions import Fraction as Q


def q(value):
    return Q(str(value))


DELTA = q(.012852)
RATIO = 118
MIN_HEIGHT = 87
SQRT2_LO, SQRT2_HI = q(1.414213), q(1.414214)
ENVELOPE = {
    11: (q(3.61561), q(3.61562)),
    18: (q(5.02074), q(5.02076)),
}
BANDS = (
    (Q(1, 2), Q(3, 4), q(57.545), q(7.58584), q(7.58585),
     q(.433), 18, q(.023), q(.130), Q(223301, 671744)),
    (Q(3, 4), Q(15, 16), q(30.274), q(5.50218), q(5.50219),
     q(.3262), 18, q(.091), q(.226), Q(29041, 75776)),
    (Q(15, 16), Q(63, 64), q(15.319), q(3.91394), q(3.91395),
     q(.17333), 11, q(.5083), q(.387), Q(1234651, 2424832)),
)


def empty_envelope(y, root_lo, root_hi):
    assert root_lo**2 < y < root_hi**2
    mass = 2+2*SQRT2_HI-4/root_hi
    moment = 4/root_lo-(4*SQRT2_LO-2)/y+Q(2, MIN_HEIGHT)
    return mass, moment


def marked_envelope(y, root_lo, root_hi, beta):
    point_lo, point_hi = ENVELOPE[beta]
    assert point_lo**3 < (beta/q(1.6))**2 < point_hi**3
    assert y > Q(9, 4)*point_hi
    mass = q(4.8)*point_hi-2*beta/root_hi
    moment = 2*beta/root_lo-q(2.4)*point_lo**2/y+q(1.6)*point_hi/MIN_HEIGHT
    return mass, moment


def prove_whole_group_margins():
    assert SQRT2_LO**2 < 2 < SQRT2_HI**2
    eps = q(4.5)/((RATIO-1)**2*MIN_HEIGHT)
    assert ((1+DELTA)*(1-eps))**2 > Q(RATIO, RATIO-1)**3
    unit_drift = Q(3, 8)/(RATIO-Q(1, MIN_HEIGHT))

    # Improved sum of absolute raw masks above r = 15/16.
    u = q(.348)
    initial = q(3.61)
    sqrt3_hi = q(1.733)
    assert sqrt3_hi**2 > 3 and u**2 > 1-Q(15,16)**2
    assert initial < ENVELOPE[11][0]
    assert (1-u/initial)**(-3) < q(1.165)**2
    assert (1-2*u/initial)**(-3) < q(1.38)**2
    bound_near = (sqrt3_hi+3/(initial-u))*q(1.165)
    bound_far = (sqrt3_hi+3/(initial-2*u))*q(1.38)
    assert initial-2*u > 2
    assert 2*bound_near+bound_far+(u/2)*q(1.38) < 11

    for a, b, y, root_lo, root_hi, ru, beta, empty, marked, archived in BANDS:
        assert y**2 < MIN_HEIGHT**2*(1-b*b)
        assert all(ru**2 < r*r*(1-r*r) for r in (a,b))
        empty_denom = min(r*(1-r*r) for r in (a,b))
        mass, moment = empty_envelope(y,root_lo,root_hi)
        mark_mass, mark_moment = marked_envelope(y,root_lo,root_hi,beta)
        assert DELTA*moment*(1+2*mass/y)/empty_denom < empty < archived
        assert DELTA*(mark_moment+(mark_moment*mass+mark_mass*moment)/y)/ru+unit_drift < marked < archived
        print(f"[{a},{b}]: empty loss < {float(empty):g}, decorated loss < {float(marked):g}")


def prove_omitted_regions():
    small = q(.85)
    u = Q(17,60)
    r = q(.9590214)
    assert r**2 < 1-u*u
    assert Q(4,3)/q(3.14) < q(.425)
    first = r-((1+small)*small/4+q(.425))
    second = r*(2-q(2.5)*u*u)-((1+small)*small/2+q(.85)+u/4)
    both = r*(1-u*u/2)-((1+small)*small/4+q(.425)+u/4)
    assert min(first,second,both) > q(.01848)
    small_loss = DELTA*(small/2*(1+small/q(15.319))+q(.93))
    small_loss += 3*u*u/(4*(RATIO*MIN_HEIGHT-1))
    assert small_loss < q(.01773)
    assert (1+DELTA)/2 < Q(5,8)

    y = Q(128)
    root_lo = q(11.3137)
    _, moment = empty_envelope(y,root_lo,q(11.3138))
    assert moment < q(.35)
    assert q(11.0905)**2 < 123 and q(2.236)**2 < 5
    empty_late_short = (1+DELTA)*10*(1/(y*root_lo)+1/(123*q(11.0905)))
    assert empty_late_short < q(.015)
    assert (1+DELTA)*(2/root_lo+60/(y*root_lo)) < q(.222)
    assert min(q(.1)*small**2,q(.0613)*q(1.5),q(.215)) > q(.072)
    assert 1-q(3.35)/(2*q(2.236)) > q(.250)
    assert DELTA*q(.35)+q(.015) < q(.072)
    assert DELTA*q(.35)+q(.222) < q(.25)

    marked_tail = q(3.2)*DELTA+(1+DELTA)*54/(y*root_lo)+Q(3,4)/(RATIO*MIN_HEIGHT-1)
    assert marked_tail < Q(1,8)
    print("Short-first strip: free margin > 0.01848, transfer loss < 0.01773.")
    print("All increments with k*u >= 128 are positive.")


if __name__ == "__main__":
    prove_whole_group_margins()
    prove_omitted_regions()
