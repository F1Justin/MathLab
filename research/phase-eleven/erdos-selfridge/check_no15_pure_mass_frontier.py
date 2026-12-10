"""Exact consequences of the four checked head-loss values."""

from fractions import Fraction as F


LOW_NO_FIVE = F(459,1000)
LOW_FULL = F(757259179,10**9)
HIGH_NO_FIVE = F(738582927,10**9)
HIGH_FULL = F(1111721819,10**9)


def interpolate(x, lo, hi):
    return (1-x)*lo+x*hi


def main():
    x5 = F(15,19)
    v0 = F(694417986,10**9)
    v1 = interpolate(x5,HIGH_NO_FIVE,HIGH_FULL)
    c3 = F(6,5)+F(4,5)*(1-v0)/(v1-v0)
    threshold_three = 1-1/c3
    assert threshold_three == F(29660450323,61841536618) > F(1,2)-F(1,27)
    x3 = (F(162,83)-F(6,5))/F(4,5)
    v0 = interpolate(x3,LOW_NO_FIVE,HIGH_NO_FIVE)
    v1 = interpolate(x3,LOW_FULL,HIGH_FULL)
    c5 = F(4,3)*(1-v0)/(v1-v0)
    threshold_five = 1-1/c5
    assert threshold_five == F(593738363,92382126776) > F(1,500)
    print("No modulus 5 implies pure ternary mass >=", threshold_three)
    print("No new modulus 81 implies pure five-adic mass >=", threshold_five)


if __name__ == "__main__":
    main()
