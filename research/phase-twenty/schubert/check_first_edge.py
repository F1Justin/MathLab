"""Certify an exact separating functional on the whole two-column first edge."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb, factorial, prod
import json

from flint import fmpq, fmpq_mat

ORDER = 12
FUNCTIONAL = Fraction(32, 375)
ERROR = Fraction(1, 10**6)
SCALE = 1 << 100


def compositions(total, count):
    if count == 1:
        yield (total,)
        return
    for first in range(total+1):
        for rest in compositions(total-first,count-1):
            yield (first,*rest)


def monomials(segment, exponent):
    if segment == "unit":
        return {(0,0): 1}
    if segment == "s":
        return {(exponent,0): 1}
    if segment == "1-s":
        return {(i,0): (-1)**i*comb(exponent,i) for i in range(exponent+1)}
    if segment == "1-t":
        return {(0,i): (-1)**i*comb(exponent,i) for i in range(exponent+1)}
    if segment == "t":
        return {(0,exponent): 1}
    if segment == "t-s":
        return {(i,exponent-i): (-1)**i*comb(exponent,i) for i in range(exponent+1)}
    raise ValueError(segment)


def sine_moments(segments, derivative, order=ORDER):
    """Coefficients in X,s,t of a cut product or its last-segment derivative."""
    result = defaultdict(Fraction)
    moments = [Fraction((-1)**k,factorial(k)*factorial(k+1)) for k in range(order+1)]
    for degree in range(order+1):
        for orders in compositions(degree,len(segments)):
            if derivative and orders[-1] == 0:
                continue
            powers = [2*k for k in orders]
            multiplier = prod(moments[k] for k in orders)
            if derivative:
                multiplier *= powers[-1]
                powers[-1] -= 1
            pieces = [monomials(segment,power) for segment,power in zip(segments,powers)]
            for terms in product(*(piece.items() for piece in pieces)):
                s = sum(exponents[0] for exponents,_ in terms)
                t = sum(exponents[1] for exponents,_ in terms)
                result[degree,s,t] += multiplier*prod(value for _,value in terms)
    return result


def kernel(groups):
    result = defaultdict(Fraction)
    for sign,segments in groups:
        for key,value in sine_moments(segments,True).items():
            result[key] -= sign*value
        for (degree,s,t),value in sine_moments(segments,False).items():
            result[degree+4,s,t] -= FUNCTIONAL*sign*value
    return {powers:value for powers,value in result.items() if value}


def integrated_rows():
    empty = (1,("unit",))
    at_s = (-1,("s","1-s"))
    at_t = (-1,("t","1-t"))
    two = (1,("s","t-s","1-t"))
    base = {(degree,): value for (degree,s,t),value in kernel((empty,)).items()}
    single = {}
    for (degree,s,t),value in kernel((empty,at_s)).items():
        assert s >= 1 and t == 0
        single[degree,s-1] = value/(s+1)
    pair = defaultdict(Fraction)
    for (degree,s,t),value in kernel((empty,at_s,at_t,two)).items():
        assert s >= 1
        pair[degree,s+t-1,s-1] += value/((t+1)*(s+1))
        pair[degree,s+t-1,s+t] -= value/((t+1)*(s+t+2))
    return (base,single,pair)


def check_truncation():
    first = ORDER+1
    radius = 4
    ratio = Fraction(radius**2,(2*first-1)*(2*first))
    value_tail = Fraction(radius**(2*first),factorial(2*first-1))
    derivative_tail = Fraction(radius**(2*first),factorial(2*first-2))
    assert 4*(derivative_tail+FUNCTIONAL*4**4*value_tail)/(1-ratio) < ERROR


def bernstein_matrix(degree, lo, hi):
    values = []
    for i in range(degree+1):
        for k in range(degree+1):
            value = sum(Fraction(comb(k,j)*comb(i,j),comb(degree,j))
                        *lo**(k-j)*(hi-lo)**j for j in range(min(i,k)+1))
            values.append(fmpq(value.numerator,value.denominator))
    return fmpq_mat(degree+1,degree+1,values)


def exact_bernstein(coefficients, domain, dimensions=None):
    if dimensions is None:
        dimensions = tuple(max(powers[axis] for powers in coefficients)+1 for axis in range(len(domain)))
    data = {powers:fmpq(coefficient.numerator,coefficient.denominator)
            for powers,coefficient in coefficients.items()}
    for axis,(lo,hi) in enumerate(domain):
        width = dimensions[axis]
        others = list(product(*(range(n) for i,n in enumerate(dimensions) if i!=axis)))
        coords = [[p[:axis]+(k,)+p[axis:] for p in others] for k in range(width)]
        mono = fmpq_mat(width,len(others),[data.get(p,0) for row in coords for p in row])
        table = bernstein_matrix(width-1,lo,hi)*mono
        data = {p:table[i,j] for i,row in enumerate(coords) for j,p in enumerate(row)}
    return dimensions,[data[powers] for powers in product(*(range(n) for n in dimensions))]


def round_down(coefficient):
    return int(coefficient.numerator)*SCALE//int(coefficient.denominator)


def bernstein(coefficients, domain):
    zero = (0,)*len(domain)
    coefficients[zero] = coefficients.get(zero,Fraction(0))-ERROR
    dimensions,values = exact_bernstein(coefficients,domain)
    return dimensions,[round_down(c) for c in values]


def bisect(data, dimensions, axis):
    stride = prod(dimensions[axis+1:])
    length = dimensions[axis]
    left,right = data.copy(),data.copy()
    for start in range(0,len(data),stride*length):
        for offset in range(stride):
            origin = start+offset
            chain = [data[origin+i*stride] for i in range(length)]
            for row in range(length):
                left[origin+row*stride] = chain[0]
                right[origin+(length-1-row)*stride] = chain[-1]
                chain = [(a+b)//2 for a,b in zip(chain,chain[1:])]
    return left,right


def certify_bounds(dimensions,table,initial_axis=0):
    todo = [(0,table)]
    leaves,deepest,margin = 0,0,None
    while todo:
        depth,values = todo.pop()
        lower = min(values)
        if lower > 0:
            leaves += 1
            deepest = max(deepest,depth)
            margin = lower if margin is None else min(margin,lower)
            continue
        if depth == 24:
            raise ArithmeticError(("unresolved Bernstein certificate", dimensions, lower))
        axis = (initial_axis+depth)%len(dimensions)
        left,right = bisect(values,dimensions,axis)
        todo.extend(((depth+1,left),(depth+1,right)))
    return {"degree":[n-1 for n in dimensions],"leaves":leaves,"depth":deepest,
            "directed_lower_bound":str(Fraction(margin,SCALE))}


def certify(polynomial):
    domain = [(1,4)]+[(0,1)]*(len(next(iter(polynomial)))-1)
    return certify_bounds(*bernstein(polynomial,domain))


def main():
    check_truncation()
    for name,polynomial in zip(("empty","one-cut","two-cut"),integrated_rows(),strict=True):
        print(json.dumps({"group":name,**certify(polynomial)}),flush=True)


if __name__ == "__main__":
    main()
