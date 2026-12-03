#!/usr/bin/env python3
"""Generate explicit kernel-checkable algebra proofs from the H=4 certificate."""
import json
from fractions import Fraction as F
from math import comb
from pathlib import Path
root=Path(__file__).resolve().parents[1]
c=json.loads((root/'schubert/height4-certificate.json').read_text())

def lit(a):
    a=F(a)
    return str(a.numerator) if a.denominator==1 else f'({a.numerator} / {a.denominator} : ℝ)'
def poly(a,v='s'):
    return ' + '.join(f'({lit(x)}) * {v} ^ {i}' for i,x in enumerate(a) if x) or '0'
lines=['import Mathlib.Basic.Real.Basic','import Mathlib.Tactic.Ring','import Mathlib.Tactic.Positivity','import Mathlib.Tactic.Linarith','',
'/-! Exact positivity of all four H=4 group numerators for every real n≥7.',
'Generated from height4-certificate.json. Every identity is checked by ring;',
'every sign follows from ordered-field arithmetic. No native_decide is used.',
'This file certifies the algebraic positivity component; the Motzkin/Jacobi',
'reduction and ranks 5,6 are proved in the accompanying mathematical note. -/','',
'namespace MathLab.PhaseEight.HeightFour','']
for g in c['groups']:
    j=g['group']
    for k,a in enumerate(g['integer_rows_in_m']):
        name=f'coefficient_{j}_{k}'
        lines += [f'def {name} (s : ℝ) : ℝ := {poly(a)}','',
          f'theorem {name}_pos (s : ℝ) (hs : 0 ≤ s) (ht : s ≤ 1) : 0 < {name} s := by',
          '  unfold '+name,'  by_cases half : s ≤ 1 / 2']
        for idx,betas in enumerate(g['bernstein_halves'][k]):
            beta=list(map(F,betas));low=min(beta)
            u='(2 * s)' if idx==0 else '(2 * s - 1)'
            v='(1 - 2 * s)' if idx==0 else '(2 - 2 * s)'
            diff=' + '.join(f'({lit((b-low)*comb(3,i))}) * {u} ^ {i} * {v} ^ {3-i}' for i,b in enumerate(beta) if b>low) or '0'
            lines += [('  · have hu : 0 ≤ '+u+' := by linarith'),
                     ('    have hv : 0 ≤ '+v+' := by linarith'),
                     f'    have h : 0 ≤ ({poly(a)}) - ({lit(low)}) := by',
                     f'      rw [show ({poly(a)}) - ({lit(low)}) = {diff} by ring]',
                     '      positivity','    linarith']
        lines+=['']
    lines += [f'def numerator_{j} (m s : ℝ) : ℝ := '+ ' + '.join(f'm ^ {k} * coefficient_{j}_{k} s' for k in range(4)),'',
          f'theorem numerator_{j}_pos (m s : ℝ) (hm : 0 ≤ m) (hs : 0 ≤ s) (ht : s ≤ 1) :',
          f'    0 < numerator_{j} m s := by']
    for k in range(4):lines +=[f'  have h{k} := coefficient_{j}_{k}_pos s hs ht']
    lines += [f'  unfold numerator_{j}','  positivity','',f'#print axioms numerator_{j}_pos','']
lines+=['end MathLab.PhaseEight.HeightFour','']
(root/'lean/HeightFourPositivity.lean').write_text('\n'.join(lines))
