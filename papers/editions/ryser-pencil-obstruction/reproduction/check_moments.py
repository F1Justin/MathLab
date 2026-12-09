"""Check the finite near-threshold bounds and the q=73 point types."""
from collections import Counter
from fractions import Fraction


def split_bound(q):
    return Fraction(q*q - 14*q - 12, 3)


def core_budget(q, h):
    return 52 * split_bound(q) - 16*h*(q+1) - 8*q + 3*q*(q+1)


def check_endpoints():
    for a in range(6):
        for c in range(6-a):
            if a == 0 and c > 0:
                assert c*(c-1) >= 8*c-20
            if a > 0:
                assert 3*c*(c-1) >= 2*(4-a)*(c-1) - 2*(a == 5)
    assert core_budget(73, 16) // 60 == 1185
    assert (3*16 + 28-73)*74 == 222
    assert 16*74-4*(split_bound(73).__floor__()-1168) == 132
    assert 73-(1185-1168) == 56
    assert 72-(1185-1152) == 39
    assert core_budget(79, 18) < 60*1402 < 60*18*78
    assert 20*80 + Fraction(20*84, 5) > split_bound(83)
    assert core_budget(83, 19) == 93776
    assert core_budget(83, 19) // 60 == 1562
    assert Fraction(core_budget(83, 19)-60*1558, 40) == Fraction(37, 5)
    assert (3*19+28-83)*84 == 168
    assert 82-(1562-1558) == 78
    assert 19*84-4*(1905-1558) == 208
    print("PASS: second mixed-moment ingredients and q=73,79,83 bounds")


def check_point_types():
    cells = [
        (0, 0, 1156, 611),
        (0, 4, 176, 140),
        (0, 5, 96, 0),
        (1, 1, 194, 194),
        (1, 2, 398, 102),
        (2, 1, 22, 11),
        (3, 0, 213, 60),
        (3, 1, 2480, 1204),
        (3, 2, 287, 224),
        (4, 0, 155, 75),
        (4, 1, 152, 80),
    ]
    points = Counter()
    for a, c, multiplicity, twos in cells:
        points[a, c, 0] = multiplicity-twos
        points[a, c, 2] = twos
    points.subtract({(3, 1, 0): 200, (3, 1, 2): 600})
    points.update({(3, 1, 1): 600, (3, 1, 3): 200})
    assert all(count >= 0 for count in points.values())
    points = +points

    def moment(weight):
        return sum(count*weight(*point) for point, count in points.items())

    q, h = 73, 16
    Q = q+1
    assert moment(lambda a, c, b: 1) == q*q
    first = tuple(sum(point[i]*count for point, count in points.items())
                  for i in range(3))
    factorial_second = tuple(
        sum(point[i]*(point[i]-1)*count for point, count in points.items())
        for i in range(3)
    )
    mixed = tuple(sum(point[i]*point[j]*count for point, count in points.items())
                  for i, j in ((0, 1), (0, 2), (1, 2)))
    assert first == (2*q*Q, q*Q, q*Q)
    assert factorial_second == (4*q*Q, q*Q, q*Q)
    assert mixed == (2*q*Q, 2*q*Q, q*Q)
    assert max(a+c for a, c, b in points) == 5
    assert max(b+c for a, c, b in points) == 6
    assert h > 2*(1+6)
    assert moment(lambda a, c, b: int(a==1)) == 8*Q
    assert all(b+c >= 2 for a, c, b in points if a == 1)
    assert moment(lambda a, c, b: c*(a==0)) == h*Q
    assert moment(lambda a, c, b: b*(a==c==0)) == 1222 >= h*Q
    assert moment(lambda a, c, b: int(a==0)) <= split_bound(q)
    core = moment(lambda a, c, b: int(a==c==0))
    assert core == 1156
    assert all(core >= h*(Q-a-c) for a, c, b in points if a+c > 0)
    print("PASS: q=73 integer point types, first and second moments, occupancy budgets")


if __name__ == "__main__":
    check_endpoints()
    check_point_types()
