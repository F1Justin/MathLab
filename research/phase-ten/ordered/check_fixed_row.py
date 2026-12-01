"""Check the fixed-row projection by outward-rounded Newton series."""

import argparse
from fractions import Fraction as Q
import json
import math
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


def check(n, j, kappa, bits, compare):
    require_worker()
    from flint import arb, arb_series, ctx
    start = time.monotonic()
    with ctx.workprec(bits):
        old_cap = ctx.cap
        shape = arb(kappa.numerator)/kappa.denominator
        factorial = math.factorial(j)
        def unit(prec):
            return arb_series([1], prec=prec)
        def powers(z, prec):
            term = unit(prec)
            total = term
            for h in range(1, j):
                term = z*term/h
                total = total+term
            return total, term
        try:
            q = [arb(1)]
            while len(q) <= n:
                old = len(q)
                size = min(2*old, n+1)
                work = size+j
                ctx.cap = work
                w = arb_series([0, 1], prec=work)
                z = w*arb_series(q, prec=work)
                ex = z.exp()
                short, last = powers(z, work)
                tail = ex-short
                shorter_tail = tail+last
                H = 1-(ex-1)/shape
                length = size-old
                rhs = arb_series([factorial*tail[s+j]-H[s]
                                  for s in range(old,size)], prec=length)
                jac = arb_series([factorial*shorter_tail[s+j-1]
                                  +(ex[s-1]/shape if s else 0)
                                  for s in range(length)], prec=length)
                correction = -rhs/jac
                q.extend(correction[s] for s in range(length))

            ctx.cap = n+1
            w = arb_series([0, 1], prec=n+1)
            q_series = arb_series(q, prec=n+1)
            z = w*q_series
            short, _ = powers(z, n+1)
            H = factorial*(shape+1-short)/(w**j+shape*factorial)
            exponent = -(n+1)*q_series.log()+(1-shape)*H.log()
            E = j*shape*exponent.exp()/((shape+1)*w+shape*j*q_series**(j-1))
            weight = arb(1)
            a = []
            for k in range(n//j+1):
                a.append(weight*E[n-j*k])
                weight *= (shape+k)/((k+1)*shape*factorial)
            if not all(v>0 for v in a):
                raise ArithmeticError("The requested precision did not separate all coefficients from zero.")
            info = dict(n=n, cutoff=j, shape=str(kappa), bits=bits, degree=n//j,
                        worst_relative_bits=min(v.rel_accuracy_bits() for v in a))
            if compare:
                if kappa.denominator != 1:
                    raise ValueError("The independent reference accepts integer shapes.")
                sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine" / "ordered"))
                from gamma_rows import gamma_row
                reference = gamma_row(n,j,int(kappa)).coeffs()
                nfact = math.factorial(n)
                for k, v in enumerate(a):
                    direct = sum(math.comb(h,k)*reference[h] for h in range(k,len(reference)))/nfact
                    if not (v-direct).contains(0):
                        raise ArithmeticError(f"Disjoint projections at mark degree {k}.")
                info["independent_comparison"] = "all translated coefficients overlap"
            info["seconds"] = round(time.monotonic()-start,3)
            return info
        finally:
            ctx.cap = old_cap


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=int, default=48)
    parser.add_argument("--threshold", type=int, default=9)
    parser.add_argument("--shape", type=Q, default=Q(7138))
    parser.add_argument("--bits", type=int, default=512)
    parser.add_argument("--compare", action="store_true")
    args = parser.parse_args()
    if not (2<=args.threshold<=args.row and args.shape>0 and args.bits>=64):
        parser.error("Invalid row, cutoff, shape or precision.")
    print(json.dumps(check(args.row,args.threshold,args.shape,args.bits,
                           args.compare),indent=2))
