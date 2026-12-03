"""Independently construct weighted paths tracking how many long columns have rooks."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

from pathlib import Path
import sys
import json
import sympy as sp
from flint import fmpq, fmpq_poly as Poly
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'schubert'))
import check_two_flags as sym

X=Poly([0,1]); ONE=Poly([1]); ZERO=Poly([])
Y=(X**2-ONE)*fmpq(1,4)
MASKS={'0':(), '1':(1,), '2':(2,), '12':(1,2)}

def excursion(n,mask,heights):
    # Unselected long columns are handled by running a separate shorter list.
    # A second rook can only be selected at a later time than the first one.
    state={(0,0):ONE}
    for i in range(1,n+1):
        new={}
        for (h,k),weight in state.items():
            for z,factor in ((h,X),(h+1,ONE),(h-1,Y)):
                if z<0 or z>n-i or (i in mask and z==0):
                    continue
                val=weight*factor
                new[z,k]=new.get((z,k),ZERO)+val
                if z and i>max(mask,default=0) and k<len(heights) and i<=heights[k]:
                    new[z,k+1]=new.get((z,k+1),ZERO)+val
        state=new
    return state.get((0,len(heights)),ZERO)

def in_x(expr):
    values=sp.Poly(expr,sym.r).all_coeffs()
    return Poly([fmpq(int(c.p),int(c.q)) for c in values[::-1]])

def verify():
    flags=[(a,b) for a in range(1,4) for b in range(1,a+1)]
    fractions=sym.symbolic(flags)
    count=0
    for n in (20,21,32):
        anchor=excursion(n,(),())
        previous=excursion(n-1,(),())
        for flagged in [(a,) for a in range(1,4)]+flags:
            heights=tuple(n-a for a in flagged)
            pol={m:excursion(n,s,heights) for m,s in MASKS.items()}
            pol['2']+=pol['1']
            for name,v in pol.items():
                rat=fractions[flagged+(name,)].subs(sym.n,n)
                num,den=sp.fraction(rat)
                d=n*(n+3)*(1-sym.r**2)
                p=in_x(num.subs(sym.d,d))
                q=in_x(den.subs(sym.d,d))
                if (q*v+X*previous*p)%anchor != ZERO:
                    raise ArithmeticError((n,heights,name))
                count+=1
    return dict(ranks=[20,21,32],one_and_two_column_flags_per_rank=9,
                masks_per_flag=4,exact_quotient_identities=count)

if __name__=='__main__':
    print(json.dumps(verify(),indent=2))
