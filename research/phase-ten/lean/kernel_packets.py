"""Emit ordinary Lean numerals and pure-kernel checks for packed row blocks.

The signed input integers are proposals. The generated theorems establish
arithmetic on these very integers, independently of Python multiplication.
"""
import os
from pathlib import Path

BLOCK, N = 64, 18420


def literal(z):
    return ('-' if z < 0 else '') + '0x' + format(abs(z), 'x')


def lean_list(values):
    return '[\n' + ',\n'.join(literal(int(z)) for z in values) + '\n]'


def split(values):
    for off in range(0, len(values), BLOCK):
        chunk = list(values[off:off+BLOCK])
        yield chunk + [0] * (BLOCK-len(chunk))


def write_inputs(out, k, ell, p, r):
    out.mkdir(parents=True, exist_ok=True)
    center, radius = list(split(p)), list(split(r))
    ks, us = list(split(k)), list(split(ell))
    common = ('\nnamespace MathLab.PhaseTen.Packets\n'
              'set_option maxRecDepth 4096\n'
              'set_option exponentiation.threshold 3100000\n')
    close = '\nend MathLab.PhaseTen.Packets\n'
    # Permit a small representative kernel run before emitting a full replay.
    raw = os.environ.get('MATHLAB_PACKET_SELECTION')
    selected = sorted(set(map(int,raw.split(',')))) if raw else list(range(len(center)))
    if not all(0 <= b < len(center) for b in selected):
        raise ValueError('block outside row')
    needed = sorted({j for b in selected for j in range(max(0,b-len(ks)),b+1)})
    for j in needed:
        src = ('import ConvolutionPackets\n' + common +
               f'def p{j} : Packet := ⟨{lean_list(center[j])}, {lean_list(radius[j])}⟩\n' +
               f'def v{j} : Int := encode p{j}.center\n' +
               f'def r{j} : Int := encode p{j}.radius\n' + close)
        (out/f'Tape{j}.lean').write_text(src)
    for h, (a, u) in enumerate(zip(ks, us)):
        ktext = 'import ConvolutionPackets\n'+common+(
                  f'def kInput{h} : List Int := {lean_list(a)}\n'
                  f'def uInput{h} : List Int := {lean_list(u)}\n'
                  f'def k{h} : Int := encode kInput{h}\n'
                  f'def a{h} : Int := encode (kInput{h}.map fun v => Int.ofNat v.natAbs)\n')
        (out/f'Multiplier{h}.lean').write_text(ktext+close)
    (out/'KernelInput.lean').write_text(''.join(f'import Multiplier{h}\n' for h in range(len(ks))))
    for b in selected:
        ids = range(max(0,b-len(ks)), b+1)
        imports = 'import KernelInput\n' + ''.join(f'import Tape{j}\n' for j in ids)
        def diag(n, family, coeff):
            return ' + '.join(f'{family}{h}*{coeff}{n-h}' for h in range(min(n+1,len(ks)))) or '0'
        text = imports+common
        for d, coeff, fam in [('c','v','k'),('e','r','a')]:
            text += f'def {d}D{b} : Int := {diag(b,fam,coeff)}\n'
            text += f'def {d}P{b} : Int := {diag(b-1,fam,coeff)}\n'
        text += (f'theorem checked{b} : checkBlock {b} p{b} cD{b} cP{b} eD{b} eP{b} = true := by\n'
                 f'  decide +kernel\n#print axioms checked{b}\n')
        (out/f'Check{b}.lean').write_text(text+close)
    return selected
