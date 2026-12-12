"""Rational replay for row insertions and the two boundary optimizations."""
from fractions import Fraction as Q
from math import comb, factorial
from itertools import product


def coefficients(j,N):
    # The distinguished label recurrence is independent of saddle interpolation.
    rows=[[1]]
    for v in range(1,N+1):
        a=[0]*(1+v//j)
        for size in range(1,v+1):
            for k,c in enumerate(rows[v-size]):
                a[k+int(size>=j)]+=comb(v-1,size-1)*c
        rows.append(a)
    def shifted(v,k):
        return Q(sum(comb(h,k)*a for h,a in enumerate(rows[v]) if h>=k),factorial(v))
    def C(m,k):
        return shifted(m+j*k,k)*factorial(k)*factorial(j)**k
    def R(v,k):
        return shifted(v,k-1)/shifted(v,k)
    for v in range(j,N+1-j):
        for k in range(v//j+1):
            m=v-k*j
            B=sum(Q(factorial(j),factorial(j+l))*C(m-l,k) for l in range(m+1))
            assert shifted(v+j,k+1)/shifted(v,k)==B/(C(m,k)*(k+1)*factorial(j))
            assert shifted(v+1,k)/shifted(v,k)==C(m+1,k)/C(m,k)
            if k:
                assert R(v+j,k+1)/R(v,k)>=Q(k+1,k)
                assert R(v,k)>R(v+1,k)


def actions():
    # Polynomial identity by a tensor grid with more nodes than the
    # separate degrees in P=pi^2, G=sqrt(r)*gamma, D=sqrt(r)*Delta,
    # E=exp(-c), V=H+3c/4. Use the limiting value sqrt(r)*B=1/2.
    for P,G,D,E,V in product(map(Q,(1,2,3)),repeat=5):
        central=G**2/2+G*P+P**2/6+E*P
        side=(G**2/2-2*P*D**2-2*P*V+(P+P**2)/2+P*G+2*P*D)
        assert central-side==2*P*(V+E/2+(D-Q(1,2))**2-Q(1,2)-P/6)
    # c=-log(w), rewritten here at the derivative equation,
    # and h(t+u/2)-3u/4. Separate polynomial degrees <= 2.
    for w,t,u in product(map(Q,(-2,0,3)),repeat=3):
        c=w-2*t-u-Q(1,2)
        x=t+u/2+c/2-Q(1,2)
        assert Q(3,4)-w/2+x==0
        assert Q(1,2)-3*c/4-w/2-x*x-3*u/4==Q(5,16)+3*t/2-w/2-w*w/4
        D=w/2+w*w/4
        assert 1+4*D==(1+w)**2
    assert Q(3,4)-Q(3,2)/2==0
    assert Q(1,2)-Q(3,2)/2==-Q(1,4)
    # Residue rectangle slack in units 1/d, using pi < 4.
    assert Q(30**2,2)-Q(8**2,2)>100


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for j in (2,3,4,5,7,9,13):
        coefficients(j,38)
    print('translated rows through 38: exact insertions and adjacent / aligned comparisons')
    actions()
    print('exact action tilt cancellation, amplitude optimization and first-failure transport identities')
