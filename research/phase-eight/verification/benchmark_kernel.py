#!/usr/bin/env python3
"""Bounded kernel-only recurrence benchmarks; does not certify row 18420."""
import json,os,shutil,subprocess,time
from pathlib import Path
root=Path(__file__).resolve().parents[1]
formal=root.parents[1]/'formal'
lake=os.environ.get('MATHLAB_LAKE') or shutil.which('lake')
if not lake:
    raise SystemExit('Set MATHLAB_LAKE to the lake executable, or add Lean 4.35.0 to PATH.')
results=[]
for n in (32,64,128):
    file=root/'lean'/f'KernelProbe{n}.lean'
    file.write_text('import MathLab.PartitionCounterexample.Arithmetic\nset_option maxRecDepth 100000\nset_option maxHeartbeats 10000000\nnamespace PhaseEightKernelProbe\ntheorem row_test : PartitionCounterexample.rowFails '+str(n)+' = false := by decide +kernel\n#print axioms row_test\nend PhaseEightKernelProbe\n')
    t=time.perf_counter()
    try:
        run=subprocess.run([str(lake),'env','lean',str(file)],cwd=formal,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=30)
        result={'n':n,'elapsed_seconds':round(time.perf_counter()-t,3),'returncode':run.returncode,'output':run.stdout}
    except subprocess.TimeoutExpired as e:
        result={'n':n,'elapsed_seconds':30,'status':'timeout','output':(e.stdout or b'').decode() if isinstance(e.stdout,bytes) else e.stdout}
    results.append(result)
    print(json.dumps(result),flush=True)
    if result.get('status')=='timeout' or result.get('returncode',0)!=0:break
(root/'lean'/'kernel-benchmark.json').write_text(json.dumps(results,indent=2)+'\n')
