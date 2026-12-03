"""Follow exactly two roots through the gamma recovery, from x=0 through x=9."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import sys
sys.dont_write_bytecode = True
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import argparse
import json

from gamma_fourier import (A, ALIAS, BASE, DRIFT, MARK, N, ONE, ROW, S, ZERO,
                           Ball, ceil_q, disk, finish, grid, mag, outward,
                           terms, up, upper_abs)

M, K, D, R = 2**25, 22, 15, Q(3,2)
HEIGHT = 12
SUBDIV = 4


def validate():
    change = (14*DRIFT+HEIGHT)*Q(4500,MARK) + Q(14*6100**2,2*(A-14*6100))
    assert change < 21 and upper_abs(ONE.scale(21).exp()) < (2**31)*S
    assert Q(2**31,100)+Q(1,2**96)<M


def node_coefficients(nodes, user_x, slope=False):
    """Integrate the mark Taylor coefficients, optionally their moving-x derivatives."""
    xx = disk(user_x)
    tt = disk(BASE-DRIFT*user_x/MARK)
    drift = disk(DRIFT)
    # ratio between successive mark Taylor coefficient prefactors
    ratios = [disk((1+k*user_x/A)/(k+1)) for k in range(K)]
    rising_derivative = [Q(0)]
    for k in range(K):
        rising_derivative.append(rising_derivative[-1]+Q(k, A+k*user_x))
    rising_derivative = list(map(disk,rising_derivative))
    sums = [ZERO]*(K+1)
    slopes = [ZERO]*(K+1) if slope else None
    abs_sum=0
    for small,large,phase,weight in nodes:
        b = small+tt*large
        expf,d,dx,qx=terms(b,large,xx,slope)
        if user_x == 0:
            abs_sum += weight*upper_abs(expf)
        term=expf*phase
        if slope:
            base_slope=dx-drift*d
            logd_slope=qx-drift*xx.div(A)*d
        for k in range(K+1):
            sums[k]=sums[k]+term
            if slope:
                rate=base_slope+logd_slope.scale(k)+rising_derivative[k]
                slopes[k]=slopes[k]+term*rate
            if k<K:
                term=term*d*ratios[k]
    if user_x==0:
        # Baseline exponent <= -110 on every omitted node.
        assert (up(abs_sum,N)+(S>>120))*100 < S
    return [finish(v) for v in sums], ([finish(v) for v in slopes] if slope else None)


def lagrange_to_bernstein():
    matrix = []
    for j in range(D+1):
        pp=[Q(1)]
        for i in range(D+1):
            if i==j: continue
            den=j-i
            new=[Q(0)]*(len(pp)+1)
            for k,c in enumerate(pp):
                new[k]-=c*i/den
                new[k+1]+=c*D/den
            pp=new
        matrix.append([sum(pp[r]*Q(comb(q,r),comb(D,r)) for r in range(q+1))
                       for q in range(D+1)])
    return list(zip(*matrix))


def bernstein(nodal, weights):
    """Enclose each coordinate of the interpolation polynomial in Bernstein form."""
    out=[]
    for row in weights:
        center=sum(w*v.x for w,v in zip(row,nodal))
        radius=sum(abs(w)*v.e for w,v in zip(row,nodal))
        out.append(((center-radius).__floor__(),ceil_q(center+radius)))
    return out


def split(row):
    left,right=[row[0]],[row[-1]]
    while len(row)>1:
        row=[((a[0]+b[0])//2,up(a[1]+b[1],2)) for a,b in zip(row,row[1:])]
        left.append(row[0])
        right.append(row[-1])
    return left,list(reversed(right))


def ranges(coeffs, weights, errors):
    """Subdivide parameter intervals by de Casteljau and add analytic errors."""
    by_k=[]
    for k in range(K+1):
        blocks=[bernstein([v[k] for v in coeffs],weights)]
        for _ in range(SUBDIV):
            blocks=[p for row in blocks for p in split(row)]
        ee=errors[k]
        by_k.append([(Q(min(x[0] for x in row)-ee,S),
                      Q(max(x[1] for x in row)+ee,S)) for row in blocks])
    return list(zip(*by_k))


def tail(r, order=0):
    q=r/HEIGHT
    m=K+1
    if order==0:
        return M*q**m/(1-q)
    assert order==2
    return (M*q**m/r**2)*(m*(m-1)/(1-q)+2*m*q/(1-q)**2+2*q*q/(1-q)**3)


def verify():
    validate()
    nodes=grid()
    sample=[]
    for i in range(9*D+1):
        sample.append(node_coefficients(nodes,Q(i,D),i>=8*D))
    weights=lagrange_to_bernstein()
    # |prod(x-i/D)| <= D!/D^(D+1), and Cauchy's x radius is 4.
    errors=[ceil_q(Q(S*M*factorial(D),HEIGHT**k*4**(D+1)*D**(D+1)))
            for k in range(K+1)]
    worst_ratio=Q(0)
    min_curv=min_speed=None
    max_early=None
    max_critical=None
    for i in range(9):
        values=sample[i*D:(i+1)*D+1]
        block=ranges([v[0] for v in values],weights,errors)
        slopes=ranges([v[1] for v in values],weights,errors) if i==8 else []
        for h,c in enumerate(block):
            a2=-c[2][1]
            other=sum(mag(z)*R**k for k,z in enumerate(c) if k!=2)+tail(R)
            ratio=other/(a2*R**2)
            assert a2>0 and ratio<1,(i,h,'Rouche',float(ratio))
            worst_ratio=max(worst_ratio,ratio)
            curvature=2*a2-sum(k*(k-1)*mag(c[k])*R**(k-2)
                                for k in range(3,K+1))-tail(R,2)
            assert curvature>0,(i,h,'curvature')
            min_curv=curvature if min_curv is None else min(curvature,min_curv)
            if i<8:
                upper=c[0][1]+mag(c[1])**2/(2*curvature)
                assert upper<0,(i,h,'nonreal upper bound')
                max_early=upper if max_early is None else max(upper,max_early)
            else:
                critical=mag(c[1])/curvature
                assert critical<Q(1,5),(i,h,'critical point')
                max_critical=critical if max_critical is None else max(critical,max_critical)
                z=slopes[h]
                speed=z[0][0]-sum(mag(z[k])*Q(1,5)**k for k in range(1,K+1))-tail(Q(1,5))
                assert speed>0,(i,h,'maximum increases')
                min_speed=speed if min_speed is None else min(speed,min_speed)
    return {'row':ROW,'threshold':9,'x':'20000000/kappa in [0,9]',
            'moving_mark_center':str(BASE)+' - '+str(DRIFT)+'/10000 * x',
            'scaled_mark_radius':str(R),'mark_radius':str(R/MARK),
            'nodes':N,'retained_upper_half_nodes':len(nodes),'x_samples':9*D+1,
            'x_interpolation_degree':D,'mark_taylor_degree':K,
            'number_of_x_boxes':9*(1<<SUBDIV),'dyadic_bits':S.bit_length()-1,
            'Rouche_ratio_upper':outward((0,worst_ratio),10)[1],
            'negative_second_derivative_magnitude_lower':outward((min_curv,1),12)[0],
            'max_value_upper_on_0_to_8':outward((-1,max_early),12)[1],
            'critical_point_abs_scaled_upper_on_8_to_9':outward((0,max_critical),10)[1],
            'maximizer_value_x_speed_lower_on_8_to_9':outward((min_speed,1),12)[0],
            'root_count_on_entire_tube':2,'multiplicities_included':True}


if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=json.dumps(verify(),indent=2)+'\n'
    if args.output: args.output.write_text(result)
    print(result,end='')
