"""Isolate disjoint double-root shapes using separately checkable Fourier boxes."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from check_small_fold import check
from check_smaller_fourier import require_worker


def compact(record):
    return {
        key: record[key] for key in (
            "row", "cutoff", "shape_interval", "mark_interval", "center_vals",
            "box_dtt_dshape_dtshape", "square_root_mark_squared_per_unit_shape",
            "two_real_for",
        )
    } | {
        "radius": record["box_record"]["radius"],
        "bits": record["box_record"]["bits"],
        "center_and_box_fourier": [
            {key: record[stage][key] for key in (
                "outer", "outer_bound", "points", "retained_half_nodes",
                "discarded_half_nodes", "shift", "center", "base_alias_upper",
                "discard_base",
            )}
            for stage in ("center_record", "box_record")
        ],
    }


def center_width(interval):
    left, right = map(Fraction, interval)
    if not left < right:
        raise ValueError("Expected an interval of positive width.")
    return (left + right) / 2, (right - left) / 2


def find_boxes(source):
    row, cutoff = source["row"], source["cutoff"]
    radius = Fraction(str(source["radius"]))
    found, unresolved = [], []
    for proposal in source["folds"]:
        k = Fraction(str(proposal["shape"]))
        t = Fraction(str(proposal["mark"]))
        for hk, ht in ((Fraction(1, 10**8), Fraction(1, 10**12)),
                       (Fraction(1, 10**10), Fraction(1, 10**13))):
            try:
                record = check(row, cutoff, k, t, radius, hk, ht, 180)
            except (ArithmeticError, ValueError) as exc:
                reason = str(exc)
                continue
            found.append(compact(record))
            break
        else:
            unresolved.append({"shape_proposal": str(k), "mark_proposal": str(t),
                               "reason": reason})
    return found, unresolved


def replay(source):
    result = []
    for box in source["boxes"]:
        k, hk = center_width(box["shape_interval"])
        t, ht = center_width(box["mark_interval"])
        checked = check(box["row"], box["cutoff"], k, t, Fraction(box["radius"]),
                        hk, ht, box["bits"], exact_center=True)
        if checked["two_real_for"] != box["two_real_for"]:
            raise ArithmeticError("The recorded fold orientation differs.")
        result.append(compact(checked))
    return result, []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--proposals", type=Path)
    source.add_argument("--replay", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    require_worker()
    data = json.loads((args.proposals or args.replay).read_text())
    boxes, unresolved = find_boxes(data) if args.proposals else replay(data)
    if not boxes:
        raise ArithmeticError("No certified fold in this input.")
    boxes.sort(key=lambda b: Fraction(b["shape_interval"][0]))
    for prev, nxt in zip(boxes, boxes[1:]):
        if Fraction(prev["shape_interval"][1]) >= Fraction(nxt["shape_interval"][0]):
            raise ArithmeticError("Two certified shape intervals overlap.")
    result = dict(row=data["row"], cutoff=data["cutoff"], boxes=boxes, unresolved=unresolved)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(dict(certified=len(boxes), unresolved=len(unresolved),
                          two_real_for_larger=sum(b["two_real_for"] == "larger shape" for b in boxes))))


if __name__ == "__main__":
    main()
