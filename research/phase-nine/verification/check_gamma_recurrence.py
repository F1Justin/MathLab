"""Compare the full-row PDE with the first-block recurrence over exact rationals."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ordered'))
from gamma_rows import gamma_row
from flint import ctx, fmpq

def verify():
    if not __debug__:raise RuntimeError('Run with assertions enabled.')
    ctx.prec=144
    count=0
    for kappa in (1,2,17,2000000):
        for j in range(2,10):
            rows=[[Q(1)]]
            for n in range(1,27):
                out=[Q(0)]*(1+n//j)
                for r in range(1,n+1):
                    w=comb(n-1,r-1)+Q(comb(n-1,r),kappa)
                    for k,a in enumerate(rows[n-r]):
                        out[k+int(r>=j)]+=w*a
                q=gamma_row(n,j,kappa)
                assert q.degree()==len(out)-1
                for i,a in enumerate(out):
                    assert q[i].contains(fmpq(a.numerator,a.denominator))
                    assert q[i].rel_accuracy_bits()>100
                    count+=1
                rows.append(out)
    print('exact first-block coefficients enclosed:',count)

if __name__=='__main__':
    verify()
