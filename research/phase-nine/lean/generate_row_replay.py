"""Emit an untrusted segmented row tape and independent Lean kernel checks.

Run from a checkout using the pinned Lean libraries. The generated module
imports RowBoxes. For a small replay, use the defaults; --row and --bits
also accept the large-row parameters. Explicit tapes grow quadratically
in the row count, while the integer_row.cpp implementation uses nine rows.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse
from math import comb


def build(n, bits):
    tape = [[(1, 1)]]
    exponents = [0]
    fac = 1
    for m in range(n):
        fac *= m+1
        exponent = max(exponents[-1], fac.bit_length()-3*(m+1)-bits, 0)
        base = exponents[max(0, m-8)]
        lag = min(m, 8)
        weights = [comb(m, h) << (exponents[m-h]-base) for h in range(lag+1)]
        out = []
        for k in range((m+1)//9+1):
            low = high = 0
            for h, w in enumerate(weights):
                idx = k-(h == 8)
                old = tape[m-h]
                if 0 <= idx < len(old):
                    if h == 0:
                        w *= k+1
                    low += w*old[idx][0]
                    high += w*old[idx][1]
            out.append((low >> (exponent-base), -((-high) >> (exponent-base))))
        exponents.append(exponent)
        tape.append(out)
    return tape, exponents


def jet_at(row, p, q):
    def mul(b):
        l, u = sorted((p*b[0], p*b[1]))
        return l//q, -((-u)//q)
    def add(a, b):
        return a[0]+b[0], a[1]+b[1]
    v = d = h = (0, 0)
    for b in reversed(row):
        h, d, v = add(add(d, d), mul(h)), add(v, mul(d)), add(b, mul(v))
    return v, d, h


def lean_box(b):
    return "⟨%d,%d⟩" % b


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=int, default=48)
    parser.add_argument("--bits", type=int, default=8)
    parser.add_argument("--block", type=int, default=12)
    args = parser.parse_args()
    n = args.row
    if n < 1 or args.bits < 0 or args.block <= 0:
        parser.error("row and block must be positive and precision nonnegative")
    tape, es = build(n, args.bits)
    print("""import RowBoxes
namespace MathLab.PhaseNine.RowReplay
open MathLab.PhaseNine MathLab.PhaseNine.Rows
open PartitionCounterexample Polynomial
set_option maxHeartbeats 0
set_option maxRecDepth 1000000
""")
    print("def tape : Array (Array Box) := #[")
    print(",\n".join("  #["+ ",".join(map(lean_box, row)) +"]" for row in tape))
    print("]")
    print("def E (n : ℕ) : ℕ := (#["+ ",".join(map(str, es)) +"] : Array ℕ).getD n 0")
    print("""def common (m : ℕ) := E (m-8)
def B (n k : ℕ) : Box := if k ≤ n/9 then (tape[n]!).getD k (.point 0) else .point 0
""")
    segments = []
    for start in range(0, n, args.block):
        length = min(args.block, n-start)
        print(f"theorem chunk{start} : checkBlock E common B {start} {length} = true := by decide +kernel")
        segments.append((start, length))
    print(f"""private theorem bounds : (List.range {n}).all (fun m =>
  decide (common m ≤ E (m+1)) && (List.range 9).all (fun h =>
  decide (common m ≤ E (m-h)))) = true := by decide +kernel

theorem certified_row (k : ℕ) : (B {n} k).Contains (scaled E {n} k) := by
  apply checked_prefix {n} (n:={n}) (base:=common) (by
    intro m hm
    exact of_decide_eq_true (Bool.and_eq_true_iff.mp
      (List.all_eq_true.mp bounds m (List.mem_range.mpr hm))).1) (by
    intro m hm h hh
    have hr := (Bool.and_eq_true_iff.mp
      (List.all_eq_true.mp bounds m (List.mem_range.mpr hm))).2
    exact of_decide_eq_true (List.all_eq_true.mp hr h (List.mem_range.mpr hh)))
    (by decide +kernel) (by norm_num [B,tape,Box.Contains,Box.point])
  · intro m hm""")
    for start, length in segments:
        print(f"    by_cases h{start} : m < {start+length}")
        print(f"    · have h := row_of_checked_block chunk{start} (i:=m-{start}) (by omega)")
        print(f"      simpa only [show {start}+(m-{start}) = m by omega] using h")
    print("""    omega
  · intro m _ k hk
    simp [B, Nat.not_le_of_lt hk, Box.Contains, Box.point]
  · omega
""")
    v, d, h = jet_at(tape[-1], -60293, 125000)
    print(f"def terminal := jetAt (-60293) 125000 ((List.range {n//9+1}).map (B {n}))")
    pairs = [("value", v), ("first", d), ("second", h)]
    goal = " ∧\n   ".join(f"terminal.{name}.lo = {b[0]} ∧ terminal.{name}.hi = {b[1]}"
                          for name, b in pairs)
    print(f"theorem terminal_boxes : {goal} := by decide +kernel")
    if max(abs(d[0]), abs(d[1]))**2 < min(x*y for x in v for y in h):
        print(f"""theorem target_not_splits : ¬ (polynomial (coefficients {n})).Splits := by
  apply row_not_splits (p:=-60293) (q:=125000) (by decide) certified_row
  decide +kernel
#print axioms target_not_splits""")
    print("#print axioms certified_row\n#print axioms terminal_boxes\nend MathLab.PhaseNine.RowReplay")


if __name__ == "__main__":
    main()
