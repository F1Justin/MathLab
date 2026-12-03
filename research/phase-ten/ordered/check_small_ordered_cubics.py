"""Integer discriminants for the cubic rows of ordered set partitions."""
import argparse
import json
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'phase-nine'))
from compute_guard import require_worker


def finite_rows():
    require_worker()
    evidence = []
    for j in range(2, 12):
        rows = [[1, 0, 0, 0]]
        for n in range(1,4*j):
            row = [0, 0, 0, 0]
            for size in range(1,n+1):
                # Specify the first block of the ordered tuple of blocks.
                weight = comb(n,size)
                mark = int(size>=j)
                for k in range(4-mark):
                    row[k+mark] += weight*rows[n-size][k]
            rows.append(row)
            if n < 3*j:
                continue
            a,b,c,d = row
            disc = b*b*c*c - 4*a*c**3 - 4*b**3*d - 27*a*a*d*d + 18*a*b*c*d
            if disc <= 0 or min(row) <= 0:
                raise ArithmeticError((n,j,row,disc))
            evidence.append(dict(n=n,j=j,coefficients=row,discriminant=disc))
    return dict(rows=len(evidence),thresholds=[2,11],
                minimum_discriminant=min(v['discriminant'] for v in evidence),evidence=evidence)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args=parser.parse_args()
    report=finite_rows()
    s=json.dumps(report,indent=2)+'\n'
    if args.output:
        args.output.write_text(s)
    else:
        print(s,end='')
