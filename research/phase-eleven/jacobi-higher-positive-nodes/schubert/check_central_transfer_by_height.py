"""Directed integer bounds for every remaining central height pair."""

from fractions import Fraction as F
from math import comb, isqrt

from check_central_prefix_legendre import product


SCALE = 10**12
RANK_FLOOR = 1501
HEIGHT_LIMIT = 1499


def ceiling(numerator, denominator):
    return -(-numerator//denominator)


def add(first, second, factor=1):
    length = max(len(first), len(second))
    result = list(first)+[F(0)]*(length-len(first))
    for index, entry in enumerate(second):
        result[index] += factor*entry
    return result


def small_free_first_bounds():
    one, zero, r = [F(1)], [F(0)], [F(0), F(1)]
    y, b = [F(-1,4), F(0), F(1,4)], [F(-1,4), F(0), F(5,4)]
    jacobi, reverse = [one, r], [zero, one]
    totals = [zero, zero, zero]
    exact = [F(0), F(0), F(0)]
    for h in range(2, 17):
        new_jacobi = add(product([F(0), F(2*h+1)], jacobi[-1]), jacobi[-2], -(h-1))
        jacobi.append([entry/(h+2) for entry in new_jacobi])
        reverse.append(add(product([F(0), F(2)], reverse[-1]), reverse[-2], -1))
        first = add(jacobi[h], product(r, jacobi[h-1]), -1)
        second = add(jacobi[h], product(b, jacobi[h-2]), -1)
        both = add(first, product(y, jacobi[h-2]), -1)
        masks = [(one, first), (one, first), (zero, zero)]
        if h >= 3:
            masks[1:] = [(add(one, b, 2), add(first, second)), (add(one, y, 2), both)]
        bounds = []
        for group, (drift, mask) in enumerate(masks):
            term = product(mask, reverse[h])
            assert term[0] == 0
            totals[group] = add(add(totals[group], drift), term[1:])
            assert not any(totals[group][1::2])
            coefficients = totals[group][::2]
            d = len(coefficients)-1
            bounds.append(min(
                sum(coefficients[j]*F(comb(i,j),4**j*comb(d,j)) for j in range(i+1))
                for i in range(d+1)
            ))
        if h >= 3:
            floor = min(bounds)
            assert floor > F(h, 5)
            exact.append(floor)
    return exact


def envelopes(rank, d):
    if 3*d > 2*rank+6:
        return None, None
    # An upper integer numerator on the common scale, including exact squares.
    amplitude = 1+isqrt(SCALE**2*rank**3//(rank-d+1)**3)
    root = 1+isqrt(SCALE**2*d)
    step = 13 if 2*d <= rank+28 else 36
    denominator = SCALE*rank**2
    single = 17*(amplitude-SCALE)+ceiling(14*step*amplitude*root, denominator)
    triple = (ceiling(387*(amplitude-SCALE),5)
              +ceiling(11*step*amplitude*(33*root+29*SCALE),4*denominator))
    return single, triple


def compare():
    exact_first = small_free_first_bounds()
    print("Free first-cut lower bounds, H=3 through 16:",
          ", ".join(str(value) for value in exact_first[3:]), flush=True)
    free_first = [int(value*SCALE) for value in exact_first]
    free_first.extend((h-10)*SCALE//2 for h in range(17, HEIGHT_LIMIT+1))
    rank = RANK_FLOOR
    single, triple = zip(*[(0,0)]+[envelopes(rank,d) for d in range(1,HEIGHT_LIMIT+1)])
    actual_first = [0]*(HEIGHT_LIMIT+1)
    for h in range(3, HEIGHT_LIMIT):
        active_rank = max(rank,2*h)
        single_error, _ = envelopes(active_rank, h)
        lower = free_first[h]-single_error-ceiling(h*SCALE,active_rank)
        if rank < 2*h:
            lower = min(lower, (h-2)*49*SCALE//100-55*SCALE)
        actual_first[h] = lower
    least = None
    checked = 0
    for k in range(87,HEIGHT_LIMIT+1):
        second = 55*SCALE
        sweep = 1255*SCALE
        if single[k] is not None:
            second = min(second, 55*SCALE//10+single[k])
            sweep = min(sweep, 774*SCALE//10+triple[k])
        for h in range(3,k):
            drift = (h-2)*(h-1)*SCALE
            triple_bound = min(sweep,(64+120*(h-3))*SCALE) if h <= 14 else sweep
            direct = (k-h-1)*actual_first[h]+drift//5-h*second-triple_bound
            lower = direct
            if single[k] is not None:
                free = (k-h-1)*free_first[h]+drift//4-55*h*SCALE//10-774*SCALE//10
                if h*h+(k-63)*h < 2060:
                    assert k <= 749
                    free = max(free, k*SCALE//4)
                loss = ((k-h-1)*single[h]+(h-1)*single[k]
                        +ceiling(h*k*SCALE,rank)+triple[k])
                lower = max(direct, free-loss)
            assert lower > 0, (h,k,F(lower,SCALE))
            row = lower,h,k
            least = row if least is None else min(least,row)
            checked += 1
    margin,h,k = least
    print(f"rank >= {rank}: {checked} height pairs; "
          f"least directed lower bound {F(margin,SCALE)} at H={h}, K={k}.", flush=True)


if __name__ == "__main__":
    compare()
