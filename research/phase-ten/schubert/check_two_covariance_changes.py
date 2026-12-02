"""Seven alternating-series bounds for a sign-changing physical Schubert covariance."""

from fractions import Fraction as F

from check_fourth_wave_pair import g


def main():
    for x, lower in (("1", "0.8"), ("9", "0.04"), ("3.5", "0.05"), ("10", "0.008")):
        assert g(x)[0] > F(lower)
    for x, upper in (("6.5", "-0.02"), ("5", "-0.12"), ("10", "0.009")):
        assert g(x)[1] < F(upper)
    print("all seven exact Bessel bounds at 1, 3.5, 5, 6.5, 9, 10 verified")


if __name__ == "__main__":
    main()
