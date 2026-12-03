"""Small-height free one-column margins used in the mixed-tail estimates."""

import json
from pathlib import Path
import sys

NINE = Path(__file__).resolve().parents[2] / "phase-nine"
sys.path.insert(0, str(NINE))
from compute_guard import require_worker

if __name__ == "__main__":
    require_worker()

sys.path.insert(0, str(NINE / "schubert"))
from check_height_range import positive
from flint import fmpq, fmpq_poly


def certify():
    x = fmpq_poly([0, 1])
    y = (x*x-1)/4
    b = x*x+y
    one = fmpq_poly([1])
    forward = [one, x]
    reverse = [fmpq_poly([]), one]
    totals = [fmpq_poly([]) for _ in range(3)]
    leaves = checks = depth = 0
    for h in range(2, 22):
        forward.append(((2*h+1)*x*forward[-1]-(h-1)*forward[-2])/(h+2))
        reverse.append(2*x*reverse[-1]-reverse[-2])
        first = forward[h]-x*forward[h-1]
        two = forward[h]-b*forward[h-2]
        both = first-y*forward[h-2]
        increments = [(one, first), (one, first), (fmpq_poly([]),fmpq_poly([]))]
        if h >= 3:
            increments[1] = (one+2*b, first+two)
            increments[2] = (one+2*y, both)
        for group, (drift, mask) in enumerate(increments):
            term = mask*reverse[h]
            if term[0] != 0:
                raise ArithmeticError(("missing removable factor", h, group))
            totals[group] += drift+term.right_shift(1)
            if h < 3:
                continue
            margin = totals[group]-fmpq(h,8)
            if any(margin[i] for i in range(1, len(margin), 2)):
                raise ArithmeticError(("unexpected parity", h, group))
            squared = fmpq_poly(margin.coeffs()[::2])
            count, levels = positive(squared.numer())
            leaves += count
            depth = max(depth, levels)
            checks += 1
    return {"first_heights":[3,21], "groups":3, "lower_bound":"H/8",
            "checks":checks, "positive_leaves":leaves, "maximum_depth":depth}


if __name__ == "__main__":
    print(json.dumps(certify()))
