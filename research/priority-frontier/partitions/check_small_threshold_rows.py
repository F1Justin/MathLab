"""Verify every root and every strict row comparison for a fixed small threshold."""

import argparse
from collections import deque
from math import comb
from pathlib import Path
import sys

from flint import fmpz_poly

source = Path(__file__).resolve()
library = source.parents[2] / 'partitions'
if not (library / 'bracket_interlacing.py').is_file():
    library = source.parents[3] / 'snapshot' / 'research' / 'partitions'
sys.path.insert(0, str(library))
from bracket_interlacing import certify, isolate_seed, predict


def verify(j, last):
    rows = deque([fmpz_poly([1])], maxlen=j)
    points = deque(maxlen=2*j)
    history = deque(maxlen=j)
    for n in range(last):
        cur = rows[-1]
        new = cur + cur.derivative().left_shift(1)
        for h in range(1, min(j-2, n)+1):
            new += comb(n, h)*rows[-1-h]
        if n >= j-1:
            new += comb(n, j-1)*rows[-j].left_shift(1)
        rows.append(new)
        size = n+1
        assert new.degree() == size//j
        if size < j:
            continue
        if len(points) < 2*j or new.degree() < 12:
            roots, bounds = isolate_seed(new)
        else:
            guess = predict(points[0], points[j], new.degree())
            roots, bounds, _ = certify(new, guess)
        for lag, old in enumerate(reversed(history), 1):
            if len(bounds) == len(old):
                assert all(a[1] < b[0] for a,b in zip(old, bounds)), (size, lag)
                assert all(b[1] < a[0] for a,b in zip(old[1:], bounds)), (size, lag)
            else:
                assert len(bounds) == len(old)+1
                assert all(b[1] < a[0] and a[1] < c[0]
                           for a,b,c in zip(old, bounds, bounds[1:])), (size, lag)
        points.append(roots)
        history.append(bounds)
    print('threshold', j, 'all rows through', last, 'strictly interlaced for lags 1 through', j)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('threshold', type=int, choices=range(5,9))
    parser.add_argument('last', type=int, nargs='?', default=2000)
    args = parser.parse_args()
    verify(args.threshold, args.last)
