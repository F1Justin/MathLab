"""Independently construct P_64 and P_65 and isolate every zero at j=4."""
from math import comb
from fractions import Fraction as F


def rows(N=65):
    # Select the set of labels in the block containing label 1.
    data = [[1]]
    for n in range(1, N+1):
        P = [0]*(1+n//4)
        for k in range(1, n+1):
            for l, v in enumerate(data[n-k]):
                P[l+int(k >= 4)] += comb(n-1, k-1)*v
        data.append(P)
    return data[-2:]


def derivative(P):
    return [k*P[k] for k in range(1, len(P))]


def value(P, x):
    a, b = x.numerator, x.denominator
    return sum(v*a**k*b**(len(P)-1-k) for k, v in enumerate(P))


def simplest(A, Q):
    for b in range(1, 2000):
        for a in range(1+b//25, 1+b//10):
            t = F(-a, b)
            W = value(A, t)*value(derivative(Q), t)-value(Q, t)*value(derivative(A), t)
            if W < 0:
                print("rational t", t, "denominator power", len(A)+len(Q)-3, "times W", W)
                return
    raise AssertionError("witness absent in search range")


def sample(P, name):
    # Isolate all simple negative roots by disjoint sign changes. The use
    # of degree exhaustion means that no root counter or precision heuristic
    # is needed. Return common dyadic cells at precision 2^-42.
    assert len(P) == 17
    data = []
    a, y = F(0), P[0]
    b = F(1, 1024)
    for _ in range(8000):
        b = F((b.numerator*2**42)//b.denominator, 2**42)
        z = value(P, -b)
        assert z
        if z*y < 0:
            u, v = a, b
            while (v-u)*2**42 > 1:
                w = F(((v+u)*2**41).__floor__(), 2**42)
                c = value(P, -w)
                assert c
                if c*y > 0:
                    u = w
                else:
                    v = w
            assert value(P, -u)*value(P, -v) < 0
            data.append((u, v, name))
            if len(data) == 16:
                break
        a, y = b, z
        b *= F(65, 64)
    assert len(data) == 16
    print(name, "lower dyadic numerators, common denominator 2^42, width 1 unit")
    print([int(u*2**42) for u, _, _ in data])
    return data


A, B = rows()
Q = [3*b-k*a for k, (a, b) in enumerate(zip(A, B))]
simplest(A, Q)
RA, RB, RQ = sample(A, "A"), sample(B, "B"), sample(Q, "Q")
for paired in (sorted(RA+RB), sorted(RA+RQ)):
    assert all(t[1] < u[0] for t, u in zip(paired, paired[1:]))
    word = "".join(t[2] for t in paired)
    print("from the right", word)
    if "B" in word:
        assert word == "BA"*16
    else:
        print("wrong positions at A-ranks",
              [i+1 for i, (u, v, _) in enumerate(RA)
               if value(Q, -u)*value(derivative(A), -u) > 0])
