"""A directed binary64 certificate for the sign of the canonical even root at one."""
from math import inf, nextafter, sqrt
from sys import float_info


def down(x):
    return nextafter(x, -inf)


def up(x):
    return nextafter(x, inf)


def positive_sqrt_bounds(low, high):
    a, b = down(sqrt(low)), up(sqrt(high))
    assert a >= 0.0 and up(a*a) <= low and down(b*b) >= high
    return a, b


def verify():
    assert (float_info.radix, float_info.mant_dig, float_info.rounds) == (2, 53, 1)
    h = 1/32
    step_s = h*(1-h*h/6*(1-h*h/20*(1-h*h/42)))
    step_c = 1-h*h/2*(1-h*h/12*(1-h*h/30*(1-h*h/56)))
    cosine, sine = 1.0, 0.0
    pad = 2.0**-30
    upper_sum = 0.5
    for i in range(1, 112*32+1):
        cosine, sine = (cosine*step_c-sine*step_s, sine*step_c+cosine*step_s)
        assert abs(cosine) < 1.001 and abs(sine) < 1.001
        x = i*h
        ca, cb = down(cosine-pad), up(cosine+pad)
        sa, sb = down(sine-pad), up(sine+pad)
        al, au = max(0.0, down(x-sb)), up(x-sa)
        bl, bu = max(0.0, down(1-cb)), up(1-ca)
        low = down(down(al*al)+down(bl*bl))
        high = up(up(au*au)+up(bu*bu))
        root_lo, root_hi = positive_sqrt_bounds(low, high)
        g_lo, g_hi = down(2*root_lo/(x*x)), up(2*root_hi/(x*x))
        value_hi = up(cb*(g_hi if cb > 0 else g_lo))
        upper_sum = up(upper_sum+(value_hi/2 if i == 112*32 else value_hi))
    trapezoid = up(h*upper_sum)
    integral_upper = up(up(trapezoid+up(112*h*h/4))+up(8/112))
    assert integral_upper < -1/64
    print("cosine trapezoid upper", trapezoid.hex())
    print("full integral upper", integral_upper.hex(), "< -1/64; W(1) < -1/(64 pi)")


if __name__ == "__main__":
    verify()
