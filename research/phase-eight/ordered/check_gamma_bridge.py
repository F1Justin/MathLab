"""Standard-library certificate: gamma-mixed large-block partitions are not
real-rooted at j=9,n=18420 for every alpha >= 20,000,000.

F_alpha(z,t)=(1-B_9(z,t)/alpha)**(-alpha), with the limit exp(B_9)
at alpha=infinity. All arithmetic used for acceptance is integer dyadic-disk
arithmetic. No floating roots, numerical integration, external CAS, or paid API.

The circle/alias strategy and disk arithmetic are adapted from MathLab's
papers/editions/large-blocks/check_laguerre_dyadic.py at 529dca0.
The gamma interpolation, parameter Taylor certificate and its tail estimates
are new to this research record. See gamma-bridge.md for the proof.
"""
from math import factorial, isqrt
import argparse
import json
from pathlib import Path
import time

S = 1 << 144
N = 1 << 17
A = 20_000_000
ORDER = 16
ROW = 18420
OFFSET = 2285
M9 = 6100
M10 = 16000


def up(a, b):
    return -(-a // b)


class Ball:
    """Complex disk with center (x+iy)/S and radius e/S."""
    __slots__ = ("x", "y", "e")
    def __init__(self, x, y=0, e=0):
        self.x, self.y, self.e = x, y, e
    def __add__(a, b):
        return Ball(a.x+b.x, a.y+b.y, a.e+b.e)
    def __sub__(a, b):
        return Ball(a.x-b.x, a.y-b.y, a.e+b.e)
    def scale(a, n):
        return Ball(a.x*n, a.y*n, a.e*abs(n))
    def div(a, n):
        assert n > 0
        return Ball(a.x//n, a.y//n, up(a.e,n)+2)
    def norm(a):
        return isqrt(a.x*a.x+a.y*a.y)+1
    def __mul__(a,b):
        radius=a.norm()*b.e+b.norm()*a.e+a.e*b.e
        return Ball((a.x*b.x-a.y*b.y)//S,
                    (a.x*b.y+a.y*b.x)//S,up(radius,S)+2)
    def exp(a):
        k=0;z=a
        while 2*(z.norm()+z.e)>S:
            k+=1;z=a.div(1<<k)
        v=ONE
        for h in range(24,0,-1):
            v=ONE+(z*v).div(h)
        v.e+=up(2*S,(1<<25)*factorial(25))
        for _ in range(k):v=v*v
        return v

ONE=Ball(S)
ZERO=Ball(0)


def roots():
    def sqrt_real(h):
        assert h.x-h.e>=0
        lo=isqrt((h.x-h.e)*S)
        hi=isqrt((h.x+h.e)*S)+1
        return (lo+hi)//2,up(hi-lo,2)
    c=ZERO
    for _ in range(N.bit_length()-3):
        a,ae=sqrt_real((ONE+c).div(2))
        b,be=sqrt_real((ONE-c).div(2))
        c=Ball(a,e=ae)
    step=ae+be+2
    assert 2*N*step<S
    err=2*N*step
    x,y=S,0;out=[]
    for _ in range(N):
        out.append(Ball(x,y,err))
        x,y=(x*a-y*b)//S,(x*b+y*a)//S
    return out


def constants():
    """Certify all rounded analytic constants independently of the main run."""
    a9=sum(9**k*S//factorial(k) for k in range(1,9))
    # Each floor loses less than 1/S.
    a9=Ball(a9,e=8)
    e9=ONE.scale(9).exp()
    e10=ONE.scale(10).exp()
    assert e9.x+e9.e<8104*S
    assert e10.x+e10.e<23000*S
    # |S9+tL9| <= .47 S9 + .53(e9-1) < 6100.
    bound9=(a9.scale(47)+(e9-ONE).scale(53)).div(100)
    assert bound9.x+bound9.e<M9*S
    a10=sum(10**k*S//factorial(k) for k in range(1,9))
    assert a10+8<7400*S
    assert 47*7400+53*(23000-1)<100*M10
    # At |s|=4 the gamma correction exponent is bounded by this number.
    h=ONE.scale(2*M9*M9).div(A-4*M9)
    inv2=ONE.scale(A*A).div((A-4*M9)**2)
    c=h.exp()*inv2*(ONE+ONE.scale(4).div(A))
    assert c.x+c.e<43*S
    # The coefficient bounds used on discarded nodes at |s|=1.
    h1=ONE.scale(M9*M9).div(2*(A-M9))
    bound1=h1.exp()*ONE.scale(A*A).div((A-M9)**2)*(ONE+ONE.div(A))
    assert bound1.x+bound1.e<3*S
    # Alias estimates on |z|=10 for all k<=2 and m<=ORDER.
    # The actual exponent is <16007, and the Taylor coefficient envelopes
    # have exponent <16026. Derivative amplitudes and geometric tails fit
    # comfortably in the extra allowance 100 below.
    assert A>4*M10
    assert 2*M10*M10 < 26*(A-4*M10)
    assert ROW+N >= 10*(M10-OFFSET+26+100+96)
    # exp(-48)<2^-69 (using verified integer-disk exponentiation).
    e48=ONE.scale(48).exp()
    assert e48.x-e48.e>(1<<69)*S
    return True


def coeffs(rot):
    """Return Taylor coefficient disks in s=A/alpha, and a common tail.

    At every grid point, G_alpha=e^B sum_m C_m(B)s^m. The first and second
    t derivatives are evaluated by formal multiplication by
    L/(1-sB/A) and (1+s/A)L^2/(1-sB/A)^2, respectively.
    """
    sums=[[ZERO for _ in range(ORDER+1)] for _ in range(3)]
    far_count=0
    abs_sum=0
    visited=0
    t=ONE.scale(-60293).div(125000)
    def visit(lo,hi):
        nonlocal far_count,abs_sum,visited
        mid=(lo+hi-1)//2
        z=rot[mid].scale(9)
        z.e+=up(63*S*max(mid-lo,hi-1-mid),N)
        small=ONE
        for h in range(8,0,-1):small=ONE+(z*small).div(h)
        large=z.exp()-small
        b=small-ONE+t*large
        exponent=b-ONE.scale(OFFSET)
        if exponent.x+exponent.e<=-48*S:
            far_count+=hi-lo
        elif hi-lo>1:
            cut=(lo+hi)//2;visit(lo,cut);visit(cut,hi)
        else:
            visited+=1
            expb=exponent.exp()
            abs_sum+=expb.norm()+expb.e
            term=expb*rot[(-ROW*mid)%N]
            w=b.div(A)
            hs=[ZERO]
            power=ONE
            for r in range(1,ORDER+1):
                power=power*w
                hs.append((b*power).scale(r).div(r+1))
            cs=[ONE]
            for m in range(1,ORDER+1):
                value=ZERO
                for r in range(1,m+1):value=value+hs[r]*cs[m-r]
                cs.append(value.div(m))
            ds=[];es=[]
            for m in range(ORDER+1):
                ds.append(cs[m] if m==0 else cs[m]+w*ds[m-1])
                es.append(ds[m] if m==0 else ds[m]+w*es[m-1])
                e=es[m] if m==0 else es[m]+es[m-1].div(A)
                sums[0][m]=sums[0][m]+term*cs[m]
                sums[1][m]=sums[1][m]+term*ds[m]*large
                sums[2][m]=sums[2][m]+term*e*large*large
    visit(0,N)
    # In a discarded node all three amplitudes at |s|=1 are at most
    # 3*8192^k. Hence these dyadic bounds dominate every coefficient.
    for k in range(3):
        for m in range(ORDER+1):
            value=sums[k][m]
            value.e+=far_count*(S>>(64-14*k))
            value=value.div(N)
            value.e+=S>>96
            assert abs(value.y)<=value.e
            sums[k][m]=Ball(value.x,e=value.e)
    abs_sum+=far_count*up(S,1<<69)
    avg_abs=up(abs_sum,N)
    # Cauchy in |s|=4: 43*4^(-ORDER)/3 for |s|<=1.
    tails=[up(avg_abs*43*(1<<(13*k)),3*4**ORDER)+(ORDER+2)*(S>>96) for k in range(3)]
    return sums,tails,visited,avg_abs


def evaluate(coefficients,s,tail):
    v=ZERO
    for c in reversed(coefficients):v=v*s+c
    v.e+=tail
    return v


def verify(data,bins=256):
    rows,tails,visited,avg_abs=data
    worst_num=0;worst_den=1
    boxes=[]
    for i in range(bins):
        # Exact interval [i/bins,(i+1)/bins] enclosed by a real disk.
        s=ONE.scale(2*i+1).div(2*bins)
        s.e+=up(S,2*bins)
        p,d,h=[evaluate(rows[k],s,tails[k]) for k in range(3)]
        assert p.x+p.e<0,(i,'P sign')
        assert h.x+h.e<0,(i,'P second derivative sign')
        product=(p.x+p.e)*(h.x+h.e)
        dsquare=(abs(d.x)+d.e)**2
        assert dsquare<product,(i,'Laguerre',dsquare,product)
        if dsquare*worst_den>worst_num*product:
            worst_num,worst_den=dsquare,product
        boxes.append((i,dsquare,product))
    # This is a conservative uniform display, still checked exactly.
    millionth=up(10**6*worst_num,worst_den)
    assert millionth<1_000_000
    assert millionth*worst_den>10**6*worst_num
    return {'threshold':9,'row':ROW,'t_numerator':-60293,
            't_denominator':125000,'alpha_lower_bound':A,
            'alpha_range':'all real alpha >= alpha_lower_bound',
            'taylor_order':ORDER,'parameter_bins':bins,
            'fourier_nodes':N,'visited_nodes':visited,
            'dyadic_precision_bits':144,
            'uniform_ratio_bound_millionths':millionth,
            'normalized_tail_bounds':[str(x)+'/'+str(S) for x in tails],
            'all_parameter_boxes_passed':True}


def main():
    if not __debug__:raise SystemExit('Run without -O.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    parser.add_argument('--coefficient-output',type=Path)
    args=parser.parse_args()
    start=time.monotonic();constants()
    data=coeffs(roots())
    if args.coefficient_output:
        rows,tails,visited,avg_abs=data
        args.coefficient_output.write_text(json.dumps({'A':A,'ORDER':ORDER,
           'rows':[[[v.x,v.y,v.e] for v in row] for row in rows],
           'tails':tails,'visited':visited,'avg_abs':avg_abs},indent=2)+'\n')
    result=verify(data)
    result['elapsed_seconds']=round(time.monotonic()-start,3)
    if args.output:args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
