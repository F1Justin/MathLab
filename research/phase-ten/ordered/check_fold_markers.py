"""Find an independent nonreal witness throughout each certified fold box."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from check_fold_family import center_width
from check_smaller_fourier import require_worker, verify
from propose_small_folds import FourierJets


def mark_one(box, proposals):
    k, hk = center_width(box["shape_interval"])
    t, _ = center_width(box["mark_interval"])
    n, j, radius = box["row"], box["cutoff"], Fraction(box["radius"])
    center = round(float(t)*10**9)
    scores = []
    for i in range(1, 448):
        offset = (i*193 % 449)*90000
        for side in (-1, 1):
            candidate = Fraction(center+side*offset, 10**9)
            ratio = proposals.laguerre(float(k), float(candidate))
            if ratio < 0.84:
                scores.append((ratio, candidate))
        if len(scores) >= 4:
            break
    for _, mark in sorted(scores)[:6]:
        try:
            receipt = verify(n, j, k, mark, radius, 160, hk)
        except (ArithmeticError, ValueError):
            continue
        return receipt
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folds", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    require_worker()
    data=json.loads(args.folds.read_text())
    proposals={}
    found=[]
    for box in data["boxes"]:
        key=(box["row"], box["cutoff"], Fraction(box["radius"]))
        if key not in proposals:
            n,j,r=key
            proposals[key]=FourierJets(n,j,float(r),1 << n.bit_length())
        found.append(dict(shape_interval=box["shape_interval"],
                          laguerre_marker=mark_one(box,proposals[key])))
    args.output.write_text(json.dumps(dict(row=data["row"],cutoff=data["cutoff"],
                                         markers=found),indent=2)+"\n")
    print(json.dumps(dict(certified=sum(f["laguerre_marker"] is not None for f in found),
                          boxes=len(found))))


if __name__ == "__main__":
    main()
