"""Kernel-check requested modules and their generated prerequisites, serially.

Preserve each successful module with a fingerprint of its own source, Lean
version and input modules so an interrupted block leaves earlier ones usable.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'phase-nine'))
from compute_guard import require_worker


def main():
    require_worker()
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean',required=True)
    parser.add_argument('--dir',type=Path,required=True)
    parser.add_argument('--phase-nine-objects',type=Path)
    parser.add_argument('--mathlib',type=Path)
    parser.add_argument('--memory-mb',type=int,
                        help='Lean runtime allocation budget inside the host cgroup')
    parser.add_argument('modules',nargs='+')
    args=parser.parse_args()
    if args.memory_mb is not None and args.memory_mb <= 0:
        parser.error('Lean requires a positive memory budget')
    version=subprocess.check_output([args.lean,'--version'],text=True).strip()
    if 'version 4.35.0,' not in version:
        raise SystemExit('Requires the owning project toolchain, Lean 4.35.0')
    folder=args.dir.resolve()
    if Path('/data') not in folder.parents:
        raise SystemExit('Keep generated modules on Kanako /data')
    print(version,flush=True)
    paths=[folder]
    if args.phase_nine_objects:
        paths.append(args.phase_nine_objects.resolve())
    if args.mathlib:
        lib=args.mathlib.resolve()
        paths.append(lib/'.lake/build/lib/lean')
        paths.extend(sorted(lib.parent.glob('*/.lake/build/lib/lean')))
        paths.extend(sorted((lib/'.lake/packages').glob('*/.lake/build/lib/lean')))
    paths.extend(Path(v) for v in os.environ.get('LEAN_PATH','').split(os.pathsep) if v)
    env=dict(os.environ, LEAN_PATH=os.pathsep.join(map(str,paths)))
    memo={}
    def build(name):
        if name in memo:
            return memo[name]
        source=folder/(name+'.lean')
        if (HERE/(name+'.lean')).exists():
            source=HERE/(name+'.lean')
        data=source.read_bytes()
        key=hashlib.sha256(version.encode()+data)
        for dep in re.findall(rb'^import ([A-Za-z0-9_.]+)$',data,re.M):
            dep=dep.decode()
            if (folder/(dep+'.lean')).exists() or (HERE/(dep+'.lean')).exists():
                key.update(build(dep).encode())
            else:
                relative=Path(*dep.split('.')).with_suffix('.olean')
                prior=next((p/relative for p in paths if (p/relative).is_file()),None)
                if prior:
                    with prior.open('rb') as stream:
                        key.update(hashlib.file_digest(stream,'sha256').digest())
        stamp=key.hexdigest()
        receipt=folder/(name+'.receipt.json')
        obj=folder/(name+'.olean')
        if obj.is_file() and receipt.is_file():
            prior=json.loads(receipt.read_text())
            if prior['input']==stamp and prior['object']==hashlib.sha256(obj.read_bytes()).hexdigest():
                memo[name]=stamp
                if name in args.modules:
                    print(name,'verified checkpoint',prior['output'],flush=True)
                return stamp
        begin=time.monotonic()
        budget=['-M',str(args.memory_mb)] if args.memory_mb else []
        result=subprocess.run([args.lean,'-j1',*budget,'--root='+str(source.parent),'-o',str(obj),str(source)],
                              env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        if result.stdout or not name.startswith('Tape'):
            print(name,round(time.monotonic()-begin,2),'seconds',result.stdout.strip(),flush=True)
        result.check_returncode()
        item=dict(input=stamp,object=hashlib.sha256(obj.read_bytes()).hexdigest(),output=result.stdout)
        receipt.with_suffix('.tmp').write_text(json.dumps(item))
        receipt.with_suffix('.tmp').replace(receipt)
        memo[name]=stamp
        return stamp
    for name in args.modules:
        build(name)


if __name__=='__main__':
    main()
