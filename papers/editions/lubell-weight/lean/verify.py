"""Build the listed modules from source, in order, without using project oleans."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
os.environ.update(LEAN_NUM_THREADS='1', LC_ALL='C', NO_COLOR='1')

def require(condition, detail):
    if not condition:
        raise SystemExit(detail)

def query(*args):
    return subprocess.check_output(args, text=True).strip()

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

require(sys.argv[1:] in ([], ['--kernels']), 'Usage: python3 verify.py [--kernels]')
version = query('lean', '--version')
print(version, flush=True)
require('version 4.36.0,' in version, 'Use the pinned toolchain')
packages = ROOT/'.lake'/'packages'
deps = []
for dep in json.loads((ROOT/'lake-manifest.json').read_text())['packages']:
    checkout = packages/dep['name']
    require(query('git', '-C', str(checkout), 'rev-parse', 'HEAD') == dep['rev'], dep['name'])
    deps.append(str(checkout/'.lake'/'build'/'lib'/'lean'))
    print(dep['name'], dep['rev'])
require(not query('git', '-C', str(packages/'mathlib'), 'diff', '--name-only',
                  'HEAD', '--', 'Mathlib', 'Mathlib.lean'), 'Modified Mathlib checkout')
names = Path('Modules.txt').read_text().splitlines()
actual = {p.relative_to(ROOT).with_suffix('').as_posix() for p in ROOT.rglob('*.lean')
          if '.lake' not in p.parts}
require(len(names) == len(set(names)) and set(names) == actual, 'Unexpected or absent module')
expected = Path('Axioms.txt').read_text().splitlines()
require(len(expected) == len(set(expected)) and len(expected) >= 27, 'Missing axiom targets')
allowed = '[propext, Classical.choice, Quot.sound]'
bad = re.compile(r'\b(sorry|admit|axiom|native_decide|unsafe|implemented_by|extern|run_tac|run_cmd)\b|#eval\b')
results = []
with tempfile.TemporaryDirectory(prefix='check-lubell-') as objects:
    env = dict(os.environ, LEAN_PATH=os.pathsep.join([objects]+deps))
    print('Fresh output directory. No project files in the dependency search path.')
    for module in names:
        src = Path(module+'.lean')
        require(not bad.search(src.read_text()), 'Disallowed construct in '+module)
        print(digest(src), src.as_posix(), flush=True)
        out = Path(objects)/(module+'.olean')
        out.parent.mkdir(exist_ok=True, parents=True)
        run = subprocess.run(['lean','-j1','--tstack=131072','-DwarningAsError=true',
                              '-o',str(out),str(src)],env=env,stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT,text=True)
        print(run.stdout,end='',flush=True)
        require(run.returncode == 0 and out.is_file(), 'Compilation failed for '+module)
        for line in run.stdout.splitlines():
            match = re.fullmatch(r"'([^']+)' depends on axioms: (.+)",line)
            require(match is not None and match[2] == allowed, 'Unexpected diagnostic or axioms')
            results.append(match[1])
    require(results == expected, 'Incorrect axiom report list')
    if sys.argv[1:] == ['--kernels']:
        obj = Path(objects)
        out = obj/'proof.ndjson'
        print('Exporting the dependency closure of', len(results), 'declarations.', flush=True)
        with out.open('wb') as stream:
            subprocess.run(['leanexport', 'Verify', 'CheckMirror', '--', *expected],
                           env=env, stdout=stream, check=True)
        with out.open('rb') as f:
            print(f.readline().decode().strip())
            h = hashlib.sha256()
            f.seek(0)
            for chunk in iter(lambda: f.read(1024 * 1024), b''):
                h.update(chunk)
        print(h.hexdigest(), 'proof.ndjson', flush=True)
        replay = subprocess.run(['lake', 'check', '--paranoid', '--from-export', str(out)],
                                 env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                 text=True)
        print(replay.stdout.replace(str(out), 'proof.ndjson'), end='', flush=True)
        require(replay.returncode == 0 and replay.stdout.count('kernel accepts the solution') == 6,
                'Incomplete six-kernel replay')
print('Verified',len(names),'modules and',len(results),'axiom reports.')
