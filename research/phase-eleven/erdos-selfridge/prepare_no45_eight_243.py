"""Add the long-branch position of modulus 243 to the endpoint tables."""

from fractions import Fraction as F

from prepare_no45_eight_ternary_tail import GEOMETRIES, main


if __name__ == "__main__":
    GEOMETRIES["243-long"] = (F(2),F(83,243),F(28,81))
    main()
