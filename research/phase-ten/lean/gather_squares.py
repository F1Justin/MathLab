"""Connect the already checked endpoint blocks by polynomial identities.

The identities for symmetric diagonals are proved with 23 indeterminate
words. The actual 15,872-bit digits are never multiplied a second time.
"""
import argparse
from pathlib import Path

from gather_packets import emit, lookup


def symmetric(target):
    terms = []
    for i in range(23):
        j = target - i
        if i <= j < 23:
            first = '2*' if i != j else ''
            terms.append(f'{first}v {i}*v {j}')
    return ' + '.join(terms) or '0'


def expanded(target):
    terms = []
    for i in range(min(target + 1, 23)):
        j = target - i
        terms.append(f'v {i}*' + (f'v {j}' if j < 23 else '0'))
    return ' + '.join(terms) or '0'


def generate(folder):
    names = [f'Square{b}' for b in range(46)]
    emit(folder, 'Row18420SquareBank', ['PositiveFamily', *names],
         lookup('squareTape', 'List Int', [f'sInput{b}' for b in range(46)], '[]'))
    syms = []
    for start in range(0, 46, 8):
        name = f'SymbolicSquares{start//8}'
        text = ''
        for b in range(start, min(start+8, 46)):
            rhs = symmetric(b)
            text += (f'theorem symmetricSquare{b} (v : Nat → Int) :\n'
                     f'    squareDiagonal {b} v = {rhs} := by\n'
                     f'  change {expanded(b)} = {rhs}\n  ring\n')
        emit(folder, name, ['PositiveFamily','Mathlib.Tactic.Ring'], text)
        syms.append(name)
    group_names = []
    for lo in range(0, 46, 8):
        group = lo//8
        name = f'CheckedSquares{group}'
        size = min(8, 46-lo)
        text = (f'theorem checkedSquares{group} (j : Nat) (hj : j<{size}) :\n'
                f'    checkedSquare ({lo}+j) squareTape markTape = true := by\n'
                '  match j with\n')
        for j in range(size):
            b = lo+j
            prev = f', symmetricSquare{b-1}' if b else ''
            words = '(fun i => encodePositive (markTape i))'
            text += (f'  | {j} =>\n'
                     f'    change squareBlock (squareTape {b}) (squareDiagonal {b} {words}) '
                     + (f'(squareDiagonal {b-1} {words}) ' if b else '0 ')
                     + '= true\n'
                     f'    rw [symmetricSquare{b}{prev}]\n    exact square{b}\n')
        text += f'  | j+{size} => omega\n'
        deps = ['Row18420SquareBank','Row18420KernelBank',syms[group]]
        if group:
            deps.append(syms[group-1])
        emit(folder, name, deps, text)
        group_names.append(name)
    text = ('theorem allSquarePackets (b : Nat) (hb : b<46) :\n'
            '    checkedSquare b squareTape markTape = true := by\n  match b with\n')
    for b in range(46):
        text += f'  | {b} => exact checkedSquares{b//8} {b%8} (by decide)\n'
    text += '  | b+46 => omega\n#print axioms allSquarePackets\n'
    emit(folder, 'Row18420AllSquares', group_names, text)
    text = ('def lastCenters (b : Nat) := backwards (actualTape (287-b)) (actualTape (286-b))\n'
            'theorem finalDEq : finalD = sumTerms (fun b => dot (markTape b) (lastCenters b)) 23 := rfl\n'
            'theorem finalHEq : finalH = sumTerms (fun b => dot (squareTape b) (lastCenters b)) 46 := rfl\n'
            '#print axioms finalDEq\n#print axioms finalHEq\n')
    emit(folder, 'Row18420DotProducts', ['Row18420Banks','Row18420Terminal','Row18420SquareBank'], text)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    args = parser.parse_args()
    if not (args.folder/'Square45.lean').is_file():
        parser.error('Generate all square packets before gathering their identities')
    generate(args.folder)
