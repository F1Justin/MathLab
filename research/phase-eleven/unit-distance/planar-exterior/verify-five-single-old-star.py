"""Check a single-old-contact hub and four independent leaves."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
arcs = run_path(str(HERE / "verify-exterior-contact-arcs.py"))
exact = run_path(str(HERE / "finish-unit-circle-cover.py"))
SCALE = 343
MODES = ("third_layer", "fourth_layer", "outside_localization")


def add(a, b):
    return tuple(x+y for x,y in zip(a,b))


def scale(factor, row):
    return tuple(factor*x for x in row)


def module_hubs(geo):
    groups = defaultdict(list)
    for leaf in sorted(geo.fourth):
        for step in geo.unit:
            center = leaf+step
            if len(geo.contacts.get(center, ())) == 1:
                groups[center].append(leaf)
    for center, leaves in sorted(groups.items()):
        if len(leaves) >= 4:
            yield geo.unpack(center), geo.contacts[center][0], leaves


def fourth_layer_hubs(geo):
    seed = geo.seed
    for k in (-4, 4):
        for j in range(42):
            # Coordinates in this construction are first scaled by 7^4.
            step = seed.multiply(seed.delta_power_numerator(k), seed.power(j))
            offsets = []
            for r in range(1,7):
                difference = seed.difference(step, seed.multiply(step,seed.power(6*r)))
                assert all(x%7 == 0 for x in difference)
                offsets.append(geo.ext.packed(tuple(x//7 for x in difference)))
            for old, index in geo.old.items():
                leaves = [old+d for d in offsets if old+d in geo.fourth]
                if len(leaves) >= 4:
                    center = add(geo.points[index], scale(Fraction(1,7),step))
                    yield center,index,leaves


def in_localization(point):
    for a in point:
        d = Fraction(a).denominator
        while d%7 == 0:
            d //= 7
        if d != 1:
            return False
    return True


def exterior_hubs(geo):
    seed = geo.seed
    leaves = sorted(geo.fourth)
    points = [*geo.points, *(geo.unpack(p) for p in leaves)]
    chords = arcs["signatures"](seed)
    opposite = scale(4*SCALE**2,seed.power(0))
    chord_residues,roots,first,second = arcs["modular_inputs"](points,{*chords,opposite})
    prime = arcs["PRIME"]
    old_count = len(geo.points)
    checked = set()

    def inspect(row):
        if row in checked:
            return
        checked.add(row)
        if in_localization(row):
            return
        point = tuple(map(Fraction,row))
        if any(a.denominator%prime == 0 for a in point):
            indices = list(range(len(points)))
        else:
            a,b = (arcs["evaluate"](point,r) for r in roots)
            indices = [i for i in range(old_count) if (a-first[i])*(b-second[i])%prime == SCALE**2]
            if not indices:
                return
            possible = [i for i in range(old_count,len(points))
                        if (a-first[i])*(b-second[i])%prime == SCALE**2]
            if len(possible) < 4:
                return
            indices.extend(possible)
        recovered = exact["contacts"](point,[points[i] for i in indices],seed.squared_modulus)
        true = [indices[i] for i in recovered]
        old = [i for i in true if i<old_count]
        eligible = [leaves[i-old_count] for i in true if i>=old_count]
        if len(old)==1 and len(eligible)>=4:
            return point,old[0],eligible

    for i in range(old_count,len(points)):
        p = points[i]
        a,b = first[i],second[i]
        for j in range(i+1,len(points)):
            if (a-first[j])*(b-second[j])%prime not in chord_residues:
                continue
            q = points[j]
            d = seed.difference(q,p)
            D = seed.squared_modulus(d)
            if D == opposite:
                found = inspect(scale(Fraction(1,2),add(p,q)))
                if found:
                    yield found
            if D in chords:
                # For any matching direction, these are the two intersections.
                step = seed.multiply(d,min(chords[D]))
                for point in (add(p,step),seed.difference(q,step)):
                    found = inspect(point)
                    if found:
                        yield found


def independent_fours(leaves, directions):
    leaves = sorted(leaves)
    later = [tuple(j for j in range(i+1,len(leaves)) if leaves[j]-leaves[i] not in directions)
             for i in range(len(leaves))]
    sets = list(map(set,later))
    for i, others in enumerate(later):
        if len(others)<3:
            continue
        for j in others:
            allowed = sorted(sets[i] & sets[j])
            for k,l in combinations(allowed,2):
                if l in sets[k]:
                    yield leaves[i],leaves[j],leaves[k],leaves[l]


def star_support(palettes, old, full):
    active = full
    for row in palettes:
        active &= row.nonempty
    if not active:
        return 0
    result = 0
    for colour in range(5):
        forbidden = old[colour]
        for row in palettes:
            forbidden |= row.singleton[colour]
        result |= active & ~forbidden
    return result


def audit(geo, modes, census, gap_limit):
    tested = {}
    gaps = []
    complete = []
    generators = dict(zip(MODES,(module_hubs,fourth_layer_hubs,exterior_hubs)))
    for mode in modes:
        stats = Counter()
        print(f"Starting {mode}",flush=True)
        for center,old,leaves in generators[mode](geo):
            stats["hubs_with_four_leaves"] += 1
            had_star = False
            for four in independent_fours(leaves,geo.unit):
                stats["independent_stars"] += 1
                had_star = True
                if census:
                    continue
                support = star_support([geo.palette(x) for x in four],geo.rows[old],geo.full)
                if support:
                    continue
                gaps.append({"mode":mode,"scale":SCALE,"center":exact["q_out"](center),
                             "only_old_neighbor":old,"leaves":[geo.unpack(x) for x in four],
                             "leaf_contacts":[geo.contacts[x] for x in four]})
                if gap_limit and len(gaps)>=gap_limit:
                    break
            if had_star:
                stats["hubs_with_independent_star"] += 1
            if gap_limit and len(gaps)>=gap_limit:
                break
        tested[mode] = dict(stats)
        print(json.dumps({"mode":mode,"counts":tested[mode],"gaps":len(gaps)},sort_keys=True),flush=True)
        if gap_limit and len(gaps)>=gap_limit:
            break
        complete.append(mode)
    return {"mode_counts":tested,"complete":complete,"bank":len(geo.bank),"gaps":gaps,"census":census}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--only",choices=MODES,action="append")
    parser.add_argument("--gap-limit",type=int,default=32)
    parser.add_argument("--census",action="store_true")
    parser.add_argument("--expect-closed",action="store_true")
    args = parser.parse_args()
    assert args.gap_limit>=0 and not (args.census and args.expect_closed)
    f = run_path(str(args.source/"new-terminal-frontier.py"))
    geo = f["Geometry"](args.source,args.inputs,[])
    assert len(geo.fourth)==5426
    modes = list(dict.fromkeys(args.only)) if args.only else list(MODES)
    result = audit(geo,modes,args.census,args.gap_limit)
    args.output.write_text(json.dumps(result,sort_keys=True)+"\n")
    if args.expect_closed:
        assert result["complete"]==modes and not result["gaps"]


if __name__ == "__main__":
    main()
