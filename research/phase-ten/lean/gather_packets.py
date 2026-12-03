"""Attach the kernel results to one pair of actual coefficient tapes.

All proofs are applications of existing checked theorems by definitional
equality. The generator computes no coefficient, convolution or real sign.
"""
from pathlib import Path
import argparse

BLOCKS = 288
MULTIPLIERS = 23
CHUNK = 8
NAMESPACE = 'MathLab.PhaseTen.Packets'


def emit(folder, name, imports, body):
    text = ''.join(f'import {dep}\n' for dep in imports)
    text += f'\nnamespace {NAMESPACE}\nset_option maxRecDepth 4096\n'
    text += body + f'\nend {NAMESPACE}\n'
    path = folder / f'{name}.lean'
    if not path.exists() or path.read_text() != text:
        path.write_text(text)


def lookup(name, item_type, values, fallback):
    text = f'def {name} : Nat → {item_type}\n'
    for index, value in enumerate(values):
        text += f'  | {index} => {value}\n'
    return text + f'  | _ => {fallback}\n'


def generate(folder):
    empty = '⟨[], []⟩'
    tapes = []
    for start in range(0, BLOCKS, CHUNK):
        chunk = start // CHUNK
        ids = list(range(start, min(start + CHUNK, BLOCKS)))
        name = f'TapeBank{chunk}'
        emit(folder, name, [f'Tape{i}' for i in ids],
             lookup(f'tapePart{chunk}', 'Packet', [f'p{i}' for i in ids], empty))
        tapes.append(name)
    bank = lookup('tapePart', 'Nat → Packet', [f'tapePart{i}' for i in range(len(tapes))],
                  f'fun _ => {empty}')
    bank += f'def actualTape (b : Nat) := tapePart (b/{CHUNK}) (b%{CHUNK})\n'
    kernel = lookup('kernelTape', 'List Int', [f'kInput{i}' for i in range(MULTIPLIERS)], '[]')
    kernel += lookup('markTape', 'List Int', [f'uInput{i}' for i in range(MULTIPLIERS)], '[]')
    emit(folder, 'Row18420KernelBank', ['PacketFamily', 'KernelInput'], kernel)
    emit(folder, 'Row18420Banks', ['Row18420KernelBank', *tapes], bank)
    rows = []
    for start in range(0, BLOCKS, CHUNK):
        ids = list(range(start, min(start + CHUNK, BLOCKS)))
        chunk = start // CHUNK
        name = f'RowGroup{chunk}'
        body = (f'theorem rowGroup{chunk} (j : Nat) (hj : j < {len(ids)}) :\n'
                f'    acceptedAt ({start}+j) actualTape kernelTape = true := by\n'
                '  match j with\n')
        for j, i in enumerate(ids):
            body += f'  | {j} => exact checked{i}\n'
        body += f'  | j+{len(ids)} => omega\n#print axioms rowGroup{chunk}\n'
        emit(folder, name, ['Row18420Banks', *(f'Check{i}' for i in ids)], body)
        rows.append(name)
    # Split on the block itself. No theorem about Nat division is needed in
    # the final proof and the kernel never reduces a numerical check a second time.
    body = (f'theorem allRowPackets (b : Nat) (hb : b < {BLOCKS}) :\n'
            '    acceptedAt b actualTape kernelTape = true := by\n  match b with\n')
    for i in range(BLOCKS):
        body += f'  | {i} => exact rowGroup{i//CHUNK} {i%CHUNK} (by decide)\n'
    body += f'  | b+{BLOCKS} => omega\n#print axioms allRowPackets\n'
    emit(folder, 'Row18420AllPackets', rows, body)
    body = (f'theorem allInputPackets (b : Nat) (hb : b < {MULTIPLIERS}) :\n'
            '    MathLab.PhaseTen.Input.good (b*64) (kernelTape b) (markTape b) = true := by\n'
            '  match b with\n')
    for i in range(MULTIPLIERS):
        body += f'  | {i} => exact inRange{i}\n'
    body += f'  | b+{MULTIPLIERS} => omega\n#print axioms allInputPackets\n'
    emit(folder, 'Row18420AllInputs', ['Row18420KernelBank', *(f'InputCheck{i}' for i in range(MULTIPLIERS))],
         body)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    args = parser.parse_args()
    if not (args.folder / 'Check287.lean').is_file():
        parser.error('Generate the full row input first')
    generate(args.folder)
