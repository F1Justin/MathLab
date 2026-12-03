"""Check the three common normalizations against the distinguished-block recurrence."""
from fractions import Fraction as F
from math import comb, factorial, prod
import json


def rows(j, stop):
    counts=[[1]]
    for n in range(1,stop+1):
        row=[0]*(1+n//j)
        for size in range(1,n+1):
            multiplier = comb(n-1,size-1)
            for k,v in enumerate(counts[n-size]):
                row[k+(size>=j)] += multiplier*v
        counts.append(row)
    return counts


def evaluate(row,x):
    return sum(c*x**i for i,c in enumerate(row))


def convolution(a,b,cap):
    return [sum(a[s]*b[k-s] for s in range(k+1)) for k in range(cap+1)]


def coefficient_tables(j, max_k, cap):
    # egf for sets of short blocks, by the block containing label one.
    e=[F(1)]
    for n in range(1,cap+1):
        e.append(sum(F(e[n-size],n*factorial(size-1))
                     for size in range(1,min(n,j-1)+1)))
    tail=[F(factorial(j),factorial(j+i)) for i in range(cap+1)]
    tables=[e]
    for _ in range(max_k):
        tables.append(convolution(tables[-1],tail,cap))
    return tables


def run():
    comparisons=normalizations=0
    for j in (4,5,9):
        r=j-1
        M=3
        cap=j*(M+2)
        counts=rows(j,cap)
        tables=coefficient_tables(j,M+1,cap)
        for b in range(j):
            n=j*M+b+r
            for u in (F(2,3), F(7,5)):
                w=F(j+1,M)*u
                t=-factorial(j)*M/w**j
                ds=[]
                gs=[]
                for index in (n,n-r,n-2*r):
                    m,s=divmod(index,j)
                    D=F(factorial(index)*(-M)**m,factorial(m)*w**index)
                    G=sum((-1)**l*F(prod(range(m-l+1,m+1)),M**l) *
                          w**(s+j*l)*tables[m-l][s+j*l] for l in range(m+1))
                    if D*G != evaluate(counts[index],t):
                        raise ArithmeticError((j,b,index,"scaled row"))
                    ds.append(D)
                    gs.append(G)
                    comparisons+=1
                sign=1 if b==r else -1
                e=F(sign*(j+1)**r,M**r*prod(range(n-2*r+1,n-r+1)))
                if ds[2]/ds[1] != e*u**r:
                    raise ArithmeticError("factorial ratio")
                d=F(3,2)
                anchor=evaluate(counts[n-r],t)-d*(1-t)*evaluate(counts[n-2*r],t)
                L=F(factorial(j),(j+1)**j)
                if anchor/ds[1]!=gs[1]-d*e*(u**r+L*M**(j+1)/u)*gs[2]:
                    raise ArithmeticError("anchor")
                expected_sign=-1 if b in (0,r) else 1
                if expected_sign*ds[0]*ds[2]<=0:
                    raise ArithmeticError("row prefactor signs")
                normalizations+=1
    return {"j":[4,5,9], "M":3,"exact_scaled_row_checks":comparisons,
            "exact_anchor_and_prefactor_checks":normalizations}


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
