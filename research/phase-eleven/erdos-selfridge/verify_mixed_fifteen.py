"""Directed comparison of the residue classes left after deleting multiples of 15."""

from bisect import bisect_left
from fractions import Fraction as F
from math import factorial

from verify_modulus_window import odd_primes_through
from verify_smooth_support import small_prime_caps

SCALE = 10**24
LAST = 40_000
# For successive primes from 7 through 997, c_p=(p-1)/(p-1-t_p).
BREAKPOINTS = (
    2, 3, 3, 4, 5, 6, 8, 8, 10, 12, 12, 12, 16, 16, 16, 20,
    24, 24, 24, 24, 24, 32, 32, 32, 32, 32, 36, 40, 40, 48, 48, 48,
    48, 48, 48, 48, 56, 64, 64, 64, 64, 64, 64, 64, 72, 72, 72, 72,
    80, 80, 80, 96, 96, 96, 96, 96, 96, 96, 96, 96, 96, 96, 96, 108,
    120, 128, 128, 128, 128, 128, 128, 128, 128, 128, 128, 128, 128, 128, 144, 144,
    144, 144, 144, 144, 144, 144, 160, 160, 160, 160, 168, 192, 192, 192, 192, 192,
    192, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192, 192,
    192, 216, 216, 224, 240, 240, 240, 256, 256, 256, 256, 256, 256, 256, 256, 256,
    256, 256, 256, 256, 256, 256, 256, 256, 256, 256, 288, 288, 288, 288, 288, 288,
    288, 288, 288, 288, 288, 288, 288, 288, 288, 320, 320, 320, 320, 320, 320, 320,
    320, 336, 360, 384, 384,
)
HEIGHT_BREAKPOINTS = {13: 4, 19: 6, 37: 11, 47: 13, 59: 17, 61: 17, 67: 21}


