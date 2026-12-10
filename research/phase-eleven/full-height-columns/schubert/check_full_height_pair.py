"""Certify every rank for the adjacent two-full-column Schubert comparison."""

from collections import defaultdict
from fractions import Fraction
from math import comb, factorial
import json

from flint import arb, ctx


class Polynomial(dict):
    """A sparse integer polynomial in the rank and one spectral coordinate."""

    def __add__(self, other):
        if isinstance(other, int):
            other = Polynomial({(0, 0): other})
        result = defaultdict(int, self)
        for exponent, coefficient in other.items():
            result[exponent] += coefficient
        return Polynomial({k: v for k, v in result.items() if v})

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({k: -v for k, v in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if isinstance(other, int):
            return Polynomial({k: other*v for k, v in self.items() if other*v})
        result = defaultdict(int)
        for (i, j), a in self.items():
            for (p, q), b in other.items():
                result[i+p, j+q] += a*b
        return Polynomial({k: v for k, v in result.items() if v})

    __rmul__ = __mul__

    def __pow__(self, exponent):
        result = Polynomial({(0, 0): 1})
        for _ in range(exponent):
            result = result * self
        return result


def bulk():
    n = Polynomial({(1, 0): 1})
    z = Polynomial({(0, 1): 1})

    def amplitudes(m):
        params = [(2, 10), (2*(m+1), 6*(m+1)), (m*(m+1), (m+1)*(m-4))]
        return [(48*(j == 0) + m*z*(2*b-(m+5)*a+(2*m+5)*a*z),
                 m*(-2*b+6*a-(2*m+5)*a*z))
                for j, (a, b) in enumerate(params)]

    old, new = amplitudes(n), amplitudes(n+1)

    def raw(i, j):
        P, R = old[i]
        Q, S = new[j]
        return (n*P*Q + (1-z)*((n+7)*R*Q-n*P*S) + (n+7)*(1-z)*z*R*S)

    def old_pair(i, j):
        P, R = old[i]
        Q, S = old[j]
        return (n+7)*(1-z)*(R*Q-P*S)

    def correction(order, eps):
        return [[raw(i, 0),
                 raw(i, 1)+order*(old_pair(i, 0)-raw(i, 0)),
                 raw(i, 2)+eps*(raw(i, 0)-raw(i, 1)+old_pair(i, 1)-old_pair(i, 0))]
                for i in range(3)]

    width = n*n+24
    numerator, denominator = 24+width*z, width*(1+z)
    counts = {}
    for order in (0, 1):
        for eps in (0, 1):
            p = correction(order, eps)
            coefficients = [p[0][0], p[0][1]+p[1][0], p[0][2]+p[2][0],
                            p[1][1], p[1][2]+p[2][1], p[2][2]]
            checked = []
            for index, item in enumerate(coefficients):
                degree = max(j for i,j in item)
                expanded = sum(Polynomial({(i, 0): a})*numerator**j*denominator**(degree-j)
                               for (i,j), a in item.items())
                shifted = defaultdict(int)
                for (i,j), a in expanded.items():
                    for k in range(i+1):
                        shifted[k,j] += a * comb(i,k) * 3**(i-k)
                assert all(a >= 0 for a in shifted.values())
                if index == 0:
                    assert shifted[0,0] > 0
                checked.append(sum(a > 0 for a in shifted.values()))
            counts[f"{order},{eps}"] = checked
    return counts


def rational(x):
    x = Fraction(x)
    return arb(x.numerator) / x.denominator


def interval(left, right):
    return rational((left+right)/2) + arb(0, rational((right-left)/2).upper())


def series(b, d, terms, tail):
    p, q = [arb(1)], [arb(1)]
    for k in range(1, terms+1):
        p.append(p[-1] * (1-(2*k-2)*d) * (1-(2*k-1)*d))
        q.append(q[-1] * (1-(2*k-3)*d) * (1-(2*k-2)*d) if k > 1 else arb(1))
    results = []
    error = arb(0, rational(Fraction(1,10**9)).upper()) if tail else arb(0)
    for m in (1, 2, 3):
        h, dh = arb(0), arb(0)
        for k in range(terms, 0, -1):
            coefficient = rational(Fraction((-1)**k*factorial(m), factorial(k)*factorial(m+k)))
            h = p[k]*coefficient + b*h
            dh = 2*k*q[k]*coefficient + b*dh
        results.append((h+error, dh+error))
    return results


def margins(b, d, terms, tail):
    (g1,d1), (g2,d2), (g3,d3) = series(b, d, terms, tail)
    H1 = g2-g1
    H2 = H1-(1+2*d)*(g3-g2)
    Q1 = d2-d1
    Q2 = Q1-(1+2*d/(1+d))*(d3-d2)+2*d/(1+d)*(g3-g2)
    G = 1+b*g1
    K1 = (1+2*d)/(1+d)*Q1 + H1/(1+d)
    K2 = (1+2*d)*Q2 + 2*H2
    bounds1 = [K1, K1+d*d1/(1+d)]
    bounds2 = [K2, K2-2*d*bounds1[1]]
    new = [H1+d*u for u in bounds1] + [H2+d*v for v in bounds2]
    signs = [G*u-H1*b*d1 for u in bounds1] + [G*v-H2*b*d1 for v in bounds2]
    return G, (H1,H2), new, signs


def edge(dlo, dhi, terms, tail):
    accepted = deepest = 0
    floor = rational(Fraction(1,1000))
    bmax = Fraction(6)
    pending = [(Fraction(0), bmax, dlo, dhi, 0)]
    while pending:
        low, high, dl, dr, depth = pending.pop()
        G, old, new, signs = margins(interval(low, high), interval(dl, dr), terms, tail)
        if all(value > floor for value in old) and (
            G < 0 or all(value > floor for value in new+signs)
        ):
            accepted += 1
            deepest = max(deepest, depth)
            continue
        assert depth < 33, (low, high, dl, dr, str(G), [str(v) for v in [*old,*new,*signs]])
        if (high-low)/bmax >= 24*(dr-dl):
            middle = (low+high)/2
            pending.extend(((low,middle,dl,dr,depth+1), (middle,high,dl,dr,depth+1)))
        else:
            middle = (dl+dr)/2
            pending.extend(((low,high,dl,middle,depth+1), (low,high,middle,dr,depth+1)))
    return {"accepted_boxes": accepted, "max_depth": deepest, "margin_floor": "1/1000"}


def main():
    ctx.prec = 96
    coefficients = bulk()
    print(json.dumps({"bulk_positive_coefficient_counts": coefficients, "rank_floor": 3}), flush=True)
    # The scaled series terms through the divided difference are bounded by
    # 2*k*6**(k-1)/(k!*(k+1)!) beyond k=12. The ratios are below 1/2.
    assert Fraction(4*13*6**12, factorial(13)*factorial(14)) < Fraction(1,10**9)
    fixed = sum(edge(Fraction(1,n), Fraction(1,n), (n+1)//2, False)["accepted_boxes"]
                for n in range(3,24))
    print(json.dumps({"finite_ranks": [3,23], "accepted_intervals": fixed}), flush=True)
    result = edge(Fraction(0), Fraction(1,24), 12, True)
    print(json.dumps({"rank_floor": 24, "precision_bits": ctx.prec, **result}), flush=True)


if __name__ == "__main__":
    main()
