"""Clear a block of the residual finite region using integer Newton differences.

Combine the output with the n<=256 node check. Requires python-flint.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse
import json
from flint import fmpq, fmpq_poly, fmpz_poly

X=fmpq_poly([0,1])
SHIFT=fmpz_poly([1,1])


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def row(n, last):
    y=(X*X-1)/4
    b=X*X+y
    alpha=fmpq(2*n+1,n-1)
    A=[fmpq_poly([1]), X]
    V=[fmpq_poly([]), fmpq_poly([1])]
    sums=[fmpq_poly([]) for _ in range(3)]
    data={}
    den=4
    for h in range(2,last+1):
        j=h-1
        A.append(((2*j+3)*X*A[-1]-j*A[-2])/(j+3))
        V.append(((2*(n-j)+3)*X*V[-1]-(n-j+3)*V[-2])/(n-j))
        den*=4*(n-j)
        d1=A[h]-X*A[h-1]
        for k,p in enumerate((d1,A[h]-b*A[h-2],d1-y*A[h-2])):
            term=p*V[h]
            require(term[0]==0,"removable node quotient")
            sums[k]+=term.right_shift(1)
        if h<18:
            continue
        quotients=(h-1+sums[0],h-1+(h-2)*alpha*b+sums[0]+sums[1],
                   (h-2)*(1+alpha*y)+sums[2])
        nums=[]
        for q in quotients:
            p=q*den
            require(p.denom()==1 and all(p[i]==0 for i in range(1,len(p),2)),
                    "integer even numerator")
            nums.append(fmpz_poly(p.numer().coeffs()[::2]))
        data[h]=nums
    return data


def positive(poly, depth=0):
    # Signs of the coefficients of the reversed polynomial shifted by one
    # are the degree-d Bernstein signs, in reverse order.
    coeffs=poly.coeffs()
    transformed=fmpz_poly(coeffs[::-1])(SHIFT)
    if len(transformed)==len(coeffs) and all(c>0 for c in transformed.coeffs()):
        return 1,depth
    require(depth<24 and coeffs[0]>0 and sum(coeffs)>0,
            ("failed endpoint or subdivision depth",depth))
    d=len(coeffs)-1
    left=fmpz_poly([c*2**(d-i) for i,c in enumerate(coeffs)])
    n1,d1=positive(left,depth+1)
    n2,d2=positive(left(SHIFT),depth+1)
    return n1+n2,max(d1,d2)


def run(last):
    require(18<=last<257,"height range must fit the sample ranks")
    first_rank=257
    samples=[row(first_rank+i,last) for i in range(last)]
    checks=leaves=depth=0
    for h in range(18,last+1):
        for group in range(3):
            current=[sample[h][group] for sample in samples[:h]]
            while current:
                count,max_depth=positive(current[0])
                leaves+=count
                depth=max(depth,max_depth)
                checks+=1
                current=[b-a for a,b in zip(current,current[1:])]
    return {"heights":[18,last],"symbolic_integer_ranks_from":first_rank,
            "newton_difference_polynomials":checks,"positive_leaves":leaves,
            "maximum_subdivision_depth":depth,"groups_per_height":3}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--last",type=int,default=128)
    print(json.dumps(run(parser.parse_args().last),sort_keys=True))
