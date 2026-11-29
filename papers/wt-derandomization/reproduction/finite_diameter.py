"""Compare four published WT witnesses using Carter–O'Bryant–Tao, Theorem 2.3(1)."""

from fractions import Fraction
from math import ceil, isqrt


def sqrt_bounds(value):
    scale = 10**14
    root = isqrt(value.numerator * scale**2 // value.denominator)
    return Fraction(root, scale), Fraction(root + 1, scale)


def common_ceiling(lower, upper):
    if ceil(lower) != ceil(upper):
        raise ArithmeticError(f"Interval crosses an integer: {lower} to {upper}")
    return ceil(lower)


def witness(width, table_surplus, window_energy):
    coefficient = sqrt_bounds(4 * table_surplus * window_energy)
    low, high = sqrt_bounds(window_energy / table_surplus)
    threshold = common_ceiling(4 * (1 + width * low)**2, 4 * (1 + width * high)**2)
    return coefficient, threshold


def diameter(coefficient):
    k = 117**2
    u = coefficient / (2 * 117)
    return k**2 * (1 / (1 + (1 - Fraction(1, k)) * u) - u) - 1


def main():
    # The exact energies of the two-atom source are in the v1.0.0 verifier.
    width_seven = witness(
        7,
        Fraction(21409305243382221864829885109269486943, 32000000000000000000000000000000000000),
        Fraction(324366980529321462772881218808329, 244140625000000000000000000000000),
    )
    # The frozen single-window verifier proves both endpoints and its threshold.
    single_even = (Fraction("1.88562173355"), Fraction("1.88562173356")), 12595
    # Akwei's L=6 arrays, Zenodo 24138215. See the energy sums in the README.
    akwei = witness(
        11,
        Fraction(85333496128788102987315992689611872057, 128000000000000000000000000000000000000),
        Fraction(162760261444042643497770244718593, 122070312500000000000000000000000),
    )
    # Varlamov's L=12 proof, §2, commit 091844e.
    varlamov = witness(
        23,
        Fraction(1172814639933515173834491879581015223161385476153,
                 1759218604441600000000000000000000000000000000000),
        Fraction(349525, 262144),
    )
    for name, ((low, high), threshold) in (
        ("Width-seven mixture", width_seven),
        ("Single even window", single_even),
        ("Akwei L=6", akwei),
        ("Varlamov L=12", varlamov),
    ):
        if threshold > 117**2:
            raise ArithmeticError(f"{name} is outside its sufficient range")
        rounded = common_ceiling(diameter(high), diameter(low))
        print(f"{name}: sufficient from {threshold:,}, rounded diameter bound {rounded:,}")

    # The derivative in the coefficient has absolute value less than k^(3/2).
    old_low, old_high = width_seven[0]
    new_low, new_high = single_even[0]
    gain = old_high - new_low
    if old_low <= new_high or 28520**3 * gain**2 >= Fraction(24, 100)**2:
        raise ArithmeticError("The coefficient intervals do not establish the claimed gain")
    print("For 12,595 <= k < 28,520 the unrounded gain over the width-seven pair is below 0.24.")


if __name__ == "__main__":
    main()
