"""Export and independently reconstruct the exact inputs to the C++ test."""

import argparse
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
search = run_path(str(HERE / "search-disconnected-double-lock.py"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--more", type=Path, action="append", default=[])
    parser.add_argument("--geometry", type=Path)
    parser.add_argument("--cpp-report", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if (args.cpp_report is None) != (args.output is None) or not (args.geometry or args.cpp_report):
        parser.error("prepare --geometry and/or render using --cpp-report with --output")
    verifier, helper, points, bank, masks, contacts, iso, full = search["load"](args)
    n, model_count, n_sites = len(points), len(bank), len(iso.sites)
    if args.geometry:
        with args.geometry.open("w") as out:
            print(n, model_count, n_sites, file=out)
            print(*bank, sep="\n", file=out)
            for x in iso.sites:
                selected = contacts[x]
                forbidden = tuple(verifier["indices"](iso.forbidden_sites(x)))
                print(len(selected), *selected, len(forbidden), *forbidden, file=out)
    if args.cpp_report:
        lines = args.cpp_report.read_text().splitlines()
        verified_n, verified_bank, verified_s, size, probes, gaps = map(int, lines[0].split())
        assert (verified_n, verified_bank, verified_s) == (n, model_count, n_sites)
        assert 0 <= probes <= size <= n*(n-1)//2 and len(lines[1:]) <= gaps
        candidates = []
        for row in lines[1:]:
            u, v, a, b = map(int, row.split())
            assert 0 <= u < v < n and 0 <= a < b < n_sites
            diff = full ^ verifier["bit_union"](x & y for x, y in zip(masks[u], masks[v]))
            support = full ^ (iso.blocked[a] | iso.blocked[b])
            assert support and not support & diff
            candidates.append(search["describe"](a, b, u, v, support, points, bank,
                                                  contacts, iso, helper))
        data = {"summary": {"bank": model_count, "old_pairs": n*(n-1)//2,
                            "size_passed": size, "probed_masks": probes, "no_bank_witness": gaps},
                "candidates": candidates}
        args.output.write_text(json.dumps(data)+"\n")
        print(json.dumps(data["summary"], sort_keys=True))


if __name__ == "__main__":
    main()
