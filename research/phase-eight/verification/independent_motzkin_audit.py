#!/usr/bin/env python3
"""Independent exact audit of the four Schubert group identities.

Unlike the symbolic certificate generator, construct each constrained Motzkin
excursion polynomial by dynamic programming. Compare in Q[x]/(A_n).
Requires python-flint; the main proof verifier itself is standard-library only.
"""
import importlib.util
import json
from math import prod
from pathlib import Path
from flint import fmpq, fmpq_poly

HERE=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('cert',HERE/'schubert'/'verify_fixed_heights.py')
cert=importlib.util.module_from_spec(spec);spec.loader.exec_module(cert)
x=fmpq_poly([0,1]);y=(x*x-1)/4
zero=fmpq_poly([])
one=fmpq_poly([1])

def excursion(n,mask):
    dp=[one]+[zero]*n
    for time in range(1,n+1):
        out=[zero]*(n+1)
        for h in range(n+1):
            out[h]=out[h]+x*dp[h]
            if h<n:out[h+1]=out[h+1]+y*dp[h]
            if h:out[h-1]=out[h-1]+dp[h]
        if time in mask:out[0]=zero
        dp=out
    return dp[0]

def q_poly(q,n):
    result=zero
    for (i,j),v in q.items():
        result=result+(x**(2*j))*(fmpq(v.numerator,v.denominator)*n**i)
    return result

checks=0
for n in range(5,25):
    A=excursion(n,frozenset());previous=excursion(n-1,frozenset())
    # independent Jacobi identity, versus recurrence in certificate generator
    expected=cert.jacobi_squared(n)
    jp=fmpq_poly([0]*(n+1))
    for i,v in enumerate(expected):jp[2*i+n%2]=fmpq(v.numerator,v.denominator)
    assert A==jp
    sums=[zero]*4
    for H in range(1,min(17,n-1)+1):
        sums[0]=sums[0]+excursion(n,{H})
        if H>1:sums[1]=sums[1]+excursion(n,{1,H})
        if H>1:sums[2]=sums[2]+excursion(n,{1,H})
        if H>2:sums[2]=sums[2]+excursion(n,{2,H})
        if H>2:sums[3]=sums[3]+excursion(n,{1,2,H})
        if H<4:continue
        D=prod(n-i for i in range(1,H))
        for group,(G,q) in enumerate(zip(sums,cert.all_numerators(H))):
            assert (D*G+x*previous*q_poly(q,n))%A==0,(n,H,group)
            checks+=1
print(json.dumps({'method':'exact constrained Motzkin DP; quotient-ring equality',
                  'ranks':[5,24],'heights':[4,17],'group_identity_checks':checks,
                  'status':'passed'},sort_keys=True))
