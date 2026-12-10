"""Exact adjacent Schubert row certificates for masks in a fixed prefix."""

import argparse
import json
from math import atan2, comb, cos, gcd, isqrt, lcm, pi, sin

from flint import fmpq, fmpq_poly, fmpz_poly


def cut_terms(mask, height):
    cut = mask
    while True:
        previous, steps = 0, []
        for row in range(1, height+1):
            if cut & (1 << (row-1)):
                steps.append(row-previous)
                previous = row
        yield previous, steps, (-1)**len(steps)
        if cut == 0:
            return
        cut = (cut-1) & mask


def integer_jacobi(rank):
    z = fmpz_poly([0,1])
    y = z-1
    polys = []
    for m in range(rank+1):
        poly = fmpz_poly()
        for k in range(m//2+1):
            catalan = comb(2*k,k)//(k+1)
            poly += comb(m,2*k)*catalan*4**(m//2-k)*z**(m//2-k)*y**k
        polys.append(poly)
    return polys


def row_vectors(rank, height):
    polynomials = integer_jacobi(rank)
    z = fmpz_poly([0,1])
    vectors = []
    for mask in range(1 << height):
        rows = []
        for m in (rank, rank-1):
            total = fmpz_poly()
            for last, lengths, sign in cut_terms(mask,height):
                pieces = lengths + [m-last]
                product = fmpz_poly([sign])
                for length in pieces:
                    product *= polynomials[length]
                pairs = sum(length % 2 for length in pieces)//2
                total += product*(4*z)**pairs
            if mask:
                total, remainder = divmod(total,1-z)
                assert not remainder
            rows.append(total)
        vectors.append(tuple(rows))
    return vectors


def principal_ideals(height):
    """Feasible row sets after the selected column heights are fixed."""
    rows = [tuple(i+1 for i in range(height) if mask & (1 << i))
            for mask in range(1 << height)]
    return [[mask for mask, row in enumerate(rows)
             if len(row)==len(top) and all(i<=j for i,j in zip(row,top))]
            for top in rows]


def column_vectors(vectors, height):
    return [tuple(sum((vectors[mask][i] for mask in masks), fmpz_poly())
                  for i in range(2))
            for masks in principal_ideals(height)]


def bernstein(poly, degree, denominator):
    return [sum(int(poly[j])*comb(i,j)*(denominator//comb(degree,j)) for j in range(i+1))
            for i in range(degree+1)]


def separator(values):
    angles=[]
    for a,b in values:
        scale=max(abs(a),abs(b))
        if not scale:
            return None
        angles.append(atan2(b/scale,a/scale))
    angles.sort()
    cyclic = angles[1:]+[angles[0]+2*pi]
    gap, start = max((b-a,b) for a,b in zip(angles,cyclic))
    if gap <= pi:
        return None
    midpoint = start+(2*pi-gap)/2
    return round(10**8*cos(midpoint)),round(10**8*sin(midpoint))


def split(coefficients):
    work=list(coefficients)
    degree=len(work)-1
    left, right = [work[0] << degree], [work[-1] << degree]
    for step in range(degree):
        work=[a+b for a,b in zip(work,work[1:])]
        power=degree-step-1
        left.append(work[0] << power)
        right.append(work[-1] << power)
    return left,right[::-1]


def finite(rank,height,limit,columns):
    vectors=row_vectors(rank,height)
    if columns:
        vectors=column_vectors(vectors,height)
    degree=rank//2
    denominator=lcm(*(comb(degree,i) for i in range(degree+1)))
    coefficients=[(bernstein(a,degree,denominator),bernstein(b,degree,denominator))
                  for a,b in vectors]
    middle_weights=[comb(degree,i) for i in range(degree+1)]
    todo=[(coefficients,0,0)]
    leaves = maximum = 0
    while todo:
        entries, depth, cell = todo.pop()
        maximum=max(maximum,depth)
        midpoint=[(sum(a*w for a,w in zip(first,middle_weights)),
                   sum(b*w for b,w in zip(second,middle_weights)))
                  for first,second in entries]
        direction=separator(midpoint)
        if direction is not None:
            a,b=direction
            if all(a*p+b*q>0 for first,second in entries for p,q in zip(first,second)):
                leaves+=1
                continue
        if depth >= limit:
            raise ArithmeticError(("unresolved cone interval",rank,height,cell,depth))
        left,right=[],[]
        for a,b in entries:
            l0,r0=split(a)
            l1,r1=split(b)
            left.append((l0,l1))
            right.append((r0,r1))
        todo.append((right,depth+1,2*cell+1))
        todo.append((left,depth+1,2*cell))
    return leaves,maximum


def determinant(v,w):
    return v[0]*w[1]-v[1]*w[0]


def obstruction():
    rank,height=8,6
    vectors=row_vectors(rank,height)
    z=fmpq(64,81)
    e,j,k=[tuple(p(z) for p in vectors[mask]) for mask in (0,1,33)]
    det=determinant(j,k)
    a=-determinant(e,k)/det/(1-z)
    b=determinant(e,j)/det/(1-z)
    assert a>0 and b>0
    assert all(e[i]+(1-z)*(a*j[i]+b*k[i])==0 for i in range(2))
    print(json.dumps({"mode":"shared root","ranks":[7,8],"first_mask":[1],
                      "second_mask":[1,6],"weights":[str(a),str(b)],
                      "normalized_root":"8/9","physical_root":"-1/17"}),flush=True)


def symbolic_pairs(height):
    import sympy as s
    n,x,z=s.symbols("n x z")
    base=[s.Poly(1,n,x),s.Poly(x,n,x)]
    for i in range(2,height+1):
        b=s.Rational(i-1,i+2)
        base.append((1+b)*s.Poly(x,n,x)*base[-1]-b*base[-2])
    delta=s.Poly(1,n,x)
    for i in range(1,height+1):
        delta*=s.Poly(n-i,n,x)
    backwards=[(s.Poly(1,n,x),s.Poly(0,n,x)),(s.Poly(0,n,x),s.Poly(1,n,x))]
    for k in range(1,height+1):
        first=s.Poly((2*n-2*k+3)*x,n,x)
        previous=s.Poly((n-k+3)*(1 if k==1 else n-k+1),n,x)
        backwards.append(tuple(first*a-previous*b for a,b in zip(backwards[k],backwards[k-1])))
    scaled=[]
    for k in range(height+2):
        multiplier=s.Poly(1,n,x)
        for j in range(max(k,1),height+1):
            multiplier*=s.Poly(n-j,n,x)
        scaled.append(tuple(p*multiplier for p in backwards[k]))
    a,c={},{}
    for mask in range(1 << height):
        rows=[]
        for offset in (0,1):
            row=[s.Poly(0,n,x),s.Poly(0,n,x)]
            for last,lengths,sign in cut_terms(mask,height):
                coeff=s.Poly(sign,n,x)
                for length in lengths:
                    coeff*=base[length]
                for i,p in enumerate(scaled[last+offset]):
                    row[i]+=coeff*p
            rows.append(tuple(row))
        a[mask],c[mask]=rows

    def lower(power_poly):
        total=s.Poly(0,n,z,domain=s.QQ)
        for (i,j), coeff in power_poly.terms():
            assert j%2==0
            total+=s.Poly(coeff*n**i*(1-z)**(j//2),n,z,domain=s.QQ)
        return total

    delta_squared=lower(delta*delta)
    assert lower(determinant(a[0],c[0]))==delta_squared
    linear={}
    quadratic={}
    for i in range(1,1 << height):
        linear[i]=lower(determinant(a[0],c[i])+determinant(a[i],c[0]))
        for j in range(1,i+1):
            doubled=lower(determinant(a[i],c[j])+determinant(a[j],c[i]))
            quotient,remainder=divmod(doubled,s.Poly(2*z,n,z,domain=s.QQ))
            assert remainder.is_zero
            quadratic[i,j]=quotient
    return n,z,delta_squared,linear,quadratic


def positive(poly, rank_floor, lo, hi):
    n,z=poly.gens
    parts={}
    for (a,b),Value in poly.terms():
        coeff=fmpq(int(Value.p),int(Value.q))
        parts.setdefault(b,[fmpq(0)]*(poly.degree(n)+1))[a]=coeff
    columns=[fmpq_poly(parts.get(k,[]))(fmpq_poly([rank_floor,1]))
             for k in range(poly.degree(z)+1)]
    for tiles in (1,4,16,64):
        if all(chart(columns,lo+(hi-lo)*j/tiles,lo+(hi-lo)*(j+1)/tiles)
               for j in range(tiles)):
            return
    raise ArithmeticError(("symbolic chart unresolved",rank_floor,str(lo),str(hi)))


def chart(columns,left,right):
    degree=len(columns)-1
    for j in range(degree+1):
        coefficient=fmpq_poly()
        for k,p in enumerate(columns):
            weight=sum(comb(k,i)*comb(degree-k,j-i)*left**(k-i)*right**i
                       for i in range(max(0,j-degree+k),min(j,k)+1))
            coefficient+=p*weight
        if any(c<0 for c in coefficient.coeffs()):
            return False
    return True


def large(height,floor,cut):
    import sympy as s
    n,z,den,linear,quadratic=symbolic_pairs(height)
    zero,one=fmpq(0),fmpq(1)
    first=lambda k:(k & -k).bit_length()
    for i,l in linear.items():
        positive(l,floor,cut,one)
        positive(l*s.Poly(n,n,z)+s.Rational(13*first(i),4)*den,floor,zero,cut)
    for (i,j),q in quadratic.items():
        positive(q,floor,cut,one)
        positive(q-s.Rational(7*first(i)*first(j),8)*den,floor,zero,cut)
    assert floor>=64
    print(json.dumps({"mode":"large rank","height":height,"floor":floor,
                      "cut":str(cut),"linear":len(linear),"quadratic":len(quadratic)}),flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode",choices=("big","finite","obstruction"),required=True)
    parser.add_argument("--height",type=int,default=3)
    parser.add_argument("--floor",type=int,default=64)
    parser.add_argument("--through",type=int)
    parser.add_argument("--start",type=int)
    parser.add_argument("--cut",default="1/30")
    parser.add_argument("--columns",action="store_true",
                        help="certify the column-subset cone in finite mode")
    args=parser.parse_args()
    if args.mode=="obstruction":
        obstruction()
    elif args.mode=="big":
        large(args.height,args.floor,fmpq(args.cut))
    else:
        start=args.start or args.height+2
        through=args.through or args.floor-1
        total=maximum=0
        for rank in range(start,through+1):
            leaves,depth=finite(rank,args.height,19,args.columns)
            total+=leaves
            maximum=max(maximum,depth)
            if rank==through or rank%10==0:
                print(json.dumps({"mode":"finite","height":args.height,
                                  "cone":"columns" if args.columns else "masks",
                                  "from":start,"through":rank,"leaves":total,
                                  "max_depth":maximum}),flush=True)


if __name__=="__main__":
    main()
