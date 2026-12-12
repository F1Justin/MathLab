"""Exact polynomial and simple integer checks for the odd-cube asymptotics."""
from fractions import Fraction as Q
from itertools import product


def verify():
    # Grid lengths strictly exceed the separate polynomial degrees.
    for p,z in product(map(Q,(1,2,3,4)),repeat=2):
        assert z**3-p**3-3*p*z*(z-p)==(z-p)**3
    # P stands for pi^2. H_*=P/6-1/4+(3/4)log(3/2).
    for w,P in product(map(Q,(0,1,2)),repeat=2):
        D=(w*w+2*w)/4
        T=(D-P/6-Q(5,16))*2/3
        assert 2*T+Q(1,2)-w==(w-Q(1,2))**2/3-2*P/9
        assert 2*w*(w-Q(1,2))-3==(2*w-3)*(w+1)
        assert Q(1,3)-2*P/9==-4*(P/6-Q(1,4))/3
    w=Q(3,2)
    assert ((w*w+2*w)/4-Q(5,16))*2/3==Q(2,3)
    assert (Q(2,3)+1/w**2)*(3/(w+1))**2/2==Q(4,5)
    # The integer at the upper endpoint of an odd-cube interval
    # sometimes lies exactly on a rational boundary.
    for a,b in ((-Q(5,6),Q(5,6)),(-Q(1,7),Q(5,13)),(Q(1,2),Q(5,2))):
        for p in range(9,180,2):
            lo=-(-(Q(p**3,2)+3*p*a)//1)
            hi=(Q(p**3,2)+3*p*b)//1
            assert abs(hi-lo+1-3*p*(b-a))<=1
            for j in (lo-1,lo,hi,hi+1):
                assert (a<=Q(2*j-p**3,6*p)<=b)==(lo<=j<=hi)
    for m in range(300):
        assert sum(range(1,2*m,2))==m*m


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    verify()
    print('odd-cube phase, exponent, derivative, lower envelope and odd-integer counts verified exactly')
