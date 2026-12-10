"""Directed suffix bounds for the low-prime absorption cost."""

from verify_mixed_fifteen import SCALE, caps, ceil, interpolate, location, odd_primes_through


END = 997
OUTPUT_THROUGH = 97
LAST_COUNT = 12


def cubic_tail(primes):
    moment = SCALE
    value = 0
    for p in primes:
        if p > END:
            q = p-1
            value += ceil(4000*moment, 1701*q**3)
            moment = ceil(moment*(7*q**3+10*(7*p*p-2*p+1)), 7*q**3)
    # Same prime-index estimate and analytic tail as the no-five comparison.
    assert len(primes)+1 == 664579
    b = len(primes)
    assert 11**13 < b*4**13
    return value + ceil(4000*moment, 1701*b*b*13**2*14)


def extract(parameters, terminal):
    threshold = 2+int(max((p-1)*(1-1/c) for p,c in parameters.items()))
    grid = [1]
    while grid[-1] < threshold:
        x = grid[-1]
        grid.append(min(threshold, x+max(1, x//40)))
    assert grid[:LAST_COUNT] == list(range(1,LAST_COUNT+1))
    cubic, linear, constant = terminal, 0, 0
    table = [cubic*x**3 for x in grid]
    result = []
    for p, cap in reversed(list(parameters.items())):
        n, r = cap.numerator, cap.denominator
        q = p-1
        cutoff = 16 if p < 23 else 8 if p < 997 else 5
        denominator = p**cutoff
        weights = [q*p**(cutoff-d) for d in range(2,cutoff+1)]
        first = cutoff*q+p
        third = (cutoff**3*q**3+3*cutoff**2*p*q*q
                 +3*cutoff*p*(p+1)*q+p*(p*p+4*p+1))
        following = []
        for x, same in zip(grid, table):
            finite = sum(w*interpolate(table, location(grid,x*d), x*d, cubic, linear, constant)
                         for d,w in enumerate(weights,2))
            mass = ceil(finite*q**3+cubic*x**3*third+linear*x*first*q*q, denominator*q**3)
            if p <= OUTPUT_THROUGH and 2 <= x <= LAST_COUNT:
                result.append((p,x,mass))
            k,h = (n,r) if n*(q-x) <= r*q else (q,q-x)
            capped = ceil((p*r-n)*same+n*p*mass, p*r)
            adapted = ceil((p*h-k)*same+k*p*mass, p*h)
            saving = ((n*h-k*r)*SCALE)//(n*h)
            loss = max(0, ceil(SCALE*((r-n)*q+n*x), r*q))
            following.append(loss+max(adapted,capped-saving))
        table = following
        cubic = ceil(cubic*(r*q**3+n*(7*p*p-2*p+1)), r*q**3)
        linear = ceil(linear*(r*q+n)+SCALE*n, r*q)
        constant = ceil(constant*r+SCALE*(r-n), r)
    return sorted(result)


def main():
    primes = list(odd_primes_through(10**7))
    parameters = caps([p for p in primes if p <= END])
    moments = extract(parameters, cubic_tail(primes))
    assert len(moments) == sum(7 <= p <= OUTPUT_THROUGH for p in primes)*(LAST_COUNT-1)
    for q,x,value in moments:
        print(q,x,value)


if __name__ == "__main__":
    main()