def ceil(n, d):
    return -(-n//d)


def ceil_fraction(x):
    return ceil(x.numerator, x.denominator)


def caps(primes):
    early = [p for p in primes if 7 <= p <= 997]
    assert len(early) == len(BREAKPOINTS)
    points = dict(zip(early, BREAKPOINTS))
    result = {p: F(p-1, p-1-points[p]) if p in points else F(10, 7)
              for p in primes if 7 <= p <= LAST}
    assert all(1 <= c <= 2 for c in result.values())
    return result


def distant_cubic(primes):
    # Initial aligned weight x contributes x^3 times this cubic coefficient.
    moment = SCALE
    total = 0
    for p in primes:
        if p <= LAST:
            continue
        q = p-1
        total += ceil(4000*moment, 1701*q**3)
        moment = ceil(moment*(7*q**3 + 10*(7*p*p-2*p+1)), 7*q**3)
    prime_index = len(primes)+1  # Add the prime 2 missing from the input sieve.
    assert prime_index == 664579
    b = prime_index-1
    assert 11**13 < b*4**13
    return total + ceil(4000*moment, 1701*b*b*13**2*14)


def location(grid, x):
    k = bisect_left(grid, x)
    if k == len(grid):
        return (-1, 0, 0)
    if grid[k] == x:
        return (k, 1, 0)
    return (k, x-grid[k-1], grid[k]-x)


def interpolate(table, loc, x, cubic, linear, constant):
    k, right, left = loc
    if k < 0:
        return cubic*x**3 + linear*x + constant
    if left == 0:
        return table[k]
    return ceil(right*table[k] + left*table[k-1], right+left)


def backwards(parameters, terminal):
    threshold = 2 + int(max((p-1)*(1-1/c) for p,c in parameters.items()))
    grid = [1]
    while grid[-1] < threshold:
        x = grid[-1]
        grid.append(min(threshold, x+max(1, x//40)))
    places = {(x,d): location(grid, x*d) for x in grid for d in range(2,17)}
    cubic, linear, constant = terminal, 0, 0
    table = [cubic*x**3 for x in grid]
    for p, cap in reversed(list(parameters.items())):
        n, r = cap.numerator, cap.denominator
        q = p-1
        cutoff = 16 if p < 23 else 8 if p < 997 else 5
        denominator = p**cutoff
        weights = [q*p**(cutoff-d) for d in range(2,cutoff+1)]
        # Given D>cutoff, D is cutoff plus a geometric variable on 1,2,... .
        first = cutoff*q + p
        third = (cutoff**3*q**3 + 3*cutoff**2*p*q*q
                 + 3*cutoff*p*(p+1)*q + p*(p*p+4*p+1))
        following = []
        for x, same in zip(grid, table):
            mass = sum(w*interpolate(table, places[x,d], x*d, cubic, linear, constant)
                       for d,w in enumerate(weights, 2))
            mass = ceil(mass*q**3 + cubic*x**3*third + linear*x*first*q*q,
                        denominator*q**3)
            k,h = (n,r) if n*(q-x) <= r*q else (q,q-x)
            capped = ceil((p*r-n)*same + n*p*mass, p*r)
            adapted = ceil((p*h-k)*same + k*p*mass, p*h)
            saving = ((n*h-k*r)*SCALE)//(n*h)
            # An inserted uniform 5-coordinate introduces no classes at this stage.
            loss = 0 if p == 5 else max(0, ceil(SCALE*((r-n)*q + n*x), r*q))
            following.append(loss + max(adapted, capped-saving))
        table = following
        cubic = ceil(cubic*(r*q**3 + n*(7*p*p-2*p+1)), r*q**3)
        linear = ceil(linear*(r*q+n) + (0 if p == 5 else SCALE*n), r*q)
        constant = ceil(constant*r + SCALE*(r-n), r)
    return grid, table, cubic, linear, constant


def law(p, cap, finite_tails=None):
    cap = F(cap)
    if finite_tails is not None:
        tails = [F(1), *finite_tails, F(0)]
        assert all(a >= b for a,b in zip(tails,tails[1:]))
        masses = [a-b for a,b in zip(tails,tails[1:])]
        return masses, [sum(w*e**j for e,w in enumerate(masses)) for j in range(4)]
    masses = [1-cap/p] + [cap*(p-1)/p**(e+1) for e in range(1,36)]
    moments = [F(1), cap/(p-1), cap*(p+1)/(p-1)**2, cap*(p*p+4*p+1)/(p-1)**3]
    return masses, moments


def score(data, three, five):
    grid, table, cubic, linear, constant = data
    p, m = three
    q, n = five
    mean = 1 + m[1] + n[1]
    moment = sum(F(factorial(3), factorial(i)*factorial(j)*factorial(3-i-j))*m[i]*n[j]
                 for i in range(4) for j in range(4-i))
    result = cubic*moment + linear*mean
    for i, wi in enumerate(p):
        for j, wj in enumerate(q):
            x = 1+i+j
            bound = interpolate(table, location(grid,x), x, cubic, linear, constant)
            result += wi*wj*(bound-cubic*x**3-linear*x)
    return result/SCALE


def largest_relative_weights(parameters, count=160):
    ranked = [F(1)]
    for p in [3, 5, *(p for p in parameters if p <= 997)]:
        c = F(1) if p in (3,5) else parameters[p]
        factors = [F(1)] + [c/p**j for j in range(1,8)]
        ranked = sorted((w*f for w in ranked for f in factors), reverse=True)[:count]
    assert ranked[-1] > max(F(2,998), F(2,3**8))
    return ranked


def main():
    primes = list(odd_primes_through(10**7))
    parameters = caps(primes)
    terminal = distant_cubic(primes)
    data = backwards(parameters, terminal)
    weights = largest_relative_weights(parameters)
    no_five = score(data, law(3,F(2)), law(5,F(0)))
    print('no-five loss <=', ceil_fraction(no_five*10**9), '/ 10^9', flush=True)
    high_ratio = F(1)
    for p,c in parameters.items():
        if p > 997:
            break
        factor = F(7*p*p-2*p+1,(p-1)**3)
        high_ratio *= (1+c*factor)/(1+F(10,7)*factor)
    high_tail = high_ratio*F(8082310506662,10**18)
    assert no_five + 27*high_tail < F(3,4)
    print('no-five loss plus 27 high-prime tails <=',
          ceil_fraction((no_five+27*high_tail)*10**9), '/ 10^9', flush=True)
    # The Rankin product in bounded-modulus.md is <1461297. Compare every cap.
    previous = small_prime_caps()
    for p in [3, 5, *(p for p in parameters if p <= 1000)]:
        here = F(6,5) if p == 3 else F(4,3) if p == 5 else parameters[p]
        assert here <= F(11,10)*previous.get(p,F(2*(p-1),p-2))
    assert F(10,7) < F(11,10)*F(25,19)
    assert 1461297**11 < 6100000**10
    assert F(12,5)**6 < 3**5 and F(7,2)**6 < 5**5
    assert 6100000*F(6,13)*F(8,23) < 10**6
    full_five = law(5,F(4,3))
    general = score(data, law(3,F(2)), full_five)
    # An upper bound above one does not decide the unrestricted case.
    assert 1 < general < F(28,25)
    print('arbitrary pure 3- and 5-power families: upper bound',
          ceil_fraction(general*10**9), '/ 10^9', flush=True)
    for excluded, cap3, cap5 in [('3', F(6,5), F(4,3)), ('9', F(18,11), F(4,3)),
                                  ('3 and 5', F(6,5), F(20,19))]:
        loss = score(data, law(3,cap3), law(5,cap5))
        limit = 1-loss
        used = F(0)
        for count, weight in enumerate(weights,1):
            used += cap3*cap5*weight/15
            if used >= limit:
                break
        else:
            raise ArithmeticError('ranking too short')
        print('missing', excluded, 'loss <=', ceil_fraction(loss*10**9), '/ 10^9;',
              'multiples of 15 >=', count, flush=True)
        assert loss < 1
        if excluded in ('3','3 and 5'):
            required, size, root = (10,51,3*10**8) if excluded == '3' else (67,56,2*10**9)
            cube3 = 1+cap3*F(7*3**2-2*3+1, (3-1)**3)
            cube5 = 1+cap5*F(7*5**2-2*5+1, (5-1)**3)
            extra = high_tail*cube3*cube5/F(31,2)
            assert root**6 < 10**size
            margin = limit-extra-cap3*cap5*sum(weights[:required-1])/15
            assert margin > (F(3519,10**6) if excluded == '3' else F(512,10**6))
            assert margin > F(10**6,root)
            print('of these, at least',required,'obey P+ <= 10^7 and m <= 10^'+str(size),flush=True)
            assert loss < F(76,100)
            assert sum(weights[:9])*cap3*cap5/15 < F(239197,10**6)
        if excluded == '3 and 5':
            assert count >= 67
    height_parameters = parameters.copy()
    height_parameters.update({p: F(p-1,p-1-t) for p,t in HEIGHT_BREAKPOINTS.items()})
    height_data = backwards(height_parameters, terminal)
    profiles = (
        ('3-height <= 2', (F(3,5), F(1,5))),
        ('3-height <= 3, shortened branch with two depth-two nodes',
         (F(9,14), F(3,14), F(1,14))),
        ('3-height <= 3, shortened branch with three depth-two nodes',
         (F(4,7), F(3,14), F(1,14))),
        ('3-height <= 4, only 3 and 9 pure classes need removing',
         (F(3,5), F(1,5), F(1,15), F(1,45))),
    )
    for case, tails in profiles:
        loss = score(height_data, law(3,0,tails), full_five)
        assert loss < 1
        print(case, 'loss <=', ceil_fraction(loss*10**9), '/ 10^9', flush=True)


if __name__ == '__main__':
    main()
