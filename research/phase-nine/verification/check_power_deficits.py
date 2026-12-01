"""Exact spot audit of the parity, free endpoint, row-deletion sign and beta margin."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

from fractions import Fraction
from math import comb, factorial
import argparse
import json
from pathlib import Path
import sympy as sp

def run():
    r=sp.Symbol('r')
    R=sp.Poly(r,r,domain=sp.QQ)
    O=sp.Poly(1,r,domain=sp.QQ)
    Z=O.mul_ground(0)
    Y=(R*R-O).mul_ground(sp.Rational(1,4))
    mask_polys=[(O,),(O,-R),(O,Z,-(R*R+Y)),(O,-R,-Y)]
    A=[O,R]
    for i in range(1,27):
        A.append(((2*i+3)*R*A[-1]-i*A[-2]).mul_ground(sp.Rational(1,i+3)))
    U={-2:-O,-1:Z,0:O}
    for i in range(1,28):U[i]=2*R*U[i-1]-U[i-2]
    n=75
    V={-1:O.mul_ground(sp.Rational(-n,n+3)),0:Z,1:O}
    for i in range(1,26):
        V[i+1]=((2*(n-i)+3)*R*V[i]-(n-i+3)*V[i-1]).mul_ground(sp.Rational(1,n-i))
    parity=0
    for l in range(1,24):
        for ind,mask in enumerate(mask_polys):
            high=A[l]*sum((c*(V[l+i-2]-R*V[l+i-1]) for i,c in enumerate(mask)),Z)
            free=A[l]*sum((c*(U[l+i-3]-R*U[l+i-2]) for i,c in enumerate(mask)),Z)
            for h in (high,free,high-free):
                assert all(k[0]%2==1 for k in h.monoms()) or h.is_zero
                assert h.rem(R).is_zero
            assert free.eval(1)==(-1 if ind==0 else 0)
            if ind:assert free.exquo(R).rem(O-R*R).is_zero
            parity+=1
    deletions=0
    for n in (12,17,21):
        for l in range(1,7):
            k=n-l
            direct=sum((A[n]-A[j]*A[n-j]-A[k]*A[l]+A[j]*A[k-j]*A[l]
                        for j in range(1,k)),Z)
            pref=sum((A[n]-A[j]*A[n-j] for j in range(1,k)),Z)
            square=sum((A[i]*A[k-i] for i in range(k+1)),Z)
            assert direct==pref-A[l]*((k+1)*A[k]-square)
            assert Y*square==A[k+2]-R*A[k+1]
            deletions+=1
    beta=Fraction(1);moment=Fraction(1);b0=Fraction(0)
    for B in range(80):
        b0+=moment
        moment*=Fraction(2*B+3,2*(B+3))
        beta*=Fraction(2*B+3,2*(B+2))
        assert 4-b0==4*beta and (4-b0)**2*(B+1)>=4
    # Rebuild each first difference from the beta-binomial integral itself.
    rising=[Fraction(1)]
    for i in range(80):
        rising.append(rising[-1]*Fraction(2*i+3,2))
    ratios=0
    for B in range(2,81):
        denominator=Fraction(factorial(B+2),2)
        d=[Fraction(B+1,l+1)*comb(B,l)*rising[l]*rising[B-l]/denominator
           for l in range(B+1)]+[Fraction(0)]
        e=[(l+1)*(d[l]-d[l+1]) for l in range(1,B+1)]
        for l in range(1,B):
            ratio=Fraction((l+2)*(2*l+3)*(B-l),
                           (l+1)*(l+3)*(2*(B-l)-1))
            assert e[l]/e[l-1]==ratio and Fraction(1,2)<=ratio<=2
            ratios+=1
        total=sum(e)
        assert 5*sum(e[1::2])>=total and total<=4
    # Evaluate the original Jacobi--Chebyshev sum, separately from the weights.
    sine_bounds=0
    for numerator in range(1,25):
        node=sp.Rational(numerator,25)
        total=sp.Rational(0)
        for l in range(1,26):
            total+=A[l].eval(node)*U[l-1].eval(node)/node
            assert (1-node**2)*total<=sp.Rational(19,5)
            sine_bounds+=1
    return {'mask_and_end_shift_cases':parity,'exact_deleted_empty_rows':deletions,
            'checked_beta_margins':80,'beta_binomial_adjacent_ratios':ratios,
            'parity_mass_cutoffs':79,'rational_sine_bounds':sine_bounds,
            'status':'all identities verified'}

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    report=json.dumps(run(),indent=2)+'\n'
    if args.output:args.output.write_text(report)
    print(report,end='')
