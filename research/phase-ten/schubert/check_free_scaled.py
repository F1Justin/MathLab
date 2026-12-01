"""Integer-height Newton tests for a bounded-frequency free double-column strip."""

import argparse
from fractions import Fraction
import json
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker
from check_dyck_gap_cone import bernstein_matrix, rank_elevate
from flint import fmpq, fmpq_poly


def free_factors(maximum):
    one = fmpq_poly([1])
    square = fmpq_poly([1,-1])
    y = fmpq_poly([0,fmpq(-1,4)])
    b = square+y
    a = [one,one]
    v = [fmpq_poly([]),one]
    for j in range(1, maximum):
        a.append(((2*j+3)*(square if j%2 else one)*a[j]-j*a[j-1])/(j+3))
        v.append(2*(one if j%2 else square)*v[j]-v[j-1])
    f = [[fmpq_poly([])]*(maximum+1) for _ in range(4)]
    f[0] = a
    for j in range(2,maximum+1):
        first=a[j]-(one if j%2 else square)*a[j-1]
        f[1][j]=first
        f[2][j]=first+a[j]-b*a[j-2]
        f[3][j]=first-y*a[j-2]
    return square,a,v,f,[fmpq_poly([]),one,one+2*b,one+2*y]


def mass(group,h,k):
    if group==0:
        return k*h*(h+1)//2-h*(h+1)*(2*h+1)//6
    s = 2 if group==3 else 1
    return (h-s)*(2*k-s-h-1)//2


def sample_polynomials(depth, degree, group, floor_x, floor_y):
    origin=3+floor_x+floor_y
    maximum=origin+degree
    square,a,v,f,drifts=free_factors(maximum)
    singles=[[values[j]*v[j] for j in range(maximum+1)] for values in f]
    totals=[fmpq_poly([]) for _ in range(maximum+1)]
    values=[[None]*(degree+1-x) for x in range(degree+1)]
    for k in range(2,maximum+1):
        if k>2:
            totals[k-1]=totals[k-2]
        column=fmpq_poly([])
        powers=[k**(2*(depth-p)) for p in range(depth+1)]
        for j in range(1,k):
            g=1 if group==2 and j==2 else group
            allowed=(g==0 or (g==1 and j>=2) or (g>=2 and j>=3))
            if allowed:
                triple=f[g][j]*a[k-j]*v[k]
                if j%2 and k%2==0:
                    triple*=square
                column=column+drifts[g]+singles[g][j]+singles[g][k]-triple
            totals[j]=totals[j]+column
        if k==3:
            controls=(fmpq_poly([4,-6,4]),fmpq_poly([1,fmpq(-5,4),1]),
                      fmpq_poly([1,fmpq(-5,4),1]),fmpq_poly([]))
            if totals[2]!=controls[group]:
                raise ArithmeticError(('independent height-three polynomial',group))
        for h in range(3+floor_x,k-floor_y+1):
            x=h-3-floor_x
            y=k-h-floor_y
            q=totals[min(h,k-1)]
            at_one=mass(group,h,k)+(2*mass(3,h,k) if group==2 else 0)
            if q[0]!=at_one:
                raise ArithmeticError(('original free endpoint',group,h,k))
            coeff=[60000*q[p]*powers[p] for p in range(depth+1)]
            coeff[0]-=mass(group,h,k)*powers[0]
            values[x][y]=fmpq_poly(coeff)
    if any(p is None for row in values for p in row):
        raise ArithmeticError("incomplete Newton sample triangle")
    return values


def differences(values):
    out=[]
    while values:
        out.append(values[0])
        values=[right-left for left,right in zip(values,values[1:])]
    return out


def certify(group, band, lower, upper, floor, shifts):
    depth=3*band+11
    degree=2*depth+(3 if group==0 else 2)
    samples=sample_polynomials(depth, degree, group, *shifts)
    rows=[differences(row) for row in samples]
    coeffs={}
    den=1
    for y in range(degree+1):
        for x,poly in enumerate(differences([row[y] for row in rows[:degree+1-y]])):
            if poly:
                coeffs[x,y]=poly
                den=lcm(den,int(poly.denom()))
    matrix=bernstein_matrix(lower,upper,depth+1)
    threshold=max(0,floor-(3+sum(shifts)))
    low={}
    high_fail=0
    bad=[]
    total_bad=0
    for key,poly in coeffs.items():
        common=den//int(poly.denom())
        column=[common*int(v) for v in poly.numer().coeffs()]
        values=[sum(a*b for a,b in zip(line,column)) for line in matrix]
        if sum(key)<=threshold:
            low[key]=values
        if min(values)<0:
            total_bad+=1
            high_fail+=int(threshold==0 or sum(key)>threshold)
            if len(bad)<6:
                bad.append([list(key),[i for i,n in enumerate(values) if n<0]])
    after=high_fail+(rank_elevate(low,threshold) if total_bad and threshold else 0)
    return dict(group=group,frequency_bound=band,spectral_interval=[str(lower),str(upper)],
                cutoff=depth,gap_degree=degree,height_floor=floor,gap_floors=shifts,
                newton_columns=len(coeffs),negative_before=total_bad,negative_after=after,
                examples=bad,proved=after==0)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--group',type=int,choices=range(4),required=True)
    parser.add_argument('--bound',type=int,required=True)
    parser.add_argument('--lower',type=Fraction,required=True)
    parser.add_argument('--upper',type=Fraction,required=True)
    parser.add_argument('--height-floor',type=int,default=26)
    parser.add_argument('--gap-floors',nargs=2,type=int,default=(0,0))
    args=parser.parse_args()
    require_worker()
    if args.bound<1 or not 0<=args.lower<args.upper<=args.bound**2 or min(args.gap_floors)<0:
        parser.error('require a positive frequency bound, a positive-width squared-frequency band, and nonnegative gaps')
    out=certify(args.group,args.bound,args.lower,args.upper,max(args.height_floor,3*args.bound),args.gap_floors)
    print(json.dumps(out))


if __name__=='__main__':
    main()
