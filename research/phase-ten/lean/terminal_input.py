"""Emit concrete kernel witnesses for the marking square and the endpoint jets."""
from kernel_packets import BLOCK, N, lean_list, split


def write_terminal(out, ell):
    from flint import fmpz_poly
    us=list(split(ell))
    exact=list(fmpz_poly(ell)**2)
    exact.extend([0]*(2*len(us)*BLOCK-len(exact)))
    square=list(split(exact))
    common='\nnamespace MathLab.PhaseTen.Packets\nset_option maxRecDepth 4096\n'
    close='\nend MathLab.PhaseTen.Packets\n'
    def write(name,imports,body):
        text=''.join(f'import {dep}\n' for dep in dict.fromkeys(imports))
        (out/(name+'.lean')).write_text(text+common+body+close)
    for b in range(len(us)):
        write(f'LongWord{b}',['EndpointPackets',f'Multiplier{b}'],
              f'def w{b} : Int := encodePositive uInput{b}\n')
        write(f'InputCheck{b}',['MultiplierChecks',f'Multiplier{b}'],
              f'theorem inRange{b} : MathLab.PhaseTen.Input.good {b*BLOCK} kInput{b} uInput{b} = true := by decide +kernel\n'
              f'#print axioms inRange{b}\n')
    def diag(b):
        parts=[]
        for i in range(len(us)):
            j=b-i
            if i<=j<len(us):
                parts.append(('2*' if i!=j else '')+f'w{i}*w{j}')
        return ' + '.join(parts) or '0'
    nblock=N//BLOCK
    ends=[]
    for b, values in enumerate(square):
        words=sorted({i for n in (b-1,b) for i in range(len(us)) if 0<=n-i<len(us)})
        imports=['EndpointPackets',*(f'LongWord{i}' for i in words)]
        write(f'Square{b}',imports,
              f'def sInput{b} : List Int := {lean_list(values)}\n'
              f'def sD{b} : Int := {diag(b)}\ndef sPrev{b} : Int := {diag(b-1)}\n'
              f'theorem square{b} : squareBlock sInput{b} sD{b} sPrev{b} = true := by decide +kernel\n'
              f'#print axioms square{b}\n')
        part=nblock-b
        imports=[f'Square{b}',f'Tape{part}',f'Tape{part-1}']
        if b<len(us):
            imports.append(f'Multiplier{b}')
        body=f'def back{b} := backwards p{part} p{part-1}\n'
        body+=f'def jet2b{b} := dot sInput{b} back{b}\n'
        if b<len(us):
            body+=f'def jet1b{b} := dot uInput{b} back{b}\n'
        write(f'Jet{b}',imports,body)
        ends.append(f'Jet{b}')
    sums=lambda term,ents: ' + '.join(f'{term}{i}' for i in range(len(ents)))
    write('Row18420Terminal',ends,
          f'def finalP : Int := p{nblock}.center[52]!\n'
          f'def finalD : Int := {sums("jet1b",us)}\n'
          f'def finalH : Int := {sums("jet2b",square)}\n'
          'theorem terminal18420 : terminal finalP finalD finalH = true := by decide +kernel\n'
          '#print axioms terminal18420\n')
