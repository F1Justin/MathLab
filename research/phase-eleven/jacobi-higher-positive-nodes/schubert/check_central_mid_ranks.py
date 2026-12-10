"""Directed bounds for the central Jacobi signs from rank 513."""

from argparse import ArgumentParser
from fractions import Fraction as F
from math import comb, isqrt

from check_central_prefix_legendre import product
from check_central_transfer_by_height import add, small_free_first_bounds

SCALE = 10**12
FLOOR = 513
ROW_LIMIT = 28


def ceil(num, den):
    return -(-num//den)


def upper(value):
    return ceil(value.numerator*SCALE,value.denominator)


def lower(value):
    return value.numerator*SCALE//value.denominator


def check_constants():
    n = FLOOR
    u = F(433,500)
    assert u*u < F(3,4)
    for short,entry,backward_step,width in ((False,F(71,10),22,F(61,2)),
                                            (True,F(17,5),F(36,5),F(56,5))):
        if short:
            a,b,c = (F(n-i,n) for i in (27,25,23))
            last = F(n,2)+14
            state_limit,reverse_limit = F(3,500),14
        else:
            a,b,c = (F(2,3)+F(i,n) for i in (-3,-1,1))
            last = F(2*n,3)+2
            state_limit,reverse_limit = F(1,50),36
        q_max = 3/(a*b*n*n)
        assert 3/(a*b*(1-q_max)**2) < entry
        assert 6/(a*b*c*(1-q_max)) < backward_step
        assert entry/u+backward_step*(1+F(3,2*n)) < width
        assert width*last/(2*n*n) < state_limit
        assert width/(u*(1-state_limit)) < reverse_limit
    assert F(2*n,n-26)**3 < F(31,10)**2
    assert F(3*n,n-3)**3 < F(27,5)**2
    assert 36*F(27,5) < 195 and 23**2 > n
    region_error = F(195*(33*23+29),n*n)
    assert 3*(F(27,5)*F(304,15)+region_error) < 331
    assert 3*(F(27,5)*F(387,5)+F(11,4)*region_error) < 1259
    assert F(283,100)**2 > 8 and F(46,25)**2 > F(27,8)
    assert F(566,25)**2 < n and 17**2 > F(n,2)
    assert 14*F(283,100)*F(108,25) < 172
    assert 4-F(24,n)-(2+F(108,5)/F(566,25)+F(172*17,n*n)) > F(49,50)
    assert F(11,2)+13*(F(283,100)-1)+14*14*F(283,100)*17/(n*n) < 31
    for cap,s in ((F(283,100),31),(F(46,25),19)):
        shift = F(78,n)
        error = 14*F(11,4)*cap*(F(108,25)*17+F(38,5))/(n*n)
        assert F(37,3)*cap-F(29,6)+shift+error < s
    assert F(1,2)-F(3,4*(n-1)) > F(49,100)


def bernstein_range(coefficients):
    degree = len(coefficients)-1
    base = tuple(sum(coefficients[j]*F(comb(i,j),4**j*comb(degree,j)) for j in range(i+1))
                 for i in range(degree+1))
    intervals = [base]
    for _ in range(4):
        split = []
        for coefficients in intervals:
            row = coefficients
            left,right = [row[0]],[row[-1]]
            while len(row) > 1:
                row = tuple((a+b)/2 for a,b in zip(row,row[1:]))
                left.append(row[0])
                right.append(row[-1])
            split.extend((tuple(left),tuple(reversed(right))))
        intervals = split
    return min(map(min,intervals)),max(map(max,intervals))


def abs_bound(coefficients):
    low,high = bernstein_range(coefficients)
    return upper(max(-low,high))


def row_bounds():
    one,zero,r = [F(1)],[F(0)],[F(0),F(1)]
    b,y = [F(-1,4),F(0),F(5,4)],[F(-1,4),F(0),F(1,4)]
    u2 = [F(1),F(0),F(-1)]
    jacobi,reverse = [one,r],[zero,one]
    groups = [[(0,0)] for _ in range(4)]
    empty_free = [0]
    empty = zero
    for j in range(1,ROW_LIMIT+1):
        if j >= 2:
            a = add(product([F(0),F(2*j+1)],jacobi[-1]),jacobi[-2],-(j-1))
            jacobi.append([v/(j+2) for v in a])
            reverse.append(add(product([F(0),F(2)],reverse[-1]),reverse[-2],-1))
        masks = [jacobi[j],zero,zero,zero]
        if j >= 2:
            first = add(jacobi[j],product(r,jacobi[j-1]),-1)
            masks[1] = masks[2] = first
            if j >= 3:
                second = add(jacobi[j],product(b,jacobi[j-2]),-1)
                masks[2] = add(first,second)
                masks[3] = add(first,product(y,jacobi[j-2]),-1)
        for g,mask in enumerate(masks):
            parity = j%2
            assert not any(mask[1-parity::2])
            amplitude = abs_bound(mask[parity::2] or zero)
            if parity:
                amplitude = ceil(amplitude,2)
            divided = product(mask,reverse[j])
            assert not any(divided[::2])
            sine = abs_bound(divided[1::2] or zero)
            charge = ceil(8*amplitude,3)+ceil(19*sine,5)
            a,c = groups[g][-1]
            groups[g].append((a+amplitude,c+charge))
            if g == 0:
                empty = add(empty,product(u2,divided[1:]))
        assert not any(empty[1::2])
        empty_free.append(lower(bernstein_range(empty[::2])[0]))
    return groups,empty_free


def amplitude(rank,d):
    return 1+isqrt(SCALE**2*rank**3//(rank-d+1)**3)


def envelope(rank,d):
    assert 3*d <= 2*rank+6
    amp = amplitude(rank,d)
    root = 1+isqrt(SCALE*SCALE*d)
    step = 14 if 2*d <= rank+28 else 36
    error = 13*(amp-SCALE)+ceil(14*step*amp*root,SCALE*rank*rank)
    return amp,root,step,error


def prefixes(rank,d,free_first,empty_free):
    forward = max(rank,2*d)
    amp,root,_,error = envelope(forward,d)
    decorated = free_first[d]-error-ceil(d*SCALE,forward)
    if d <= ROW_LIMIT:
        deficit = 2*SCALE-empty_free[d]
    else:
        legendre = 1+isqrt(2*SCALE*SCALE//(3*d+2))
        deficit = ceil(27*legendre,5)
    empty = 2*SCALE-ceil(amp*deficit,SCALE)-ceil(14*432*amp*root,100*SCALE*forward**2)
    if rank < 2*d:
        decorated = min(decorated,49*(d-2)*SCALE//100-31*SCALE)
        empty = min(empty,98*SCALE//100)
    assert empty > 0
    return empty,decorated


def triple_bound(rank,h,k,group,rows,retained):
    result = (331 if group == 0 else 1259)*SCALE
    if retained is not None:
        amp,root,step,_ = retained
        error = ceil(step*amp*(33*root+29*SCALE),SCALE*rank**2)
        generic = (ceil(304*amp,15)+error if group == 0 else
                   ceil(774*amp,10)+ceil(11*error,4))
        result = min(result,generic)
    if h <= ROW_LIMIT:
        M,J = rows[group][h]
        if retained is None:
            single = J+ceil(14*(rank+h)*19*M,10*rank**2)
            result = min(result,ceil(31*single,5))
        else:
            amp,_,step,_ = retained
            error = ceil(step*amp*k*19*M,5*SCALE*rank**2)
            result = min(result,ceil(amp*J,SCALE)+error)
    return result


def check(k_min,k_max):
    check_constants()
    rows,empty_free = row_bounds()
    free_first = [lower(v) for v in small_free_first_bounds()]
    free_first.extend((h-10)*SCALE//2 for h in range(17,k_max+1))
    minima = [None]*4
    pairs = 0
    for k in range(k_min,k_max+1):
        base = max(FLOOR,k+1)
        retain_floor = max(base,ceil(3*k-6,2))
        cases = [(retain_floor,envelope(retain_floor,k))]
        if base < retain_floor:
            cases.append((base,None))
        for rank,retained in cases:
            empty_k,_ = prefixes(rank,k,free_first,empty_free)
            negative = 19*SCALE if retained is None else 31*SCALE
            if 2*k <= rank:
                negative = 11*SCALE//2+retained[3]
            for h in range(3,k):
                empty_h,first_h = prefixes(rank,h,free_first,empty_free)
                weight = k-h-1
                drift = (h-2)*(h-1)*(2*rank-5)*SCALE//(8*(rank-1))
                for group in range(4):
                    single = (weight*empty_h+h*empty_k if group == 0 else
                              weight*first_h+drift-(h-1)*negative)
                    margin = single-triple_bound(rank,h,k,group,rows,retained)
                    assert margin > 0,(rank,h,k,group,retained is not None,F(margin,SCALE))
                    row = margin,rank,h,k,retained is not None
                    if minima[group] is None or row < minima[group]:
                        minima[group] = row
        pairs += k-3
    print('Height pairs:',pairs,flush=True)
    for group,(margin,rank,h,k,retained) in enumerate(minima):
        print('group',group,'minimum',F(margin,SCALE),'N,H,K',rank,h,k,
              'last factor retained',retained,flush=True)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--k-min',type=int,default=87)
    parser.add_argument('--k-max',type=int,default=1499)
    args = parser.parse_args()
    assert 87 <= args.k_min <= args.k_max <= 1499
    check(args.k_min,args.k_max)
