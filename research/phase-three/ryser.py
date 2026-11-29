"""Exact replay of the local inequalities and finite endpoints in ryser.md."""
from fractions import Fraction as F


def check():
    for r in (5,6):
        for a in range(r+1):
            for c in range(r-a+1):
                # Multiply the pointwise summand used for (5) by four.
                lhs = 4*(3-a)*c
                rhs = (12*c*(a==0) + 16*(a==1) + 4*(a==2)
                       - 16*((a,c)==(1,0)) - 8*((a,c)==(1,1)) - 4*((a,c)==(2,0))
                       - (r-4)*a*(a-3)*(a>=4))
                assert lhs >= rhs
    upper = lambda q: F(q*q-14*q-12,3)
    need = lambda q,u: u*(q-3)+F(4*u,u+4)*(q+1)
    for u,stop in [(12,58),(16,70),(20,83)]:
        assert all(need(q,u)>upper(q) for q in range(4,stop))
    for q,r,h,increase in [(71,5,16,28),(83,6,20,24)]:
        assert 3*h+increase>q
        assert h*(q-1)+F(h*(q+1),r)>upper(q)
    assert 24*(83-3)>upper(83)
    assert 17*(73-3)+F(17*74,5)>upper(73)
    remaining = upper(73).__floor__()-16*72
    assert 16*74-4*remaining == 68
    print("Pointwise mixed moments, order exclusions and the 68-point constraint verified.")


if __name__ == "__main__":
    check()
