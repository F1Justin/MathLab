"""Build the research modules on Kanako and their owning project dependencies from source.

Run under run_on_kanako.py with the project-pinned Lean binary and a populated
mathlib checkout. All modules and optional tape segments compile sequentially.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse
from contextlib import nullcontext
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
FORMAL = HERE.parents[2]/'formal'
GROUP = Path('MathLab/PartitionCounterexample')
PROJECT = [GROUP/(name+'.lean') for name in ('Arithmetic','Recurrence','RealZeroTests','Horner')]
RESEARCH = ['RoundedBoxes','PartitionBridge','RowBoxes','PackedDigits','PackedRows','ScalarResidual','ScalarBridge','GammaHorner','MarkedScalar','MarkedJets','OriginalJet','Row18420Amplification']


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean',default=shutil.which('lean') or 'lean')
    parser.add_argument('--mathlib',type=Path,help='source checkout with populated .lake/build/lib/lean')
    parser.add_argument('--checkpoints',type=Path,help='retain successfully built modules in this Kanako run directory')
    parser.add_argument('--replay',type=int,help='also generate and kernel-check a segmented row tape')
    parser.add_argument('--bits',type=int,default=128)
    parser.add_argument('--block',type=int,default=32)
    args=parser.parse_args()
    version=subprocess.check_output([args.lean,'--version'],text=True).strip()
    print(version,flush=True)
    if 'version 4.35.0,' not in version:
        raise SystemExit('The research project pins Lean 4.35.0')
    if args.checkpoints:
        folder=args.checkpoints.resolve()
        if Path('/data') not in folder.parents:
            parser.error('Keep checkpoints on the Kanako /data volume.')
        folder.mkdir(parents=True,exist_ok=True)
    workspace=nullcontext(folder) if args.checkpoints else tempfile.TemporaryDirectory(prefix='mathlab-nine-lean-')
    with workspace as tmp:
        out=Path(tmp)
        libs=[out]
        if args.mathlib:
            lake=args.mathlib/'.lake'
            libs += [lake/'build/lib/lean', *sorted((lake/'packages').glob('*/.lake/build/lib/lean'))]
            if args.mathlib.parent.name == 'packages':
                libs += sorted(args.mathlib.parent.glob('*/.lake/build/lib/lean'))
        existing=os.environ.get('LEAN_PATH')
        env=dict(os.environ,LEAN_PATH=os.pathsep.join([*map(str,libs)]+([existing] if existing else [])))
        chain=hashlib.sha256(version.encode()+(FORMAL/'lake-manifest.json').read_bytes())
        def compile_at(root,path):
            chain.update(path.as_posix().encode())
            chain.update((root/path).read_bytes())
            fingerprint=chain.hexdigest()
            olean=out/path.with_suffix('.olean')
            olean.parent.mkdir(parents=True,exist_ok=True)
            receipt=olean.with_suffix('.receipt.json')
            if args.checkpoints and receipt.exists() and olean.exists():
                saved=json.loads(receipt.read_text())
                if saved.get('source_chain')==fingerprint and saved.get('object_sha256')==hashlib.sha256(olean.read_bytes()).hexdigest():
                    print(path.as_posix(),'verified checkpoint',flush=True)
                    print(saved['output'],end='',flush=True)
                    return
            print(path.as_posix(),flush=True)
            result=subprocess.run([args.lean,'-j1','--root='+str(root),'-o',str(olean),str(root/path)],
                           cwd=root,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            print(result.stdout,end='',flush=True)
            result.check_returncode()
            if args.checkpoints:
                evidence=dict(source_chain=fingerprint,object_sha256=hashlib.sha256(olean.read_bytes()).hexdigest(),output=result.stdout)
                new=receipt.with_suffix('.tmp')
                new.write_text(json.dumps(evidence)+'\n')
                new.replace(receipt)
        for path in PROJECT:
            compile_at(FORMAL,path)
        for module in RESEARCH:
            compile_at(HERE,Path(module+'.lean'))
        if args.replay is not None:
            source=out/'RowReplay.lean'
            with source.open('w') as f:
                subprocess.run([sys.executable,'-B',str(HERE/'generate_row_replay.py'),
                                '--row',str(args.replay),'--bits',str(args.bits),
                                '--block',str(args.block)],stdout=f,check=True)
            compile_at(out,Path(source.name))

if __name__=='__main__':
    run()
