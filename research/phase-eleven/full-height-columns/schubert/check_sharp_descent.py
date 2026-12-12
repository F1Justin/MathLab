"""Exact finite checks for the sharp Schubert descent threshold."""
from fractions import Fraction as F
from math import comb, lcm

from check_all_rank_rows import contribution, linear, lower, strict
from check_forced_prefix import walk


def prefix(n, s):
    weights = [F(1)]
    for i in range(1, n-1):
        weights.append(weights[-1]*(s+i-1)/i)
    # walk strips the up-down factor and scales by 2^(n-2).
    d = linear(*((w, walk(n, i+1)) for i, w in enumerate(weights)))
    return linear((1, (0, 0)+d), (-1, d))


def marked(n, width):
    return linear(*((comb(width-1, j-1), contribution(n, j))
                    for j in range(1, min(n, width+1))))


def check(n, f, g, eigen):
    # lower() acts on an input scaled by 2^n. An old row uses 2^(n-1).
    assert lower(f, n) == linear((2*eigen, g))
    for weight in (1, 17):
        new = linear((1, walk(n, 0)), (weight, f))
        old = linear((n-2, walk(n-1, 0)), (weight*eigen, g))
        scale = lcm(*(v.denominator for v in new+old))
        new = tuple(int(v*scale) for v in new)
        old = tuple(int(v*scale) for v in old)
        strict(new, old, n)
        diff = linear((n-2, new), (-2, (0,)+old))
        assert sum(diff) == 0 and sum(diff[::2]) == 0
        # Exact division by x^2-1.
        rem = list(diff)
        for i in range(len(rem)-1, 1, -1):
            rem[i-2] += rem[i]
        assert rem[:2] == [0, 0]
        strict(old, tuple(rem[2:]), n-1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for n in range(3, 21):
        for s in (0, F(1, 3), 1, 4, n+2):
            check(n, prefix(n, s), prefix(n-1, s), n-1+s)
        for w in (1, 2, 5, n+2):
            check(n, marked(n, w), marked(n-1, w), n+w)
    print("Ranks 3..20: both lowering identities, sharp-endpoint strict "
          "interlacing, and the divided difference checked by exact arithmetic.")
