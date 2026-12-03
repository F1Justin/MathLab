"""Emit a small, reproducible, guarded integer-packet equality for Lean."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse

from generate_row_replay import build


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=int, default=256)
    parser.add_argument("--bits", type=int, default=128)
    args = parser.parse_args()
    if args.row < 1 or args.bits < 0:
        parser.error("row must be positive and precision nonnegative")
    tape, _ = build(args.row, args.bits)
    payload = max(u.bit_length() for row in tape for _, u in row)+1
    levels = (len(tape[-1])-1).bit_length()
    # The returned Lean term checks the actual adequacy of both widths.
    width = payload+256
    lo = ",".join(str(x) for x, _ in tape[-1])
    hi = ",".join(str(x) for _, x in tape[-1])
    print(f"""import PackedRows
namespace MathLab.PhaseNine.PackedReplay
open MathLab.PhaseNine.PackedRows
set_option maxHeartbeats 0
set_option maxRecDepth 1000000

theorem guarded_packet : row {args.row} {args.bits} {width} {levels} {payload} =
    some ⟨ofDigits {width} [{lo}], ofDigits {width} [{hi}]⟩ := by decide +kernel

#print axioms guarded_packet
end MathLab.PhaseNine.PackedReplay""")


if __name__ == "__main__":
    main()
