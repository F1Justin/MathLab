"""Check the rational margins in the weighted large-rank Schubert theorem."""

from argparse import ArgumentParser
from fractions import Fraction as Q
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
RANK = 22_500_000_000_000
ANGLE_LOW_NODE = Q("7.2e-12")
ANGLE_HIGH_NODE = Q("5e-11")
FIRST_CUT = Q(1, 5000)


def check_geometry():
    assert Q(".176") ** 2 < Q(127, 4096)
    assert RANK * Q(".176") > 2650
    assert 900 / (1 - Q(".18") ** 2 / 6) + Q("1.5") * Q(".18") < 906
    assert Q(160, RANK) < ANGLE_LOW_NODE
    assert Q(906, RANK) < ANGLE_HIGH_NODE
    assert 51 * Q(157, 50) > 160


def check_errors():
    assert Q(5, 2) ** 3 < 16
    middle_mass = 1 - Q(3, 2) ** 2 / 8 + Q(3, 2) ** 4 / 192
    assert middle_mass ** 2 * 27 < 16
    for bare, weighted in ((2, 4), (3, 6), (Q(13, 2), 12)):
        assert bare ** 2 * Q(3, 2) ** 3 < weighted ** 2
    assert (55 + 4 * 130) / (1 - 130 * ANGLE_HIGH_NODE) < 580
    assert 4 + 580 * ANGLE_HIGH_NODE < 5
    assert 4 + 30 * ANGLE_HIGH_NODE < 5
    assert 100 * 5 + 6 * 580 < 4000
    assert 100 * 5 * 5 + 6 * 30 * 5 + 6 * 4 * 580 < 18000
    assert 12 * 4 * 4 + 6 * 6 * 4 < 340
    lattice_mass = 24 + Q("8.5")
    assert (4000 * 24 + 18000 * Q("8.5")
            + 680 * Q("1.001") * lattice_mass + 4000) < 280000
    assert 2 * 4000 + 18000 + 680 * Q("1.001") * 3 + 1950 + 1 < 40000

    assert (1 - FIRST_CUT) ** 3 * Q("1.001") ** 2 > 1
    assert (6 + 120 * ANGLE_HIGH_NODE + 5 * FIRST_CUT) * Q("1.001") < 7
    assert 16 + 30 * 4 * Q("1.001") * ANGLE_HIGH_NODE < 17
    assert 10 + 16 + 17 < 50
    assert 7 * 580 + 120 * 4 * Q("1.001") < 5000
    assert (5 + 25 * Q("1.001")) / 4 < 50
    assert 12 * 4 + 6 * 6 < 100
    assert Q(1, 8) - 51 * FIRST_CUT - 100 * ANGLE_HIGH_NODE > Q(".11")
    assert 50 * FIRST_CUT + 5000 * ANGLE_HIGH_NODE < Q(".011")


def check_small_nodes(archive):
    rows = [row for row in json.loads(archive.read_text()) if 13 <= row["index"] <= 50]
    assert [row["index"] for row in rows] == list(range(13, 51))
    minima = []
    for row in rows:
        mesh = row["panels_per_unit"]
        scale = row["fixed_point_denominator"]
        assert mesh == 8 and scale == 2 ** 20
        upper_c = Q(row["panels"], mesh)
        empty, marked = row["minimum_vertex_slack"]
        full = Q(1, 24 * mesh ** 3 * scale) / upper_c
        first_empty = Q(empty, 4 * scale) / (6 * mesh * 256 * upper_c)
        first_marked = Q(marked, 12 * mesh * scale) / (2 * mesh * upper_c)
        minima.append((full * min(empty, marked), first_empty, first_marked))

    full, first_empty, first_marked = (min(values) for values in zip(*minima))
    assert full > Q("2.03e-6") > 280000 * ANGLE_LOW_NODE
    assert first_empty > Q("5.08e-7") > 40000 * ANGLE_LOW_NODE
    assert first_marked > Q("3.9e-4") > (40000 + 2600 * 256) * ANGLE_LOW_NODE
    assert FIRST_CUT / 32 > 40000 * ANGLE_LOW_NODE
    assert Q(1, 16) > (40000 + 2600 / FIRST_CUT) * ANGLE_LOW_NODE
    print("Archived margins per Y or XY, nodes 13–50:",
          str(full), str(first_empty), str(first_marked))


def check_large_nodes():
    deficit = Q(35, 96) - Q(".07")
    assert deficit > 0
    assert deficit ** 2 * 13 ** 3 > (3 * Q(13, 4) / 2) ** 2
    assert Q(".07") / 3 > Q(1, 50)
    assert Q(35, 96) * 79 - 15 > Q(80, 50)
    assert Q(1, 3200) > 280000 * ANGLE_HIGH_NODE
    assert FIRST_CUT / 50 > 40000 * ANGLE_HIGH_NODE
    assert Q(".0025") > (40000 + 2600 / FIRST_CUT) * ANGLE_HIGH_NODE


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path,
                        default=ROOT / "phase-ten/verification/all-bessel-triangles.json")
    args = parser.parse_args()
    check_geometry()
    check_errors()
    check_small_nodes(args.archive)
    check_large_nodes()
    print(f"Every positive node is covered at each rank from {RANK:,}.")


if __name__ == "__main__":
    main()
