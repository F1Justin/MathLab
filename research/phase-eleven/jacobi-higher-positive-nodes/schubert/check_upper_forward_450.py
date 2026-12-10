"""Check the numerical margins for the forward half of the upper spectrum."""

from fractions import Fraction as Q


def f(value):
    return Q(str(value))


def main():
    u = f(.867)
    nu = f(900)
    y = f(450)
    pi_upper = f(22) / 7
    gamma = f(2.83)
    slope = f(3.657)
    local_slope = f(1.6)
    state = f(3.4)
    e = f(1.7) / nu
    sqrt2 = f(1.414)
    sqrt3 = f(1.732)
    sqrt35 = f(1.87)
    sqrt8 = f(2.82)
    sqrt450 = f(21.21)
    sqrt_y_upper = f(21.22)
    sqrt_nu = f(30)
    for root, radicand in (
        (sqrt2, 2), (sqrt3, 3), (f(1.2), f(1.5)),
        (sqrt35, f(3.5)), (sqrt8, 8), (f(2.66), 8-u),
        (sqrt450, y),
    ):
        assert root ** 2 < radicand
    assert f(1.733)**2 > 3 and sqrt_y_upper**2 > y
    assert u**2 > f(.75)
    assert gamma**2 > 8 and (1+slope/2)**2 > 8
    assert f(3.2) + f(7)*u/nu < f(3.3)
    assert f(3.3)/(1 - f(1.65)/nu) < state
    assert gamma*(1+e) < f(2.9)
    assert (1-8/nu)**(-3) < (1+local_slope*8/nu)**2
    assert 2*gamma*state*f(4.5) < 87

    assert f(1.4)**2 < 2 and f(1)/8 + f(1)/7 + f(2)/7 < f(.7)
    legendre_amplitude = f(.846)
    assert legendre_amplitude**2 > f(10)/14
    assert 2*legendre_amplitude*(f(1.5)+u/f(3.5)+f(3)/13) < f(3.35)
    assert 2*legendre_amplitude*f(16)/15*(1+f(1)/8) < f(2.1)

    assert f(1.54)*local_slope*2 < 5
    assert (1-f(3.5)/nu)**(-3) < f(1.006)**2
    assert f(3.35)*f(1.006)/sqrt35 < f(1.81)
    assert f(3.35)*gamma/sqrt450 < f(1.81)
    empty_large = (2-f(1.81)-5/nu-87/(sqrt2*nu*sqrt_nu))/2
    assert empty_large > f(.09)

    x = f(1.5)
    assert 1-(x**2+3*x/2)/(4*(1+sqrt3/2)) > f(3)/8
    assert (sqrt3/2)*(f(3)/8)/pi_upper > f(.1)
    fejer_slope = f(.0219)
    assert (x/8-x**3/384)/8 > fejer_slope
    assert (1-2/(3*sqrt3))/(8*f(3.5)) > fejer_slope
    assert fejer_slope-f(6.4)/nu-87/(nu**2*f(1.2)) > f(.0146)
    assert f(2.9)*20 + f(2.9)*f(5.2)*f(.85) < 71
    assert f(5)/8*(y-f(.85)) > 71

    mass = f(5.2)
    first_moment = f(4.5)
    empty_small_three = (1+e)*(mass+slope/nu*(mass*f(3.5)+first_moment*sqrt_y_upper))
    empty_large_three = (1+e)*(mass**2+slope*mass*first_moment/sqrt450)
    assert empty_small_three < f(5.7) and empty_large_three < 32
    assert f(.1)*f(.85)*(y-f(1.5)-u) > f(5.7)
    assert f(.0146)*(y-f(3.5)-u) > f(5.7)
    assert f(.09)*(y-u) > 32

    mask = f(1.6)
    assert f(9)/7+u/4 < mask
    retain = 1-2*u/8
    assert retain**(-3) < f(1.444)**2
    assert (f(1.733)+3/(8-2*u))*f(1.444) < f(3.2)
    assert 3*f(3.2)+u/2*f(1.444) < 11
    mask_mass = f(21.1)
    assert 8*mask+22/f(2.66) < mask_mass
    assert f(51.2)+f(6.4)*u < 22*f(2.66)
    mask_error = 2*gamma*state
    first_cut_small_loss = 2*local_slope*mask*8/nu+mask_error*mask*8/nu**2+4/nu
    first_cut_large_loss = (2*slope*22/nu+mask_error*22/nu**2)/sqrt8+4/nu
    assert max(first_cut_small_loss, first_cut_large_loss) < f(1)/8-f(1)/18

    assert (1-u/4)**(-3) < (f(17.4)/12)**2
    assert f(12.6)+f(17.4)/4 < 17 and f(12.6)+f(17.4)/y < 13
    assert 2*mask*4+f(1.5)*u < f(14.2)
    assert f(1.1)**2 > f(6)/5 and 17*f(1.1)*4 < 75
    second_cut_loss = (gamma*13/sqrt450
                       + f(14.2)*local_slope*(4+u)/nu
                       + 75/sqrt_nu
                       + mask_error*22/(sqrt2*nu*sqrt_nu))
    assert second_cut_loss < f(4.4)

    x_turn = mask_mass/mask
    triple = 2*(1+e)*mask*(mass+slope/nu*(mass*x_turn+first_moment*sqrt_y_upper))
    assert triple < 19
    decor = y/18-u/18-3*u/4-f(23.4)
    assert decor > 0

    print("All rational margins for K*u >= 450 and K <= n/2 hold.")
    print(f"Medium empty-prefix margin per X > {float(fejer_slope-f(6.4)/nu-87/(nu**2*f(1.2))):.6f}")
    print(f"Large empty-prefix margin > {float(empty_large):.6f}")
    print(f"Decorated second-cut loss < {float(second_cut_loss):.6f}/u")
    print(f"Decorated three-piece loss < {float(triple):.6f} H/u")
    print(f"Final decorated margin > {float(decor):.6f} H/u")


if __name__ == "__main__":
    main()
