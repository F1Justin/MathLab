"""Exact exclusions for continuous retiming of the five affine rosters.

All units below are scaled times. The reference point has index n.
An upper bound D[i][j] is on delay[j] - delay[i].
"""
from fractions import Fraction
from hashlib import sha256
import json
from math import lcm
from pathlib import Path


SOURCE = Path(__file__).resolve().parents[1]/"verification/runner/tight-58-to-62.json"
DIGEST = "c1040942b15ea1ee36e95f0384918b25d56b4f30b432dd1b3629398b00620892"
FACTORS = {58: Fraction(21, 20), 59: Fraction(1),
           60: Fraction(1), 61: Fraction(1), 62: Fraction(1)}


def tighten(D, i, j, c):
    """Insert x[j]-x[i] <= c. Reuse unchanged rows and columns."""
    if D[i][j] <= c:
        return D
    if D[j][i]+c < 0:
        raise ArithmeticError("inconsistent branch passed to closure")
    result = D.copy()
    columns = [t for t in range(len(D)) if c+D[j][t] < D[i][t]]
    for k, row in enumerate(D):
        left = row[i]+c
        if left >= row[j]:
            continue
        result[k] = row.copy()
        for t in columns:
            result[k][t] = min(row[t], left+D[j][t])
    return result


def build(data):
    n = data["n"]
    p, mult, z = n+1, n+1, FACTORS[n]
    speeds, phases = zip(*data["runners"])
    assert len(set(speeds)) == len(speeds) == n and min(speeds) > 0
    phases = [p*Fraction(u) for u in phases]
    L = lcm(64, z.denominator, *(u.denominator for u in phases))*lcm(*speeds)
    P = p*L
    radius = [L//v for v in speeds]
    widths = [int(z*d) for d in radius]+[0]
    arcs = [(p*d, int(s*d), d) for s, d in zip(phases, radius)]
    assert all(d*z == w and s*d == off
               for s, (_, off, d), w in zip(phases, arcs, widths))
    right = [(i, k*period-off+d) for i, (period, off, d) in enumerate(arcs)
             for k in range(speeds[i])]
    tests = right + [(i, r-2*radius[i]) for i, r in right]
    tests += [(n, k*L//2) for k in range(2*p)]
    tests += [(n, k*P//64) for k in range(1, 64, 2)]
    if n in (59, 60):
        tests += [(n, t) for i, r in right
                  for t in (r+widths[i], r-2*radius[i]-widths[i])]

    def alternatives(i, r):
        # A moving test is at its own open boundary, so j=i cannot help.
        choices = []
        for j, (period, off, d) in enumerate(arcs):
            if j == i:
                continue
            w = widths[i]+widths[j]
            a = (r+off+period//2) % period - period//2
            if abs(a)+w < d:
                return None
            # All lifts with -d-w < a+k*period < d+w, including wraparound.
            first = (-d-w-a)//period+1
            last = (d+w-a-1)//period
            for k in range(first, last+1):
                b = a+k*period
                choices.append((j, mult*(b-d)+1, mult*(b+d)-1))
        return tuple(choices)

    clauses = {}
    for i, r in tests:
        opts = alternatives(i, r)
        # Dropping a whole test is safe. Never drop an option in a retained test.
        cap = 6
        if n == 60 or (n == 59 and i == n):
            cap = 4 if i < n else 3
        if opts is not None and len(opts) <= cap:
            clauses[i, opts] = r % P
    D = [[mult*(w+v) if i != j else 0 for j, v in enumerate(widths)]
         for i, w in enumerate(widths)]
    return speeds, P, D, sorted(clauses, key=lambda c: len(c[1]))


def check(data):
    n = data["n"]
    speeds, P, D, clauses = build(data)
    visited = leaves = 0

    def score(i, choices, D):
        # Only used to select a test, never to prune an alternative.
        total = {59: 1000, 60: 1}.get(n, 100)*P*len(choices)
        for j, lo, hi in choices:
            span = min(hi, D[i][j])-max(lo, -D[j][i])
            if n == 58:
                vi = speeds[i] if i < n else 10**7
                total += span*vi*speeds[j]//(vi+speeds[j])
            elif n == 59:
                total += span
            else:
                total += span*speeds[j]
        return total

    def refute(D, pending):
        nonlocal visited, leaves
        visited += 1
        keep = []
        best = None
        for i, opts in pending:
            possible = []
            for j, lo, hi in opts:
                if D[i][j] < lo or -D[j][i] > hi:
                    continue
                if lo <= -D[j][i] and D[i][j] <= hi:
                    break
                possible.append((j, lo, hi))
            else:
                if not possible:
                    leaves += 1
                    return True
                if len(possible) == 1:
                    j, lo, hi = possible[0]
                    D = tighten(tighten(D, i, j, hi), j, i, -lo)
                    continue
                keep.append((i, opts))
                s = score(i, possible, D)
                if best is None or s < best[0]:
                    best = s, i, possible
        if not keep:
            return False
        if len(keep) < len(pending):
            return refute(D, keep)
        _, i, options = best
        for j, lo, hi in options:
            child = tighten(tighten(D, i, j, hi), j, i, -lo)
            if not refute(child, keep):
                return False
        return True

    if not refute(D, clauses):
        raise ArithmeticError(("unresolved", n))
    print(f"n={n} width={FACTORS[n]/(n+1)} tests={len(clauses)} "
          f"visits={visited} contradictions={leaves} excluded", flush=True)


if __name__ == "__main__":
    if not __debug__ or sha256(SOURCE.read_bytes()).hexdigest() != DIGEST:
        raise RuntimeError("Require assertions and the exact five input configurations")
    cases = json.loads(SOURCE.read_text())["cases"]
    assert [c["n"] for c in cases] == list(FACTORS)
    for case in cases:
        check(case)
