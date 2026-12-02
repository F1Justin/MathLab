"""Directed rectangular enclosures of both Bessel triangle primitives.

Integrate cellwise lower bounds, retaining one row of integer prefix sums.
The first empty row integrates e0/s against s to preserve the strict edge.
"""
import argparse
import json
from pathlib import Path
import sys

NINE=Path(__file__).resolve().parents[2]/'phase-nine'
sys.path.insert(0,str(NINE))
from compute_guard import require_worker

SCALE=1<<20
LIMIT=1<<60


def certify(index,mesh,coercivity_bits=None):
    import numpy as np
    from flint import arb,ctx
    from check_full_second import bessel_value,root
    ctx.prec=96
    c=root(index)
    den=2*c.bessel_j(0)/c
    if den.contains(0):
        raise ArithmeticError('node derivative')
    h=arb(1)/mesh
    n=int((c*mesh).upper().ceil().unique_fmpz())
    def endpoints(v):
        lo=int((v*SCALE).lower().floor().unique_fmpz())
        hi=int((v*SCALE).upper().ceil().unique_fmpz())
        if max(abs(lo),abs(hi))>=LIMIT:
            raise OverflowError('input enclosure')
        return lo,hi
    def maxabs(a):
        return max(abs(int(np.min(a))),abs(int(np.max(a))))
    def size(a):
        return max(maxabs(a[0]),maxabs(a[1]))
    def plus(a,b):
        if size(a)+size(b)>=LIMIT:
            raise OverflowError('addition')
        return a[0]+b[0],a[1]+b[1]
    def minus(a,b):
        return plus(a,(-b[1],-b[0]))
    def product(a,b):
        if size(a)*size(b)>=LIMIT:
            raise OverflowError('product')
        products=[a[i]*b[j] for i in range(2) for j in range(2)]
        return (np.minimum.reduce(products)//SCALE,-((-np.maximum.reduce(products))//SCALE))
    def tab(f):
        a=np.array([endpoints(f(i)) for i in range(n)],dtype=np.int64)
        return a[:,0],a[:,1]
    def take(a,s):
        return a[0][s],a[1][s]
    def cell(i):
        return (i*h).union((i+1)*h)
    g=tab(lambda i:bessel_value(cell(i)))
    dg=tab(lambda i:bessel_value(cell(i),1))
    q=tab(lambda i:-bessel_value(c-cell(i))/den)
    diff=tab(lambda i:bessel_value(((i-1)*h).union((i+1)*h)))
    # For the entire first s-cell, q(s)/s is a mean of q' and
    # (g(t)-g(t-s))/s is a mean of g'.
    dq0=endpoints(bessel_value(c-cell(0),1)/den)
    dwide=tab(lambda i:bessel_value(((i-1)*h).union((i+1)*h),1))
    lost=(0,endpoints(h/8)[1])
    one=(SCALE,SCALE)
    first_empty=plus(product(take(g,0),dq0),product(q,plus(dwide,product(lost,diff))))[0]
    first_decorated=plus(plus(one,product(take(dg,0),take(q,0))),
                        product(q,minus(dg,product(take(dg,0),diff))))[0]
    debit = 0 if coercivity_bits is None else SCALE >> coercivity_bits
    def subtract_debit(values, amount):
        if amount == 0:
            return values
        if maxabs(values) + amount >= LIMIT:
            raise OverflowError('integrand margin debit')
        return values - amount
    # The existing first empty row encloses e0/s. The debit on e0 itself
    # is eta*s on [0,1], and the decorated debit is eta everywhere.
    first_empty = subtract_debit(first_empty, debit)
    first_decorated = subtract_debit(first_decorated, debit)
    def prefix(values):
        if not len(values):
            return np.zeros(1,dtype=np.int64)
        if maxabs(values)*len(values)>=LIMIT:
            raise OverflowError('prefix sum')
        return np.concatenate((np.zeros(1,dtype=np.int64),np.cumsum(values,dtype=np.int64)))
    def first(values,weighted):
        if values[0]<=0:
            raise ArithmeticError(f'node {index} first diagonal')
        suffix=prefix(values[1:])[:-1]+np.minimum(0,values[1:])
        if np.any(suffix<0):
            raise ArithmeticError(f'node {index} first row lower sum at {np.flatnonzero(suffix<0)[0]+1}, weighted {weighted}')
        # Units 6*mesh*SCALE/h². At the first row the empty integral
        # has density s, giving factors 1 and 3 after integrating.
        if int(maxabs(values))*6*mesh*n>=LIMIT:
            raise OverflowError('first integral')
        if weighted:
            return values[0]+3*prefix(values[1:])
        return mesh*(3*values[0]+6*prefix(values[1:]))
    curs=[first(first_empty,True),first(first_decorated,False)]
    minimum=[None,None]
    for i in range(1,n):
        tail=slice(i,None)
        deltas=take(diff,slice(0,n-i))
        for k,f in enumerate((g,dg)):
            fi=take(f,i)
            anchor=product(fi,take(q,i))
            if k:
                anchor=plus(one,anchor)
            row=plus(anchor,product(take(q,tail),minus(take(f,tail),product(fi,deltas))))[0]
            if k==0 and 2*(i+1)<=mesh:
                # Difference quotient at a short first cut. Taylor's integral
                # remainder uses |g''|<=1/4 from the semicircle second moment.
                sbox=endpoints(cell(i))
                zero_to_s=arb(0).union((i+1)*h)
                slope=endpoints(bessel_value(c-zero_to_s,1)/den)
                err=endpoints((i+1)*h/8)[1]
                quot=plus(take(dg,tail),(-err,err))
                diffquot=plus(quot,product((0,err),deltas))
                firstterm=product(take(g,i),slope)
                improved=product(sbox,plus(firstterm,product(take(q,tail),diffquot)))[0]
                row=np.maximum(row,improved)
            if debit:
                if k:
                    row = subtract_debit(row, debit)
                elif i < mesh:
                    row = subtract_debit(row, (debit*(i+1) + mesh-1)//mesh)
            if int(maxabs(row))*6*mesh*n>=LIMIT:
                raise OverflowError('cell integration')
            incr=mesh*(3*row[0]+6*prefix(row[1:]))
            cur=curs[k]
            if maxabs(cur)+maxabs(incr)>=LIMIT:
                raise OverflowError('triangle integration')
            after=cur[1:]+incr
            diagonal=3*mesh*int(row[0])
            rect=4*min(int(cur[1:].min()),int(after.min()))+min(0,diagonal)
            edge=4*min(int(cur[0]),int(after[0]))
            if diagonal>0 and int(cur[1]-cur[0])<0:
                edge-=diagonal
            margin=min(rect,edge)
            if margin<=0:
                raise ArithmeticError(f'node {index}, mesh {mesh}, row {i}, group {k}, margin {margin}, vertex minima {i+int(cur.argmin())} and {i+1+int(after.argmin())}')
            if minimum[k] is None or margin<minimum[k]:
                minimum[k]=margin
            curs[k]=after
    result=dict(index=index,panels=n,panels_per_unit=mesh,fixed_point_denominator=SCALE,
                minimum_vertex_slack=minimum)
    if coercivity_bits is not None:
        result['integrand_margin_denominator'] = 1 << coercivity_bits
    return result


if __name__=='__main__':
    require_worker()
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--first',type=int,required=True)
    parser.add_argument('--last',type=int,required=True)
    parser.add_argument('--mesh',type=int,required=True)
    parser.add_argument('--max-mesh',type=int)
    parser.add_argument('--coercivity-bits',type=int)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    cap=args.max_mesh or args.mesh
    if not 1<=args.first<=args.last<=509 or not 8<=args.mesh<=cap<=512:
        parser.error('Use valid node and mesh bounds')
    if args.coercivity_bits is not None and not 0 <= args.coercivity_bits <= 20:
        parser.error('The dyadic integrand margin needs 0..20 bits')
    results=[]
    for i in range(args.first,args.last+1):
        mesh=args.mesh
        while True:
            try:
                result=certify(i,mesh,args.coercivity_bits)
                break
            except OverflowError:
                raise
            except ArithmeticError:
                if mesh==cap:
                    raise
                mesh=min(2*mesh,cap)
        results.append(result)
        print(json.dumps(result),flush=True)
        if args.output:
            args.output.write_text(json.dumps(results,indent=2)+'\n')
