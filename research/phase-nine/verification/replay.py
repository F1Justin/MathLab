"""Reexecute the phase-nine mathematical checks against the stored certificates.

Python 3.12+ with python-flint 0.9.0 and SymPy 1.14.0. Use --full for the
large original rows and all-height certificate. Lean has a separate build entry.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
import argparse
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
import flint
import sympy

ROOT = Path(__file__).resolve().parents[1]


def jobs(full):
    tests = [
        ('fourier/check_separation.py',[],None),
        ('wt/check_boundary.py',[],'wt/boundary-result.json'),
        ('ordered/check_circle.py',[],None), ('verification/check_gamma_recurrence.py',[],None),
        ('elementary/check_reachable.py',['--through','120'],None),
        ('verification/check_reachable_scale.py',[],'verification/reachable-scale-result.json'),
        ('verification/check_power_deficits.py',[],'verification/power-deficits-check.json'),
        ('verification/independent_circle_fourier.py',[],'verification/circle-fourier-audit.json'),
        ('verification/check_mixed_excursions.py',[],None),
        ('schubert/check_two_flags.py',[],'schubert/two-flags-result.json'),
        ('schubert/check_central_masks.py',[],'schubert/central-masks-result.json'),
        ('schubert/check_tail_terms.py',[],'schubert/tail-terms-result.json'),
        ('ordered/certify_fold.py',[],'ordered/fold-certificate.json'),
        ('ordered/certify_pair_tube.py',[],'ordered/pair-tube-certificate.json'),
        ('ordered/certify_neighbour_gap.py',[],'ordered/neighbour-gap.json'),
        ('verification/check_fold_midpoints.py',[],'verification/fold-midpoints-result.json'),
        ('lean/egf_residual.py',[],'lean/egf-residual-result.json')]
    if full:
        tests += [
            ('schubert/check_outer_continuum.py',
             ['--first','2','--last','16','--strips','1','--mesh','256','--depth','3'],
             'schubert/outer-continuum-result.json'),
            ('schubert/check_two_cut_transition.py',['--mesh','32'],
             'schubert/two-cut-transition-result.json'),
            ('schubert/check_height_range.py',['--last','128'],'schubert/height-range-result.json'),
            ('schubert/check_finite.py',[],'schubert/finite-result.json'),
            ('schubert/check_bessel.py',[],'schubert/bessel-result.json'),
            ('verification/bessel_midpoint_audit.py',[],'verification/bessel-midpoint-result.json'),
            ('ordered/replay_ordinary_endpoint.py',[],'ordered/ordinary-neighbour.json'),
            ('ordered/certify_circle_perturbation.py',['--row','18420'],'ordered/circle-18420.json'),
            ('ordered/certify_circle_perturbation.py',[],'ordered/circle-neighbour.json')]
        for k in (1,250000,1000000,2000000,2349700,2500000):
            short=f'probes-{k}.json.gz' if k in (1,250000,1000000) else f'census-{k}-probes.json.gz'
            tests.append(('ordered/phase_probes.py',['--shape',str(k),'--verify','ordered/'+short],
                          f'ordered/census-{k}.json'))
    return tests


def check(test):
    path,args,reference=test
    cmd=[sys.executable,'-B',path,*args]
    begin=time.monotonic()
    proc=subprocess.run(cmd,cwd=ROOT,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),
                        stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    elapsed=round(time.monotonic()-begin,2)
    out=proc.stdout.strip()
    try:
        output=json.loads(out)
    except ValueError:
        output=out
    ok=proc.returncode==0
    if reference:
        ok=ok and (ROOT/reference).is_file() and output==json.loads((ROOT/reference).read_text())
    entry=dict(command=['python3','-B',path,*args],seconds=elapsed,exit=proc.returncode,
               accepted=ok,reference=reference)
    if reference and (ROOT/reference).is_file():
        entry['reference_sha256']=hashlib.sha256((ROOT/reference).read_bytes()).hexdigest()
    if not reference or not ok:
        entry['output']=output
    if not ok:
        entry['stderr']=proc.stderr[-3000:]
    return entry


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--jobs',type=int,default=1)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    if not __debug__ or args.jobs!=1:
        parser.error('Enable Python assertions and use exactly one worker.')
    records=[]
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures=[pool.submit(check,j) for j in jobs(args.full)]
        for f in as_completed(futures):
            item=f.result()
            print('PASS' if item['accepted'] else 'FAIL',' '.join(item['command'][2:]),
                  item['seconds'],flush=True)
            records.append(item)
    results=dict(date=datetime.now(timezone.utc).isoformat(),full_run=args.full,
                 python=platform.python_version(),python_flint=flint.__version__,sympy=sympy.__version__,
                 checks=sorted(records,key=lambda x:x['command']),all_passed=all(v['accepted'] for v in records))
    if args.output:
        args.output.write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n')
    if not results['all_passed']:
        raise SystemExit(1)


if __name__=='__main__':
    main()
