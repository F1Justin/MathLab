"""Replay the unordered endpoint of the disconnected-shape theorem from the published archive."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import sys
sys.dont_write_bytecode=True
from collections import deque
from pathlib import Path
import argparse
import json
from math import ceil
from flint import arb,arb_poly,ctx
from phase_probes import propose,count_real_lower,point

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    repo=Path(__file__).resolve().parents[3]
    archive=repo/'papers/editions/large-blocks/large-blocks-reproduction.zip'
    sys.path.insert(0,str(archive)+'/research/phase-four/partitions/nine')
    from prefix_graeffe import next_row
    ctx.prec=6800
    n=18421
    rows=deque([arb_poly([1])],maxlen=9)
    for m in range(n):
        rows.append(next_row(rows,m))
    p=rows[-1]
    probes,disks,stage=propose(p)
    assert not disks and count_real_lower(p,probes)==p.degree()==2046
    # U(1/kappa,-r)-P(-r) is bounded in absolute value by
    # n(n-1)*P(+r)/kappa whenever kappa >= n(n-1).
    # Each comparison below is made in the original row with outward rounding.
    exponent=(n*(n-1)).bit_length()
    worst_probe=None
    for ab in probes:
        r=point(ab)
        lhs=abs(p(-r))
        rhs=n*(n-1)*p(r)
        assert lhs>0 and rhs>0
        if not arb(2)**exponent*lhs>rhs:
            guess=max(exponent+1,ceil(float((rhs/lhs).log()/arb(2).log())))
            while not arb(2)**guess*lhs>rhs:
                guess+=1
            exponent=guess
            worst_probe=ab
    result=json.dumps({'row':n,'threshold':9,'inverse_shape':0,
                       'dyadic_original_row_probes':len(probes),
                       'simple_negative_roots':p.degree(),
                       'proposal_Graeffe_stage':stage,'precision_bits':ctx.prec,
                       'all_real_for_kappa_at_least_2_to_power':exponent,
                       'last_worst_dyadic_probe':worst_probe},indent=2)+'\n'
    if args.output:args.output.write_text(result)
    print(result,end='')
