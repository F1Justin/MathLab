"""Prove ordered-row root counts in fixed degree strips."""

import argparse
from fractions import Fraction as Q
from itertools import product
import json
from math import comb, factorial, prod
from pathlib import Path
import sys

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx
import numpy as np

phase = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(phase / "schubert"))
sys.path.insert(0,str(phase.parents[0] / "phase-ten/ordered"))
from check_first_edge import bernstein_matrix, bisect
from check_small_ordered_quartics import check_row, ordered_rows

ORDER = 7
SCALE = 1 << 120
PROBE_DENOMINATOR = 10**7
RHO = sum(Q(2,(2*i+1)*3**(2*i+1)) for i in range(54))
RHO_ERROR = Q(1,3**109)
CENTRE = (1+RHO)/2
CENTRE_UPPER = Q(17,20)
POLE_ERROR = Q(10,3)
TARGETS = {11:(48,1400),12:(48,2400),13:(65,4000)}


def scalar(a):
    return fmpq(a.numerator,a.denominator)


def elementary(k):
    coefficients = [1]
    for j in range(1,k+1):
        updated = [0]*(len(coefficients)+1)
        for i,value in enumerate(coefficients):
            updated[i] += j*value
            updated[i+1] += value
        coefficients = updated
    return coefficients


def partitions(value, smallest=1):
    if value == 0:
        yield ()
        return
    for first in range(smallest,value+1):
        for rest in partitions(value-first,first):
            yield first,*rest


