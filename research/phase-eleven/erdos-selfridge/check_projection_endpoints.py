"""List every residual partition and certify its two trit inequalities."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from sys import argv

import verify_projection_layers

SCALE = 10**9
RESERVE = F(261417073,SCALE)
SHORTENED = F(25,27)-F(708924144,SCALE)


def emit():
    buf=StringIO()
    with redirect_stdout(buf):
        verify_projection_layers.main()
    src=buf.getvalue()
    assert src.count('if(final<=12)')==1
    print(src.replace('if(final<=12)','if(final>0)'),end='')


def check(cap_path, transcript):
    rows=[tuple(F(int(x),SCALE) for x in line.split()) for line in cap_path.read_text().splitlines()]
    assert len(rows)==15 and rows[1][0]==F(3,2)
    assert rows[1][2]<=F(142857143,SCALE)
    rows=dict(zip((3,7,11,13),rows[:4]))
    patterns={}
    for q,r in ((11,13),(13,11)):
        other=rows[q][2]+F(2,9)*rows[r][0]/r
        short=F(3,28)+F(2,27)+other
        long=rows[7][2]+other
        assert short < F(1,4) < RESERVE
        assert long < F(211,1000) < SHORTENED
        print("q",q,"r",r,"short fee",short,"long fee",long)
        for a in (7,21):
            for b in (q,3*q):
                patterns[frozenset((a,b,27,9*r))]=q

    found={11:0,13:0}
    lines=transcript.read_text().splitlines()
    for line in lines[:-1]:
        parts=line.split(" | ")
        assert len(parts)==5 and parts[0]=='survives' and parts[1]=='3'
        groups=[frozenset(map(int,g.split())) for g in parts[2:]]
        matches=[patterns[g] for g in groups if g in patterns]
        assert len(matches)==1, line
        found[matches[0]]+=1
    assert lines[-1].split()[:2]==["all","12763"]
    assert lines[-1].split()[-2:]==["remaining","16"]
    assert found=={11:8,13:8}
    print("split threshold",SHORTENED,"patterns",found,"remaining 0")


if __name__=='__main__':
    if len(argv)==1:
        emit()
    else:
        check(Path(argv[1]),Path(argv[2]))
