"""Extend the two-column edge separation to the second Bessel lobe."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement
from math import factorial, prod
import argparse
import json

import numpy as np
from numpy.polynomial.legendre import leggauss

from check_first_edge import SCALE, bisect, certify_bounds, exact_bernstein, round_down, sine_moments

DIRECTION_SCALE = 100_000
ERROR = Fraction(1,10**7)
GROUPS = (
    ((1,("unit",)),),
    ((1,("unit",)),(-1,("s","1-s"))),
    ((1,("unit",)),(-1,("s","1-s")),(-1,("t","1-t")),(1,("s","t-s","1-t"))),
)


def as_group_polynomial(group, derivative, order):
    result = defaultdict(Fraction)
    for sign,segments in GROUPS[group]:
        for key,value in sine_moments(segments,derivative,order).items():
            result[key] += sign*value
    integrated = defaultdict(Fraction)
    for (degree,s,t),value in result.items():
        if not value:
            continue
        if group == 0:
            assert s==t==0
            integrated[degree,] = value
        elif group == 1:
            assert s>=1 and t==0
            integrated[degree,s-1] = value/(s+1)
        else:
            assert s>=1
            integrated[degree,s+t-1,s-1] += value/((t+1)*(s+1))
            integrated[degree,s+t-1,s+t] -= value/((t+1)*(s+t+2))
    return {key:value for key,value in integrated.items() if value}


def directions(radius, tiles, order):
    grid, weights = leggauss(16)
    grid,weights = (grid+1)/2,weights/2
    heights = (.002,.015,.03,.07,.13,.23,.35,.475,.6,.725,.85,.94,.98,1.)
    series = np.array([(-1)**k/(factorial(k)*factorial(k+1)) for k in range(order+1)])
    derivative = np.arange(1,order+1)*series[1:]

    def at(X,x):
        return np.polynomial.polynomial.polyval(X*x*x,series)

    def diff(X,x):
        return 2*X*x*np.polynomial.polynomial.polyval(X*x*x,derivative)

    result = []
    for X in np.linspace(4,radius**2/4,tiles+1):
        a,d = at(X,1),diff(X,1)
        angles = [np.arctan2(d,a)]
        for h in heights:
            i = grid*h
            before = at(X,i)
            values = a - before*at(X,1-i)
            changes = d - before*diff(X,1-i)
            angles.append(np.arctan2(changes@weights,values@weights))
        for h,k in combinations_with_replacement(heights,2):
            i = (grid*h)[:,None]
            j = i+(k-i)*grid[None,:]
            first = at(X,i)
            cut = first*at(X,j-i)-at(X,j)
            weight = (k-i)*weights[:,None]*weights[None,:]
            a_pair = a-first*at(X,1-i)+cut*at(X,1-j)
            d_pair = d-first*diff(X,1-i)+cut*diff(X,1-j)
            angles.append(np.arctan2(np.sum(d_pair*weight),np.sum(a_pair*weight)))
        s = np.sort(angles)
        gaps = np.diff(np.r_[s,s[0]+2*np.pi])
        i = int(np.argmax(gaps))
        centre = s[i]+np.pi+gaps[i]/2
        result.append((round(np.cos(centre)*DIRECTION_SCALE),round(np.sin(centre)*DIRECTION_SCALE)))
    return result


def tiles_for(bounds, dimensions, count):
    if count == 1:
        yield bounds
        return
    halves = [bisect(table,dimensions,0) for table in bounds]
    lo,hi = zip(*halves)
    yield from tiles_for(lo,dimensions,count//2)
    yield from tiles_for(hi,dimensions,count//2)


def weighted_lower(bounds, dimensions, left, right):
    width = dimensions[0]
    stride = prod(dimensions[1:])
    terms = []
    for endpoint,vec in enumerate((left,right)):
        for component,factor in enumerate(vec):
            if factor:
                terms.append((endpoint,abs(factor),bounds[2*component+int(factor<0)]))
    values = []
    debit = (SCALE+10**7-1)//10**7
    for i in range(width+1):
        line = []
        for j in range(stride):
            total = 0
            for endpoint,multiple,table in terms:
                # Product of a degree-(width-1) Bernstein coefficient and
                # the corresponding linear Bernstein endpoint coefficient.
                m = i if endpoint else width-i
                if m:
                    index = (i-endpoint)*stride+j
                    total += multiple*m*table[index]
            line.append(total//(width*DIRECTION_SCALE)-debit)
        values.extend(line)
    return (width+1,*dimensions[1:]),values


def check(radius, tiles, order):
    first = order+1
    ratio = Fraction(radius**2,(2*first-1)*(2*first))
    tail = 4*Fraction(radius**(2*first))*(Fraction(1,factorial(2*first-2))
             +Fraction(1,factorial(2*first-1)))/(1-ratio)
    assert tail<ERROR
    proposals = directions(radius,tiles,order)
    assert all(max(map(abs,node))<=DIRECTION_SCALE for node in proposals)
    for group in range(3):
        basis = [as_group_polynomial(group,j,order) for j in (False,True)]
        domain = [(4,Fraction(radius*radius,4))]+[(0,1)]*group
        dimensions = tuple(max(p[axis] for polynomial in basis for p in polynomial)+1
                           for axis in range(group+1))
        bounds = []
        for polynomial in basis:
            _,table = exact_bernstein(polynomial,domain,dimensions)
            bounds.extend(([round_down(x) for x in table],[round_down(-x) for x in table]))
        leaves,depth,margin = 0,0,None
        for index,tile in enumerate(tiles_for(bounds,dimensions,tiles)):
            dim,lower = weighted_lower(tile,dimensions,proposals[index],proposals[index+1])
            try:
                cert = certify_bounds(dim,lower)
            except ArithmeticError as error:
                raise ArithmeticError(("tile",group,index,proposals[index:index+2],error)) from error
            leaves += cert["leaves"]
            depth = max(depth,cert["depth"])
            margin = min(Fraction(cert["directed_lower_bound"]),margin) if margin is not None else Fraction(cert["directed_lower_bound"])
        print(json.dumps({"group":group,"radius":radius,"Taylor_order":order,
                          "tiles":tiles,"leaves":leaves,"depth":depth,
                          "directed_lower_bound":str(margin)}),flush=True)
    print(json.dumps({"directions":proposals,"direction_denominator":DIRECTION_SCALE}),flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius",type=int,default=8)
    parser.add_argument("--tiles",type=int,default=32)
    parser.add_argument("--order",type=int,default=20)
    args = parser.parse_args()
    assert args.radius>4 and args.tiles>0 and args.tiles&(args.tiles-1)==0
    check(args.radius,args.tiles,args.order)
