"""Repair an ordinary runner chain with one freely phased bridging speed."""

import argparse
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from math import ceil, floor, lcm
import json

from mix_seed_phases import load_seeds, tracks_at
from verify_cover import gaps
import z3


@dataclass(frozen=True)
class Arc:
    track: int
    center: Fraction
    half_width: Fraction

    @property
    def left(self):
        return self.center - self.half_width

    @property
    def right(self):
        return self.center + self.half_width


def frontier(tracks, radius, reference):
    rows = []
    for i, (speed, phase) in enumerate(tracks):
        for k in range(-1, speed + 2):
            center = (k - phase) / speed
            rows.append((center - reference / speed, center + reference / speed, i, center))
    chain = []
    furthest = Fraction(-2)
    for _, right, i, center in sorted(rows):
        if right > furthest:
            furthest = right
            if 0 <= center < 1:
                chain.append(Arc(i, center, radius / tracks[i][0]))
    first = chain[0]
    successor = chain[1:] + [Arc(first.track, first.center + 1, first.half_width)]
    return list(zip(chain, successor, strict=True))


def solve(tracks, edges, speed, radius, width, timeout):
    speeds = [v for v, _ in tracks]
    widths = [width / v for v in speeds]
    scale = lcm(*speeds, speed) * lcm(
        radius.denominator, width.denominator, *(p.denominator for _, p in tracks)
    )
    variables = [z3.Int(f"delay_{v}") for v in speeds]
    extra_delay = z3.Int("extra_delay")
    solver = z3.SolverFor("QF_IDL")
    solver.set(timeout=timeout)

    def integral(value):
        scaled = scale * value
        assert scaled.denominator == 1
        return scaled.numerator

    def overlaps(a, x, b, y):
        return z3.And(x - y <= integral(b.right - a.left),
                      y - x <= integral(a.right - b.left))

    for variable, bound in zip(variables, widths, strict=True):
        solver.add(variable >= -integral(bound), variable <= integral(bound))
    solver.add(extra_delay >= 0, extra_delay <= scale // speed)
    for a, b in edges:
        x, y = variables[a.track], variables[b.track]
        slack_a, slack_b = widths[a.track], widths[b.track]
        if min(b.right - a.left, a.right - b.left) >= slack_a + slack_b:
            continue
        options = [overlaps(a, x, b, y)]
        first = ceil(speed * max(a.left - slack_a, b.left - slack_b) - radius - 1)
        last = floor(speed * min(a.right + slack_a, b.right + slack_b) + radius)
        for lap in range(first, last + 1):
            extra = Arc(-1, Fraction(lap, speed), radius / speed)
            options.append(z3.And(overlaps(a, x, extra, extra_delay),
                                  overlaps(b, y, extra, extra_delay)))
        solver.add(z3.Or(*options))
    result = solver.check()
    if result != z3.sat:
        return str(result), None
    model = solver.model()
    out = [
        (v, (phase - Fraction(v * model.eval(var).as_long(), scale)) % 1)
        for (v, phase), var in zip(tracks, variables, strict=True)
    ]
    out.append((speed, Fraction(-speed * model.eval(extra_delay).as_long(), scale) % 1))
    if gaps(out, radius):
        raise ArithmeticError("the bridged chain failed the independent circle sweep")
    return "sat", sorted(out)


def run(path, output, n, cap, timeout):
    seeds = load_seeds(path)
    core = sorted((set(range(2, 2 * n + 1, 2)) - {8, 32, 96}) | {3, 9})
    radius = Fraction(10000, 10000 * (n + 1) + 1)
    priorities = (2 * (n + 1), 2 * (n + 2), 128, 130, 132, 134, 136, 138,
                  4 * (n + 1), 4 * (n + 2), 1, 5, 7, 8, 32, 96)
    helpers = [v for v in dict.fromkeys((*priorities, *range(1, cap + 1))) if v not in core]
    settings = (
        (Fraction(int(n >= 67)), Fraction(1, 1000), Fraction(0), helpers),
        (Fraction(1, 2), Fraction(1, 400), Fraction(0), helpers[:32]),
        (Fraction(int(n >= 67)), Fraction(1, 400), Fraction(1, 400), helpers[:32]),
    )
    for mix, width, template_slack, trial_speeds in settings:
        tracks = tracks_at(core, seeds, mix, n)
        edges = frontier(tracks, radius, radius + template_slack * radius)
        statuses = {"sat": 0, "unsat": 0, "unknown": 0}
        for speed in trial_speeds:
            status, solution = solve(tracks, edges, speed, radius, width, timeout)
            statuses[status] += 1
            if solution is not None:
                output.write_text(json.dumps({
                    "n": n, "radius": str(radius),
                    "runners": [[v, str(p)] for v, p in solution]
                }, indent=2) + "\n")
                break
        print(json.dumps({
            "n": n, "mix": str(mix), "width": str(width), "template_slack": str(template_slack),
            "radius": str(radius), "template_edges": len(edges), "statuses": statuses,
            "certificate": output.name if statuses["sat"] else None,
        }), flush=True)
        if statuses["sat"]:
            return


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seeds", type=Path)
    parser.add_argument("n", type=int)
    parser.add_argument("output", type=Path)
    parser.add_argument("--cap", type=int, default=200)
    parser.add_argument("--timeout-ms", type=int, default=650)
    args = parser.parse_args()
    run(args.seeds, args.output, args.n, args.cap, args.timeout_ms)
