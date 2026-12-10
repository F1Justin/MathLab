"""Generate data or narrow the root checker to the established 25/75 cell."""

from fractions import Fraction as F
from pathlib import Path
from sys import argv

from prepare_no45_absorbed_roots import COUNTS
from prepare_no45_calibrated_roots import calibrated_costs
from prepare_no45_eight_ternary_tail import GEOMETRIES, SCALE, ceil, reserve
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_no45_fourteen_without_five_fifteen import price
from verify_no45_seven_group_shape import envelope


PROFILES = ((4,1,3),(4,2,2),(5,0,3),(5,1,2),(5,2,1))
MODES = ("no-deep7","deep7-split")


def replace_once(text, before, after):
    assert text.count(before) == 1
    return text.replace(before,after)


def checker(path, mode):
    source = path.read_text()
    source = replace_once(source,"for (int p25 : {0,3})","for (int p25 : {0})")
    source = replace_once(source,"for (int p75 : {0,1,3,4,5})","for (int p75 : {4})")
    if mode == "deep7-split":
        line = "            if (group==0 && !first_anchor(cell)) continue;"
        source = replace_once(source,line,line+"\n"
            "            if (group==shape_.prime+shape_.comp && (ordinary_[0] & mark) && cell==4) continue;")
    print(source,end="")


def data(path, mode):
    ranks = calibrated_costs(path)
    prime,composite = cofactor_types(12)
    cofactor = cofactor_weights(25)
    deep = sorted((w/3**j for w in cofactor for j in range(1,7)),reverse=True)
    assert deep[0] == F(1,14) > deep[1]
    assert deep[3] > max(cofactor[-1]/3,cofactor[0]/3**7)
    assert prime[:5] == [w for w,_,_ in ranks[:5]]
    if mode == "no-deep7":
        deep = deep[1:]
    cap,low,high = GEOMETRIES["no243"]
    table = [envelope(ranks,p,cap,5) for p in (low,high)]
    for p,rows in zip((low,high),table):
        for j in range(2):
            rows[j] = [price(*ranks[j],s,l,p,cap) for s,l in COUNTS]
    print(low.numerator,low.denominator,high.numerator,high.denominator,
          int(SCALE*reserve(cap,low)),int(SCALE*reserve(cap,high)))
    print(len(PROFILES))
    for p,c,d in PROFILES:
        print(p,c,d)
        print(*(ceil(w) for w in prime[:p]+composite[:c]+deep[:d]))
        for rows in table:
            for row in rows[:p]:
                print(*(ceil(w) for w in row))


if __name__ == "__main__":
    if len(argv) != 4 or argv[1] not in ("checker","data") or argv[3] not in MODES:
        raise SystemExit("expected checker or data, input path, and no-deep7 or deep7-split")
    (checker if argv[1] == "checker" else data)(Path(argv[2]),argv[3])
