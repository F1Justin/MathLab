"""Execution boundary for the active MathLab research worktree."""
import platform
import socket
from pathlib import Path

GIB = 1024**3
MEMORY_CAP = 2 * GIB
MIN_HEADROOM = 4 * GIB
MIN_DISK = 20 * GIB
UNIT = 'mathlab-phase-nine.service'


def require_kanako():
    if platform.system() != 'Linux' or socket.gethostname().split('.')[0].lower() != 'kanako':
        raise SystemExit('MathLab heavy computation runs on Kanako. The Mac is for editing and remote monitoring.')


def require_worker():
    require_kanako()
    entries = Path('/proc/self/cgroup').read_text().splitlines()
    names = [s.split('::',1)[1] for s in entries if s.startswith('0::')]
    if len(names) != 1 or UNIT not in Path(names[0]).parts:
        raise SystemExit('Start this computation with run_on_kanako.py so the kernel enforces its resource limits.')
    group = Path('/sys/fs/cgroup') / names[0].lstrip('/')
    try:
        high = int((group/'memory.high').read_text())
        cap = int((group/'memory.max').read_text())
        swap = int((group/'memory.swap.max').read_text())
        quota, period = map(int,(group/'cpu.max').read_text().split())
        tasks = int((group/'pids.max').read_text())
    except (OSError, ValueError) as exc:
        raise SystemExit('Cannot verify the active kernel limits.') from exc
    if not (0 < high <= 1536*1024**2 and high <= cap <= MEMORY_CAP and swap == 0 and
            0 < quota <= period and 0 < tasks <= 32):
        raise SystemExit('The active cgroup exceeds the research resource limits.')
    return group
