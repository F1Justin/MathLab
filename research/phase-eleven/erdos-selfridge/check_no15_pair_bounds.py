"""Independent re-enumeration of both marginals by directly factoring d up to 10000."""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd,prod
from pathlib import Path
from sys import argv

from verify_mixed_fifteen import SCALE, caps, odd_primes_through

UNIT = 10**12
TARGET = F(261345449,10**9)
EXPECTED = (
    ((5,2), (15,7), (41,19), (88,42), (166,78)),
    ((13,6), (32,15), (83,40), (176,82), (340,155)),
)


def ceil(a):
    return -(-UNIT*a.numerator//a.denominator)


def fees(parameters, moments):
    # Compute the marginal kernel at a single additional indicator.
    terms = {1:F(1)}
    for q,c in parameters.items():
        limit = 1-1/c
        weight = c/q
        cut = {}
        record = weight
        for x in range(1,13):
            a = F(x,q-1)
            b = a+F(1,q)
            rho0 = 1/(1-a) if a < limit else c
            rho1 = 1/(1-b) if b < limit else c
            delta = c*(max(0,b-limit)-max(0,a-limit))
            delta += (rho1-rho0)*min(1/c,moments.get((q,x),1/c))
            assert 0 <= delta <= weight
            record = min(record,weight-delta)
            cut[x] = record
        same = F(2,3)*weight
        opposite = F(1,3)*weight
        for i,p in terms.items():
            opposite -= p*cut[i]/3
            for t in range(2,12//i+1):
                same -= p*cut[i*t]*F(4,3**t)
        yield q,(same,opposite)
        step = {1:1-weight}
        step.update({k:c*(q-1)/q**k for k in range(2,13)})
        terms = {k:sum((p*step[k//i] for i,p in terms.items() if k%i==0),F(0))
                 for k in range(1,13)}


def divisors(parameters):
    # Every d > 10000 has weight below 1/1000, either by 8/d or by
    # the first four distinct primes. Increasing an exponent reduces its weight.
    assert max(F(8,10000),F(16,7*11*13*17)) < F(1,1000)
    assert F(3,14*4**5) < F(1,1000)
    for d in range(7,10001):
        if gcd(d,30) != 1:
            continue
        n = d
        factors = []
        k = 7
        while k*k <= n:
            if n % k == 0:
                factors.append(k)
                while n % k == 0:
                    n //= k
            k += 2
        if n != 1:
            factors.append(n)
        yield d,prod(parameters.get(q,F(10,7)) for q in factors)/d


def crossing(values,target,limit):
    total = 0
    for j,value in enumerate(sorted(values,reverse=True),1):
        if total+value >= target:
            assert value > limit
            return j,total
        total += value
    raise ArithmeticError("list exhausted")


def main():
    if not __debug__ or len(argv) != 2:
        raise SystemExit("provide the full suffix moment table and enable assertions")
    path = Path(argv[1])
    assert sha256(path.read_bytes()).hexdigest() == "f53d292c550c6f53c30ecdef04dc4ae7c1a7751f6c537b42024a7cb697242194"
    moments = {}
    for line in path.read_text().splitlines():
        q,x,v = map(int,line.split())
        assert (q,x) not in moments and v >= 0
        moments[q,x] = F(v,SCALE)
    parameters = caps(list(odd_primes_through(997)))
    assert set(moments) == {(q,x) for q in parameters if q<=97 for x in range(1,13)}
    payments = dict(fees(parameters,moments))
    data = list(divisors(parameters))
    for missing in (0,1):
        for b in range(1,6):
            pairs,cofactors = [],[]
            eta = F(2,3) if b==1 else F(1)
            for d,w in data:
                label = eta*w
                if d in payments:
                    label = (max if b==1 else sum)(payments[d])
                if missing and d==7:
                    label = F(1,21)
                pairs.append(ceil(label))
                pairs.extend(ceil(eta*w/4**r) for r in range(1,5))
                cofactors.append(ceil(label+eta*w/3))
            target = int(UNIT*b*(TARGET+F(missing,21)))
            m,u = crossing(pairs,target,ceil(eta/1000))
            n,v = crossing(cofactors,target,ceil(eta/750))
            print("b",b,"missing-seven",missing,"pairs",m,"prior",u,
                  "cofactors",n,"prior",v,"target",target,flush=True)
            assert (m,n) == EXPECTED[missing][b-1]


if __name__ == "__main__":
    main()
