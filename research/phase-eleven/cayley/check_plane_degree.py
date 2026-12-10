"""Exact checks for the finite cases in the planar degree theorem."""
from itertools import combinations, islice
import json


CASES = {
    7: (0, {1: {1, 3, 4}, 2: {1, 2, 6}, 3: {2, 4, 5}}),
    13: (1, {2: {2, 4, 7, 8}, 5: {0, 3, 10, 11, 12}}),
    19: (1, {2: {1, 2, 8, 9, 11, 13, 15}, 7: {2, 3, 4, 7, 9, 14, 18},
             8: {3, 4, 5, 6, 10, 15, 16, 18}}),
}


def arm_steps(p, coefficient):
    values = [(x**5 + coefficient*x**3) % p for x in range(p)]
    allowed = set()
    for a in range(p):
        differences = {(values[(x+a) % p] - values[x]) % p for x in range(p)}
        allowed.update((a, b) for b in range(p) if (-b) % p not in differences)
    if any(((-a) % p, (-b) % p) not in allowed for a, b in allowed):
        raise ArithmeticError("asymmetric step set")
    if not all((0, b) in allowed for b in range(1, p)):
        raise ArithmeticError("missing clique edge")
    if any(all((b + c*a) % p for a, b in allowed) for c in range(p)):
        raise ArithmeticError("unexpected linear colouring")
    return len(allowed)


def f5_independence():
    checked = 0
    for rest in combinations(islice(((x, y) for x in range(5) for y in range(5)), 1, None), 4):
        used = [set() for _ in range(6)]
        for (a, b), (c, d) in combinations(((0, 0), *rest), 2):
            x, y = (a-c) % 5, (b-d) % 5
            direction = y*pow(x, -1, 5) % 5 if x else 5
            scale = x if x else y
            used[direction].add(min(scale, 5-scale))
        if not any(len(scales) == 2 for scales in used):
            raise ArithmeticError(f"unexpected independent five-set: {rest}")
        checked += 1
    return checked


def main():
    verified = {}
    for p, (coefficient, expected) in CASES.items():
        def h(x):
            return (x**5 + coefficient*x**3) % p

        actual = {a: {(h(x+a)-h(x))*pow(a, -1, p) % p for x in range(p)} for a in expected}
        if actual != expected or set.intersection(*actual.values()):
            raise ArithmeticError((p, actual))
        verified[p] = arm_steps(p, coefficient)
    print(json.dumps({"verified_small_step_counts": verified,
                      "five_sets_through_origin_checked": f5_independence()}))


if __name__ == "__main__":
    main()