def mark_weights(k,v,factors,denominator):
    values = [denominator]
    for shift in range(1,ORDER+1):
        polynomial = v*0
        for parts in partitions(shift):
            if len(parts)>k:
                continue
            repeated = {a:parts.count(a) for a in set(parts)}
            ways = factorial(k)//factorial(k-len(parts))
            ways //= prod(map(factorial,repeated.values()))
            term = scalar(ways*RHO**shift)*v**shift
            for a,factor in enumerate(factors,1):
                count = sum(b>=a for b in parts)
                term *= factor**(ORDER//a-count)
            polynomial += term
        values.append(polynomial)
    return values


def pole(k,offset,v,shift):
    terms = elementary(k)
    base = offset*0+1
    out = base*0
    for ell,coefficient in enumerate(terms):
        if ell:
            base *= offset+(ell-shift)*v
        out += scalar(Q(coefficient)*RHO**(k-ell))*v**(k-ell)*base
    return out


def coefficient_polynomials(degree, cutoff):
    context = fmpq_mpoly_ctx.get(("f","s"))
    f,s = context.gens()
    v = scalar(Q(1,cutoff))*s
    factors = [1+a*v for a in range(1,ORDER+1)]
    denominator = v*0+1
    for a,factor in enumerate(factors,1):
        denominator *= factor**(ORDER//a)
    assert Q(69,100)<RHO<RHO+RHO_ERROR<Q(7,10)
    assert 10**22*RHO_ERROR<Q(1,10**27)
    assert POLE_ERROR*Q(7,62)**(cutoff-ORDER+1)<Q(1,10**35)
    assert (1-Q(7,10*cutoff))**degree>Q(1,2)
    assert Q(7,10*cutoff)*Q(degree+ORDER+1,ORDER+2)<Q(1,2)
    assert 60*(2*degree+2)**degree<10**22
    all_rows = []
    for k in range(degree+1):
        offset = degree-k+f
        weights = mark_weights(k,v,factors,denominator)
        middle = sum((w*pole(k,offset,v,r) for r,w in enumerate(weights)),v*0)
        z = offset+scalar(CENTRE_UPPER*(k+1))*v
        tail = 2*Q(251,250)*comb(k+ORDER,ORDER+1)*Q(7,10)**(ORDER+1) if k else Q(0)
        error = scalar(Q(1,10**27))+scalar(tail)*(v**(ORDER+1))*z**k
        if k<degree:
            assert factorial(k)*Q(7,5)**(k+1) < Q(cutoff)**k or k == 0
            error += scalar(Q(2,10**35))*z**k
        else:
            special = (CENTRE_UPPER*(k+1))**k
            assert factorial(k)*Q(7,5)**(k+1)<special
            assert (ORDER-1+Q(7,20)*(k+1))**k<=special
            assert POLE_ERROR*Q(7,62)**2*(1+CENTRE_UPPER*(k+1))**k<special
            error += scalar(2*special)*v**k
        error *= denominator
        all_rows.append((middle,error))
    return all_rows


def tensor(polynomial, shape, matrices):
    nf,ns = shape
    dense = fmpq_mat(nf,ns,[polynomial.get((i,j),0) for i in range(nf) for j in range(ns)])
    bernstein = matrices[0]*dense*matrices[1].transpose()
    return [int(x.numerator)*SCALE//int(x.denominator) for x in bernstein.entries()]


def charts(coefficients, degree, extreme):
    polys = []
    for middle,error in coefficients:
        polys.append(((middle-error).to_dict(),(-middle-error).to_dict()))
    shape = tuple(int(max(p[axis] for pair in polys for poly in pair for p in poly))+1
                  for axis in range(2))
    matrices = tuple(bernstein_matrix(n-1,0,1) for n in shape)
    initial = [tensor(poly,shape,matrices) for pair in polys for poly in pair]
    y_grid = np.geomspace(0.05,extreme-0.001,4900)
    powers = np.array([y_grid**k/factorial(k) for k in range(degree+1)]).T
    sign = np.array([(-1)**k for k in range(degree+1)])
    fact = [factorial(degree)//factorial(k) for k in range(degree+1)]
    denominators = [PROBE_DENOMINATOR**(degree-k) for k in range(degree+1)]
    numerical = [({p:float(c) for p,c in m.to_dict().items()},
                  {p:float(c) for p,c in e.to_dict().items()}) for m,e in coefficients]

    def propose(f,s):
        fp = [f**i for i in range(shape[0])]
        sp = [s**i for i in range(shape[1])]
        mids,err = np.array([[sum(co*fp[i]*sp[j] for (i,j),co in poly.items())
                               for poly in pair] for pair in numerical]).T
        val = powers@(mids*sign)
        cost = powers@err
        scale = powers@np.abs(mids)
        next_index = 0
        probes = []
        for i in range(1,degree-1):
            values = ((-1)**i*val-cost)/scale
            passed = np.flatnonzero(values[next_index:]>0)
            if not len(passed):
                break
            start = next_index+int(passed[0])
            stopped = np.flatnonzero(values[start:]<=0)
            stop = start+int(stopped[0]) if len(stopped) else len(y_grid)
            chosen = start+int(np.argmax(values[start:stop]))
            probes.append(round(float(y_grid[chosen])*PROBE_DENOMINATOR))
            next_index = stop
        return probes

    corners = [0,shape[1]-1,(shape[0]-1)*shape[1],prod(shape)-1]
    indices = corners + [i for i in range(prod(shape)) if i not in corners]

    def pass_probe(probe,index,table):
        factors = [p*q*probe**k for k,(p,q) in enumerate(zip(fact,denominators))]
        summands = [(factor,table[2*k+(k+index)%2]) for k,factor in enumerate(factors)]
        return all(sum(w*array[j] for w,array in summands)>0 for j in indices)

    stack = [(0,0.,1.,0.,1.,initial)]
    leaves,max_depth,greatest = 0,0,0
    accepted = []
    while stack:
        depth,f0,f1,s0,s1,table = stack.pop()
        probes = propose((f0+f1)/2,(s0+s1)/2)
        if len(probes)==degree-2 and all(pass_probe(x,i,table) for i,x in enumerate(probes,1)):
            assert probes==sorted(set(probes)) and probes[-1]<extreme*PROBE_DENOMINATOR
            leaves += 1
            max_depth = max(max_depth,depth)
            greatest = max(greatest,probes[-1])
            accepted.append({"f":[f0,f1],"Jv":[s0,s1],"probe_numerators":probes})
            if leaves%256==0:
                print("ANALYTIC_PROGRESS",degree,leaves,max_depth,flush=True)
            continue
        if depth==27:
            raise ArithmeticError(("unresolved probe cell",degree,f0,f1,s0,s1,probes))
        axis = int(depth%3==2)
        halves = [bisect(row,shape,axis) for row in table]
        left,right = map(list,zip(*halves))
        if axis==0:
            midpoint = (f0+f1)/2
            stack.extend(((depth+1,midpoint,f1,s0,s1,right),
                          (depth+1,f0,midpoint,s0,s1,left)))
        else:
            midpoint = (s0+s1)/2
            stack.extend(((depth+1,f0,f1,midpoint,s1,right),
                          (depth+1,f0,f1,s0,midpoint,left)))
    print(json.dumps({"degree":degree,"analytic_boxes":leaves,"depth":max_depth,
                      "largest_fixed_probe":greatest/PROBE_DENOMINATOR,"basis_shape":shape,
                      "probe_denominator":PROBE_DENOMINATOR,"boxes":accepted}),flush=True)


def extremes(degree,cutoff,probe):
    lower,upper = Q(7,8),Q(6,5)
    q = Q(7,10*cutoff)
    assert Q(251,250)*(1-q)**(-degree)<upper
    for k in range(1,degree):
        contents = elementary(k)
        shifted = [Q(0)]*(k+1)
        rising = [Q(1)]
        for ell in range(k+1):
            if ell:
                offset = ell-CENTRE*(k+1)
                rising = [offset*v+w for v,w in zip(rising+[Q(0)],[Q(0)]+rising)]
            for i,value in enumerate(rising):
                shifted[i] += contents[ell]*RHO**(k-ell)*value
        assert shifted[k]==1 and shifted[k-1]==0
        smallest = cutoff+CENTRE*(k+1)
        debit = sum(abs(shifted[k-i])/smallest**i for i in range(2,k+1))
        centering = k*(CENTRE_UPPER-CENTRE)*(k+1)/cutoff
        assert 1-debit-centering-Q(1,10**35)>lower
    delta = 1-CENTRE_UPPER/cutoff
    penultimate = 2+CENTRE_UPPER*degree/cutoff
    ratio = (Q(degree-1,degree)*(upper/lower)**2
             *(1+1/penultimate)**(degree-2)*(1-delta/penultimate)**degree)
    assert degree*delta>degree-2
    assert ratio<Q(2,9)
    top = 1+CENTRE_UPPER*(degree+1)/cutoff
    far = Q(2*degree,3)*lower/upper*(1+delta/top)**(degree-1)/top
    assert far>probe
    k0 = degree-3
    leading = lower*Q(3)**k0/factorial(k0)
    tail = sum(upper*(degree-k+1+CENTRE_UPPER*(k+1)/cutoff)**k
               /(factorial(k)*probe**(k0-k)) for k in range(k0-1,-1,-2))
    assert leading>tail
    print(json.dumps({"degree":degree,"cutoff":cutoff,"exterior_start":probe,
                      "extreme_probe_lower_bound":float(far),"ratio_upper_bound":float(ratio)}),flush=True)


def finite(degree,start,cutoff):
    total = 0
    for j in range(start,cutoff):
        rows = ordered_rows(j,degree)
        for n in range(j*degree,j*(degree+1)):
            assert len(rows[n])==degree+1 and check_row(rows[n])==degree, (n,j)
            total += 1
        if (j+1)%16==0:
            print("FINITE_THROUGH_CUTOFF",degree,j,"rows",total,flush=True)
    assert total==(start+cutoff-1)*(cutoff-start)//2
    print(json.dumps({"degree":degree,"finite_rows":total,"first_cutoff":start,
                      "last_cutoff":cutoff-1,
                      "maximum_finite_rank":(degree+1)*(cutoff-1)-1}),flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("degree",type=int,choices=TARGETS)
    parser.add_argument("--finite",action="store_true")
    parser.add_argument("--finite-start",type=int,default=5)
    args = parser.parse_args()
    cutoff,probe = TARGETS[args.degree]
    if not 5<=args.finite_start<cutoff:
        parser.error("--finite-start must lie in the finite complement")
    extremes(args.degree,cutoff,probe)
    charts(coefficient_polynomials(args.degree,cutoff),args.degree,probe)
    if args.finite:
        finite(args.degree,args.finite_start,cutoff)


if __name__=="__main__":
    main()
