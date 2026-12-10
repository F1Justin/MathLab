"""Check the numerical margins for the reflected upper Jacobi spectrum."""

from fractions import Fraction as Q


def f(value):
    return Q(str(value))


def main():
    nu = f(1000)
    u = f(.867)
    sqrt_nu = f(31.62)
    sqrt_nu_upper = f(31.63)
    sqrt2 = f(1.414)
    sqrt2_upper = f(1.415)
    sqrt8 = f(2.82)
    sqrt_first = f(18.25)
    sqrt_last = f(22.36)
    assert sqrt_nu**2 < nu < sqrt_nu_upper**2
    assert sqrt2**2 < 2 < sqrt2_upper**2
    assert sqrt8**2 < 8
    assert sqrt_first**2 < nu/3 and sqrt_last**2 < nu/2
    assert u**2 > f(.75)

    # The recurrence coefficients use k >= n/2-2 or k >= n/3-2.
    for factor, e_cap, b_cap, step_cap in (
        (1-3/nu, f(3.2), 7, f(3.3)),
        (f(2)/3-3/nu, f(7.1), 22, f(7.2)),
    ):
        q_scale = 3/factor**2
        q = q_scale/nu**2
        assert (1-q)**(-3) < f(1.01)**2
        assert f(1.01)*q_scale < e_cap
        assert 6/(factor**3*(1-q)) < b_cap
        assert e_cap+b_cap*u/nu < step_cap

    assert (1-f(4.8)/nu)**(-1) < 1+f(4.9)/nu
    assert f(5.4)/(1-f(7.2)*(f(2)/3+2/nu)/nu) < f(5.5)
    assert f(3.3)/(1-f(3.3)*(f(1)/2+2/nu)/nu) < f(3.4)
    assert (1+f(6.3)*(f(2)/3))**2 > 27
    assert (1+f(4.9)/nu)*f(5.4) < f(5.5)
    assert (f(1)/3-1/nu)**(-3) < f(5.4)**2
    assert (f(1)/3-2/nu)**(-3) < 28
    assert f(5.5)+28*(1+3/(nu/3-2)) < 34
    assert f(5)/8*(nu-f(.85)) > 274

    empty_error = 87/(sqrt2*nu*sqrt_nu)
    reflected_small_upper = f(3.54)+f(6.4)*2/nu+87*sqrt2_upper/nu**2
    reflected_large_upper = 2+2*f(1.6)*f(3.5)/nu+f(3.35)*4/sqrt_nu+empty_error
    assert max(reflected_small_upper, reflected_large_upper) < f(3.56)
    assert (4-24/nu-f(3.56))/2 > f(.2)
    assert (2-f(3.35)*f(2.83)/sqrt_first-5/nu-empty_error)/2 > f(.7)

    mass = f(5.2)
    moment = f(4.5)
    slope = f(6.3)
    reverse = 1+f(4.9)/nu
    three_base = reverse*(mass**2+2*slope*mass*moment/sqrt_nu)
    empty_small_three = 2*reverse*(mass+slope/nu*(mass*f(3.5)+moment*sqrt_nu_upper))
    assert empty_small_three < f(12.5)
    assert 2*three_base < 75 and 3*three_base < 111
    assert f(.0146)*(nu-f(3.5)-u) > f(12.5)
    assert f(.1)*f(.85)*(nu-f(1.5)-u) > f(12.5)
    assert f(.09)*(nu-u) > 75 and f(.2)*(nu-u) > 111

    first_cut_small_loss = 2*f(1.6)**2*8/nu+2*f(2.83)*f(3.4)*f(1.6)*8/nu**2+4/nu
    first_cut_large_loss = (2*f(3.657)*22/nu+2*f(2.83)*f(3.4)*22/nu**2)/sqrt8+4/nu
    assert max(first_cut_small_loss, first_cut_large_loss) < f(1)/8-f(1)/16
    assert 1-(2+3/(nu-1))*f(3)/16 > f(.6)
    assert f(.6)-(f(1.2)*u+f(17.3))*2/nu > f(1)/16

    assert 1+2*(2+u/4) < f(5.5)
    assert (f(1)/2-1/nu)**(-3) < f(2.84)**2
    assert (f(1)/2-1/nu)**(-5) < (f(9)/f(1.5))**2
    assert f(3.4)*(f(1)/2+2/nu) < f(1.71)
    state_shift = f(1.71)+f(3.3)*(1+f(1.71)/nu)/nu
    assert f(2.84)*state_shift+9*(1+f(1.71)/nu) < 14
    assert 3*14+9*u+(u/4)*(f(2.84)*f(1.71)+18*u) < 55
    assert 2*mass*55 == 572
    assert 2*u*(f(8)/7)*(1+f(1)/4) < f(2.5)
    assert (1-2/nu)**(-3) < f(1.0031)**2
    assert f(13.75)*f(1.0031)/sqrt2 < f(9.76)
    assert f(13.75)*f(2.83)/sqrt_last < f(9.76)
    assert f(1.155)**2 > f(4)/3
    reflected_large = (f(5.5)*u+f(9.76)+f(15.77)*f(1.6)*(2+u)/nu
                       +f(13.75)*f(1.155)*4/sqrt_nu+572/nu)
    reflected_small = 11*(1+f(3.2)/nu)+572/nu
    assert max(reflected_large, reflected_small) < f(17.2)
    assert f(17.2)+37/nu < f(17.3)

    mask = f(1.6)
    mask_mass = f(21.1)
    x_turn = mask_mass/mask
    triple_small = 4*reverse*mask*(mass+slope/nu*(mass*x_turn+moment*sqrt_nu_upper))
    triple_large = f(8040)*3/nu
    assert 4*mask_mass*mass*f(5.5)+2*104*mass**2 < 8040
    assert max(triple_small, triple_large) < f(42.1)
    assert 3*34+u*f(5.5)/4 < 104
    final_margin = nu/16-(f(1)/16+f(3)/4)*u-f(17.3)-f(42.1)
    assert final_margin > 0

    print("All rational margins for K*u >= 1000 and K > n/2 hold.")
    print(f"Empty three-piece bounds (rounded) {float(empty_small_three):.6f} X, "
          f"{float(2*three_base):.6f}, {float(3*three_base):.6f}")
    print("Reflected correction loss < 17.3/u")
    print("Decorated three-piece loss < 42.1 H/u")
    print("Final decorated margin > 2.395 H/u")


if __name__ == "__main__":
    main()
