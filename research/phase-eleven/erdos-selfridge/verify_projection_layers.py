"""Generate a checker splitting each relevant prime-power residue independently."""
from pathlib import Path

def main():
    s=Path('verify_projection_residues.cpp').read_text()
    s=s[:s.index('    // For each prime, partition')]
    s=s.replace('#include <iostream>','#include <iostream>\n#include <fstream>')
    s=s.replace('int omit=0;', 'int omit=0, paid=-1;\n        Int tritPower=0;')
    s=s.replace('Int b=needed==15 && !cond.omit ? root_fee(i,blocks[g]) : S;', '''Int b=S;
                if(needed==15 && (cond.paid<0 || !(item[i].sup>>cond.paid&1)))
                    b=root_fee(i,blocks[g]);''')
    s=s.replace('    // When charging a common residue class externally, do not reuse any fees.',
                '    // The paid prime cannot be charged a second time.')
    s=s.replace('        Int result=std::min(ceiling,subset(fixed));','''        Int raw=subset(fixed);
        if(cond.tritPower && fixed && !(fixed>>real)) {
            Int d=combined[fixed].d, p=cond.tritPower;
            if(d%9) {
                Int den=d%3 ? 3*p : p, num=d%3 ? 2*(p-3) : p-3;
                raw=static_cast<Int>((static_cast<Wide>(raw)*num+den-1)/den);
            }
        }
        Int result=std::min(ceiling,raw);''')
    print(s,end='')
    print(Path('projection_layers.inc').read_text(),end='')

if __name__=='__main__':
    main()
