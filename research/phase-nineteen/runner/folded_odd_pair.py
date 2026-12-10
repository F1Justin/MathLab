"""Find two odd runners that strictly complete an even runner core."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import json
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-eleven/runner"))
from verify_cover import gaps


def supercore(n, rule, delta):
    if rule == "truncated" and n >= 64:
        raise ValueError("the truncated rule requires n < 64")
    top = 192 if rule == "long" else 2*n
    phases = {v: Fraction(0) for v in range(2, top+1, 2)}
    if rule == "truncated":
        phases[128] = delta
    if rule != "even":
        shifted = (12, 24, 48, 96) if rule == "long" else (12, 24, 48)
        phases.update((v, (1+delta)/2) for v in shifted)
        phases.update((v, -delta) for v in (16, 64))
    return sorted(phases.items())


def support_index(tracks, radius, depth, target_denominator):
    """Index uncovered intervals and endpoint ties by their surviving cover masks."""
    phase_unit = lcm(radius.denominator, target_denominator, *(p.denominator for _,p in tracks))
    unit = phase_unit*lcm(*(v for v,_ in tracks))
    events = defaultdict(int, {0: 0, unit: 0})
    zero_cover = 0
    width = int(radius*phase_unit)
    for i, (v, phase) in enumerate(tracks):
        pos = int((phase % 1)*phase_unit)
        bit = 1 << i
        if min(pos, phase_unit-pos) < width:
            zero_cover |= bit
        multiplier = unit // (v*phase_unit)
        for k in range(v+2):
            a = max(0, (k*phase_unit-pos-width)*multiplier)
            b = min(unit, (k*phase_unit-pos+width)*multiplier)
            if a < b:
                events[a] ^= bit
                events[b] ^= bit
    indexed = defaultdict(list)
    if zero_cover.bit_count() <= depth:
        indexed[zero_cover].append((0,0))
    active = 0
    prev = 0
    for point,toggled in sorted(events.items()):
        if prev < point and active.bit_count() <= depth:
            indexed[active].append((prev,point))
        strict = active & ~toggled
        if 0 < point < unit and strict.bit_count() <= depth:
            indexed[strict].append((point,point))
        active ^= toggled
        prev = point
    assert active == 0
    return unit, indexed


def residual(index, removed):
    spans = []
    subset = removed
    while subset:
        spans.extend(index[subset])
        subset = (subset-1) & removed
    spans.extend(index[0])
    merged = []
    for left,right in sorted(spans):
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], right))
        else:
            merged.append((left,right))
    return sorted(merged, key=lambda span: (span[0]-span[1], span[0]))


def phase_and_parity(required, v, width, unit):
    first,last = required[0]
    lo,hi = -v*first-width, -v*last+width
    if lo >= hi:
        return None
    parity = 0
    for j,(a,b) in enumerate(required[1:],1):
        lower,upper = -v*a-width, -v*b+width
        index = (lo-upper)//unit+1
        lo = max(lo, lower+index*unit)
        hi = min(hi, upper+index*unit)
        if lo >= hi:
            return None
        parity |= (index & 1) << j
    # The folded phase is (lo+hi)/(2*unit) and the original phase is half of it.
    return parity, Fraction(lo+hi, 4*unit), Fraction(hi-lo, 4*unit)


def completion(required, radius, unit, work_cap, *, all_pairs=False):
    if not required:
        return [[(1, Fraction(0), Fraction(1,2)), (3, Fraction(0), Fraction(1,2))]], not all_pairs
    width = int(2*radius*unit)
    a,b = required[0]
    if a < b:
        cap = (2*width-1)//(b-a)
        speeds = range(1, min(cap,work_cap)+1, 2)
        complete = cap <= work_cap
        lift_period = 0
    else:
        period = lcm(*(Fraction(a,unit).denominator for a,b in required))
        lift_period = 2*period
        speeds = range(1, min(lift_period,work_cap)+1, 2)
        complete = lift_period <= work_cap
    phases = defaultdict(list)
    matches = []
    for v in speeds:
        result = phase_and_parity(required,v,width,unit)
        if result is None:
            continue
        parity,phase,halfwidth = result
        flipped = v,phase+Fraction(1,2),halfwidth
        if lift_period:
            return [[(v,phase,halfwidth), (v+lift_period,*flipped[1:])]], not all_pairs
        if phases[parity] and not all_pairs:
            return [[phases[parity][0], flipped]], True
        matches.extend([other, flipped] for other in phases[parity])
        phases[parity].append((v,phase,halfwidth))
    return matches, complete


def opposite_contacts_exclude(core, pair, n, halfwidth):
    """Exclude the box if only the two original contacting even bands can meet it."""
    radius = Fraction(1,n+1)
    meeting = radius/2
    boxes = [(v,p,halfwidth) for v,p in core] + pair
    moved_time = halfwidth/(2*n)
    if 2*moved_time + halfwidth >= 1-2*radius:
        return False
    for t,ending,starting in ((meeting,2,2*n),(Fraction(1,2)-meeting,2*n,2)):
        assert ending*t % 1 == radius
        assert starting*t % 1 == 1-radius
        for v,phase,width in boxes:
            if v in (ending,starting):
                continue
            place = (v*t+phase) % 1
            if min(place,1-place)-width-v*moved_time < radius:
                return False
    return True


def exact_cover(tracks, target):
    assert len(tracks)==len({v for v,_ in tracks})
    # All band endpoints at the target lie on this common time lattice.
    denominator = lcm(target.denominator, *(p.denominator for _,p in tracks))
    denominator *= lcm(*(v for v,_ in tracks))
    guaranteed_loss = min(target/2, Fraction(1,4*denominator))
    loss = target/2
    while loss > guaranteed_loss:
        radius = target-loss
        if not gaps(tracks,radius):
            return radius
        loss /= 2
    if not gaps(tracks,target-guaranteed_loss):
        return target-guaranteed_loss
    raise ArithmeticError("folded candidate did not independently cover the circle")


def search(args):
    radius = Fraction(1,args.n+1)
    parent = supercore(args.n,args.rule, Fraction(1)/(args.n+1+args.delta_offset))
    depth = len(parent)-(args.n-2)
    if depth < 0:
        raise ValueError("not enough even speeds for this target")
    if args.remove is not None:
        removed = set(args.remove)
        if len(removed) != depth or not removed.issubset(dict(parent)):
            raise ValueError("the listed deletions must give the full even core")
    folded = [(v//2,p) for v,p in parent]
    unit,index = support_index(folded,radius+args.even_halfwidth,depth,radius.denominator)
    scale = unit.bit_length()
    print(json.dumps({"event":"start","n":args.n,"template":args.rule,
                      "delta_offset": str(args.delta_offset),"parent":len(parent),
                      "deletions":depth,"scale_bits":scale,"speed_work_cap":args.cap,
                      "even_halfwidth":str(args.even_halfwidth)}),flush=True)
    stats = Counter()

    def visit(bits, start, remaining):
        stats["visited"] += 1
        if stats["visited"] % 5000 == 0:
            print(json.dumps({"event":"progress", **stats}),flush=True)
        required = residual(index,bits)
        terminal_boxes = remaining == 0 and args.opposite_contacts
        pairs,complete = completion(required,radius,unit,args.cap,all_pairs=terminal_boxes)
        if not pairs and complete:
            stats["pruned_at_" + str(depth-remaining)] += 1
            return None
        if remaining == 0:
            core = [(v,p) for i,(v,p) in enumerate(parent) if not bits & (1 << i)]
            for pair in pairs:
                if terminal_boxes and opposite_contacts_exclude(core,pair,args.n,args.even_halfwidth):
                    stats["rejected_odd_pair_boxes"] += 1
                    continue
                both = core + [(v,p) for v,p,_ in pair]
                verified = exact_cover(both,radius) if not args.even_halfwidth else None
                return {"n":args.n,"radius":str(verified) if verified else str(radius),
                        "relaxed_even_halfwidth":str(args.even_halfwidth),
                        "removed_even":[v for i,(v,_) in enumerate(parent) if bits & (1 << i)],
                        "runners":[[v,str(p % 1)] for v,p in both],
                        "odd_phase_halfwidths":[str(w) for _,_,w in pair]}
            if not complete:
                stats["unfinished"] += 1
            return None
        for k in range(start,len(parent)-remaining+1):
            found = visit(bits | (1 << k), k+1, remaining-1)
            if found is not None:
                return found
        return None

    if args.remove is None:
        result = visit(0,0,depth)
    else:
        mask = sum(1 << i for i,(v,p) in enumerate(parent) if v in removed)
        result = visit(mask,len(parent),0)
    if result:
        status = "relaxed-candidate" if args.even_halfwidth else "strict-cover"
    else:
        status = "undecided" if stats["unfinished"] else "excluded"
    if result:
        args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"event":status,**stats,"selected_odd": [
        v for v,_ in result["runners"] if v % 2] if result else []}),flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n",type=int)
    parser.add_argument("rule",choices=("even","truncated","long"))
    parser.add_argument("output",type=Path)
    parser.add_argument("--cap",type=int, default=4000)
    parser.add_argument("--delta-offset",type=Fraction, default=Fraction(0))
    parser.add_argument("--even-halfwidth",type=Fraction, default=Fraction(0),
                        help="test a necessary cover for independently moving the even phases")
    parser.add_argument("--opposite-contacts",action="store_true",
                        help="also exclude the surviving phase boxes at the two even contact times")
    parser.add_argument("--remove",type=int,nargs="+")
    args = parser.parse_args()
    if args.n < 8 or args.n > 98 or args.n+1+args.delta_offset <= 2:
        parser.error("target or phase scale is out of range")
    if not 0 <= args.even_halfwidth < Fraction(1,2)-Fraction(1,args.n+1):
        parser.error("the enlarged even arc must have radius less than one half")
    if args.opposite_contacts and (args.rule!="truncated" or not 58 <= args.n <= 62
                                    or not args.even_halfwidth):
        parser.error("the opposite contacts require the truncated parent at 58 through 62 with retiming")
    search(args)


if __name__ == "__main__":
    main()
