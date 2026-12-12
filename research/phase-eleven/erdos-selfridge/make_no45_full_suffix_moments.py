"""Two-sided grid bounds on each low-prime suffix used by the disjoint-trit comparison."""

from bisect import bisect_right

from verify_mixed_fifteen import (SCALE, backwards, caps, ceil, distant_cubic, interpolate,
                                  location, odd_primes_through)

END = 997
REPORT = 97
COUNT = 12


def moments(parameters, data):
    grid, upper, cubic, linear, constant = data
    assert grid[:COUNT] == list(range(1,COUNT+1))
    lower = [0]*len(grid)
    results = []
    for p,cap in reversed(list(parameters.items())):
        n,r = cap.numerator,cap.denominator
        q = p-1
        cutoff = 16 if p < 23 else 8 if p < 997 else 5
        denominator = p**cutoff
        weights = [q*p**(cutoff-d) for d in range(2,cutoff+1)]
        first = cutoff*q+p
        third = (cutoff**3*q**3+3*cutoff**2*p*q*q
                 +3*cutoff*p*(p+1)*q+p*(p*p+4*p+1))
        next_upper,next_lower = [],[]
        for x,high,low in zip(grid,upper,lower):
            mass = sum(w*interpolate(upper,location(grid,x*d),x*d,cubic,linear,constant)
                       for d,w in enumerate(weights,2))
            mass = ceil(mass*q**3+cubic*x**3*third+linear*x*first*q*q,denominator*q**3)
            if p <= REPORT and x <= COUNT:
                results.append((p,x,mass-low//p))
            k,h = (n,r) if n*(q-x) <= r*q else (q,q-x)
            capped = ceil((p*r-n)*high+n*p*mass,p*r)
            adapted = ceil((p*h-k)*high+k*p*mass,p*h)
            saving = (n*h-k*r)*SCALE//(n*h)
            loss = max(0, SCALE*((r-n)*q+n*x))
            next_upper.append(ceil(loss,r*q)+max(adapted,capped-saving))
            partial = sum(w*lower[bisect_right(grid,x*d)-1] for d,w in enumerate(weights,2))
            value = loss//(r*q)+((p*h-k)*low*(denominator//p)+k*partial)//(h*denominator)
            assert 0 <= value <= next_upper[-1]
            next_lower.append(value)
        upper,lower = next_upper,next_lower
        cubic = ceil(cubic*(r*q**3+n*(7*p*p-2*p+1)),r*q**3)
        linear = ceil(linear*(r*q+n)+SCALE*n,r*q)
        constant = ceil(constant*r+SCALE*(r-n),r)
    return sorted(results)


def main():
    primes = list(odd_primes_through(10**7))
    parameters = caps(primes)
    late = {p:c for p,c in parameters.items() if p > END}
    early = {p:c for p,c in parameters.items() if p <= END}
    data = backwards(late,distant_cubic(primes))
    assert data[0][-1] > max((p-1)*(1-1/c) for p,c in early.items())
    results = moments(early,data)
    assert len(results) == sum(7 <= p <= REPORT for p in primes)*COUNT
    for p,x,value in results:
        assert value >= 0
        print(p,x,value)


if __name__ == "__main__":
    main()
