"""Certify a fixed Gamma Laguerre witness by a streamed half-circle sum."""

import argparse
import cmath
from fractions import Fraction
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


def block_parts(z, exponential, j):
    term = 1
    short = 0
    for h in range(1, j):
        term = term*z/h
        short += term
    return short, exponential-1-short


def scalings(j, shape, mark, radius):
    # These two integers only rescale the successful final ball comparison.
    peak, center = -math.inf, 0
    for i in range(1025):
        z = float(radius)*cmath.exp(1j*math.pi*i/1024)
        short, long = block_parts(z, cmath.exp(z), j)
        denominator = 1-(short+float(mark)*long)/shape
        height = -shape*math.log(abs(denominator))
        if height > peak:
            peak, center = height, round((long/denominator).real)
    return math.floor(peak), center


def integrated_jets(n, j, shape, mark, radius, bits, shape_error,
                    mark_error=Fraction(0), shape_derivatives=False):
    require_worker()
    from flint import acb, arb, ctx

    shift, center = scalings(j, float(shape), mark, radius)
    def ball(q):
        return arb(q.numerator)/q.denominator

    with ctx.workprec(bits):
        t0, r = ball(mark), ball(radius)
        mark_delta = arb(0, ball(mark_error))
        t = t0+mark_delta
        parameter = ball(Fraction(shape)) + arb(0, ball(shape_error))
        cutoff = arb(2)**-84
        outer = []
        panels = 128
        directions = [acb(0, arb.pi()*i/panels).exp() for i in range(panels+1)]
        for i in range(1, 65):
            rational_R = radius+Fraction(i, 32)
            R = ball(rational_R)
            short, long = block_parts(R, R.exp(), j)
            Hmin = 1-(short+abs(t)*long)/parameter
            if Hmin > 0:
                outer.append((rational_R, R, -parameter*Hmin.log()-shift,
                              long/Hmin, Hmin, short+abs(t)*long, "absolute series"))
            if i % 3 == 1:
                term, short_second = arb(1), arb(0)
                for h in range(1, j):
                    term = term*R/h
                    short_second += h*h*term
                second = short_second+abs(t)*((R+R**2)*R.exp()-short_second)
                real_upper = None
                for direction in directions:
                    z = R*direction
                    sz, lz = block_parts(z, z.exp(), j)
                    val = (sz+t*lz).real.upper()
                    real_upper = val if real_upper is None else real_upper.union(val).upper()
                # Linear interpolation error for Re B on each angular panel.
                real_upper += second*(arb.pi()/panels)**2/8
                Hmin = 1-real_upper/parameter
                if Hmin > 0:
                    outer.append((rational_R, R, -parameter*Hmin.log()-shift,
                                  long/Hmin, Hmin, short+abs(t)*long,
                                  "harmonic real-part maximum"))
        if not outer:
            raise ValueError("No enclosing radius passed the positive majorant.")
        best = None
        for logN in range(n.bit_length(), 22):
            N = 1 << logN
            for rational_R, R, log_bound, D, Hmin, abs_B, proof in outer:
                ratio = r/R
                alias = (log_bound+(n+N)*ratio.log()).exp()/(1-ratio**N)
                if alias < cutoff and (best is None or alias < best[0]):
                    best = (alias, rational_R, D, Hmin, abs_B, N, proof)
            if best is not None:
                break
        if best is None:
            raise ArithmeticError("No alias bound passed at the available grid sizes.")
        alias, rational_R, D, Hmin, abs_B, N, outer_proof = best
        tau = 2*arb.pi()/N
        unit = acb(0, tau).exp()
        turn = acb(0, tau*((-n) % N)).exp()
        summed = [arb(0) for _ in range(5 if shape_derivatives else 3)]
        retained = discarded = 0

        def positive_arc(lo, hi):
            nonlocal retained, discarded
            mid = (lo+hi)//2
            zmid = r*acb(0, tau*mid).exp()
            spread = r*tau*max(mid-lo, hi-mid)
            entire = zmid+acb(arb(0, spread), arb(0, spread))
            short, long = block_parts(entire, entire.exp(), j)
            denominator = 1-(short+t*long)/parameter
            minmod = abs(denominator).lower()
            if minmod > 0 and -parameter*minmod.log()-shift < -84*arb(2).log():
                discarded += hi-lo+1
                return
            if hi-lo >= 16:
                positive_arc(lo, mid)
                positive_arc(mid+1, hi)
                return
            z = r*acb(0, tau*lo).exp()
            phase = acb(0, tau*((-n*lo) % N)).exp()
            for m in range(lo, hi+1):
                short, long = block_parts(z, z.exp(), j)
                B = short+t*long
                H = 1-B/parameter
                log_H = H.log()
                F = (-parameter*log_H-shift).exp()*phase
                d = long/H
                centered = d-center
                weight = 1 if m == 0 or m == N//2 else 2
                summed[0] += weight*F.real
                summed[1] += weight*(F*centered).real
                summed[2] += weight*(F*(centered**2+d**2/parameter)).real
                if shape_derivatives:
                    B_over_KH = B/(parameter*H)
                    w = -log_H-B_over_KH
                    summed[3] += weight*(F*w).real
                    summed[4] += weight*(F*(centered*w-d*B_over_KH/parameter)).real
                z *= unit
                phase *= turn
            retained += hi-lo+1

        positive_arc(0, N//2)
        factors = [arb(1), D+abs(center), (D+abs(center))**2+D**2/parameter]
        if shape_derivatives:
            B_over_KH = abs_B/(parameter*Hmin)
            W = (1+abs_B/parameter).log()+abs(Hmin.log())+2+B_over_KH
            factors += [W, (D+abs(center))*W+D*B_over_KH/parameter]
        errors = [(alias+cutoff)*factor for factor in factors]
        gauge = (-center*mark_delta).exp()
        vals = [gauge*(s/N+arb(0, e.upper())) for s, e in zip(summed, errors)]
        metadata = dict(row=n, cutoff=j, shape=shape if isinstance(shape, int) else str(shape),
                    shape_radius=str(shape_error),
                    mark=str(mark),
                    radius=str(radius), outer=str(rational_R), bits=bits,
                    outer_bound=outer_proof,
                    points=N, retained_half_nodes=retained,
                    discarded_half_nodes=discarded, shift=shift, center=center,
                    base_alias_upper=str(alias.upper()), discard_base="2^-84",
                    centered_values=list(map(str, vals)))
        return vals, metadata


def verify(n, j, shape, mark, radius, bits, shape_error):
    from flint import ctx
    vals, metadata = integrated_jets(n, j, shape, mark, radius, bits, shape_error)
    f, g, h = vals
    with ctx.workprec(bits):
        product = f*h
        if not product > 0 or not g**2 < product:
            raise ArithmeticError(f"No reverse Laguerre sign: {vals}")
        metadata["centered_laguerre_ratio"] = str(g**2/product)
    return metadata


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=int, required=True)
    parser.add_argument("--threshold", type=int, required=True)
    parser.add_argument("--shape", type=Fraction, required=True)
    parser.add_argument("--shape-radius", type=Fraction, default=Fraction(0))
    parser.add_argument("--mark", type=Fraction, required=True)
    parser.add_argument("--radius", type=Fraction, required=True)
    parser.add_argument("--bits", type=int, default=144)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not (2 <= args.threshold <= args.row and args.shape > 0
            and 0 <= args.shape_radius < args.shape and args.mark < 0
            and args.radius > 0 and args.bits >= 96):
        parser.error("Invalid parameters.")
    shape = int(args.shape) if args.shape.denominator == 1 else args.shape
    result = verify(args.row, args.threshold, shape, args.mark,
                    args.radius, args.bits, args.shape_radius)
    out = json.dumps(result, indent=2)+"\n"
    if args.output:
        args.output.write_text(out)
    print(out, end="")
