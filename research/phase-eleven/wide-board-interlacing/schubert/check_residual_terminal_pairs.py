"""Try narrower integer spectral charts for terminal pairs left by the first pass."""
from math import comb

from flint import fmpq, fmpq_poly
import sympy as sp

from check_terminal_pairs import d, lam, n, symbolic


PAIRS = [(7,7),(8,7),(8,8),(9,8),(9,9),(10,9),(10,10)]
SPLITS = ((30,60,120), (30,48,96,224), (30,40,64,100,156,256,512))


def shifted_columns(expression, floor):
    poly = sp.Poly(expression, d, n)
    parts = [[fmpq(0)]*(poly.degree(n)+1) for _ in range(poly.degree(d)+1)]
    for (i,j), value in poly.terms():
        parts[i][j] = fmpq(int(value.p), int(value.q))
    shift = fmpq_poly([floor,1])
    return [fmpq_poly(part)(shift) for part in parts]


def chart(columns, lo, hi):
    degree = len(columns)-1
    lowered = [fmpq_poly([1])]
    raised = [fmpq_poly([1])]
    for _ in range(degree):
        lowered.append(lowered[-1]*lo)
        raised.append(raised[-1]*hi)
    for k in range(degree+1):
        coefficient = fmpq_poly()
        for j, column in enumerate(columns):
            for h in range(max(0,k-degree+j), min(k,j)+1):
                weight = comb(j,h)*comb(degree-j,k-h)
                coefficient += weight*column*lowered[j-h]*raised[h]
        if any(value < 0 for value in coefficient.coeffs()) or (k == 0 and coefficient[0] <= 0):
            return False
    return True


def assess(quotient, floor):
    top, bottom = sp.fraction(quotient)
    columns = shifted_columns(top, floor)
    denominator = shifted_columns(bottom, floor)
    assert all(value >= 0 for poly in denominator for value in poly.coeffs())
    assert sum(poly[0] for poly in denominator) > 0
    upper = fmpq_poly([floor*(floor+3),2*floor+3,1])
    assert upper[0] > max(max(split) for split in SPLITS)
    if not chart(columns,13,fmpq_poly([15])):
        return None
    for thresholds in ((30,), *SPLITS):
        if all(chart(columns,lo,fmpq_poly([hi]))
               for lo,hi in zip(thresholds,thresholds[1:])) and chart(columns,thresholds[-1],upper):
            return thresholds
    for blocks in (4, 8, 16):
        thresholds = [fmpq_poly([30])] + [upper*i/blocks for i in range(1,blocks+1)]
        if all(chart(columns,lo,hi) for lo,hi in zip(thresholds,thresholds[1:])):
            return ("relative", blocks)
    return None


def main():
    quotients = symbolic(PAIRS)
    for a,b in PAIRS:
        for mask in ("0","1","2","12"):
            if mask != "0" and (a,b) != (10,10):
                continue
            target = quotients[a,b,mask]
            for floor in (81,96,112,128,160):
                subdivision = assess(target, floor)
                if subdivision:
                    print("COVER", a,b,mask, floor, subdivision, flush=True)
                    break
            else:
                print("UNRESOLVED", a,b,mask, flush=True)


if __name__ == "__main__":
    main()
