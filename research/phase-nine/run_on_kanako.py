"""Run one MathLab job on Kanako, under an enforced CPU, memory and swap budget."""
import argparse
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys

from compute_guard import GIB, MEMORY_CAP, MIN_HEADROOM, MIN_DISK, UNIT, require_kanako, require_worker


def resources(work):
    info = {v.split(':')[0]: int(v.split()[1])*1024 for v in Path('/proc/meminfo').read_text().splitlines()
            if v.startswith(('MemAvailable:', 'SwapFree:'))}
    lines = Path('/proc/pressure/memory').read_text().splitlines()
    full = next(s for s in lines if s.startswith('full '))
    return dict(available=info['MemAvailable'], swap_free=info['SwapFree'],
                memory_stall_10s=float(full.split()[1].split('=')[1]), disk_free=shutil.disk_usage(work).free)


def safe(sample, starting):
    reserve = MIN_HEADROOM + (MEMORY_CAP if starting else 0)
    return sample['available'] >= reserve and sample['disk_free'] >= MIN_DISK and sample['memory_stall_10s'] < 1.0


def worker(cmd, work):
    group = require_worker()
    if not safe(resources(work),True):
        raise SystemExit('Kanako headroom changed before job start.')
    env = dict(os.environ, TMPDIR=str(work), LEAN_NUM_THREADS='1', OMP_NUM_THREADS='1',
               OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', FLINT_NUM_THREADS='1',
               PYTHONDONTWRITEBYTECODE='1')
    print('enforced', json.dumps({name:(group/name).read_text().strip() for name in
          ('memory.max','memory.high','memory.swap.max','cpu.max','pids.max')}), flush=True)
    child = subprocess.Popen(cmd, env=env, start_new_session=True)
    try:
        while True:
            try:
                return child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                sample=resources(work)
                if not safe(sample,False):
                    print('Stopped for host resource headroom',json.dumps(sample),file=sys.stderr,flush=True)
                    return 75
    finally:
        if child.poll() is None:
            os.killpg(child.pid,signal.SIGTERM)
            try:
                child.wait(timeout=3)
            except subprocess.TimeoutExpired:
                os.killpg(child.pid,signal.SIGKILL)
                child.wait()
        print('peak_bytes', (group/'memory.peak').read_text().strip(),flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work',type=Path,required=True,help='scratch directory on the Kanako /data volume')
    parser.add_argument('--inside',action='store_true',help=argparse.SUPPRESS)
    parser.add_argument('command',nargs=argparse.REMAINDER)
    args=parser.parse_args()
    require_kanako()
    cmd=args.command[1:] if args.command[:1]==['--'] else args.command
    if not cmd:
        parser.error('A command after -- is required.')
    work=args.work.resolve()
    if Path('/data') not in work.parents or not work.is_dir():
        parser.error('Use an existing scratch directory on /data.')
    if args.inside:
        return worker(cmd, work)
    sample=resources(work)
    print('kanako_before',json.dumps(sample),flush=True)
    if not safe(sample,True):
        raise SystemExit('Kanako needs 6 GiB available RAM, 20 GiB free disk, and low current memory pressure.')
    unit=['systemd-run','--user','--quiet','--wait','--pipe','--collect','--unit='+UNIT,
          '--property=MemoryHigh=1536M','--property=MemoryMax=2G','--property=MemorySwapMax=0',
          '--property=CPUQuota=100%','--property=TasksMax=32','--property=Nice=10',
          '--property=OOMPolicy=kill','--property=KillMode=control-group','--property=RuntimeMaxSec=2h',
          '--working-directory='+os.getcwd()]
    for name in ('PATH','PYTHONPATH','LEAN_PATH','VIRTUAL_ENV'):
        if name in os.environ:
            unit.append('--setenv='+name+'='+os.environ[name])
    return subprocess.run(unit+[sys.executable,str(Path(__file__).resolve()),'--inside','--work',str(work),'--',*cmd]).returncode


if __name__=='__main__':
    sys.exit(main())
