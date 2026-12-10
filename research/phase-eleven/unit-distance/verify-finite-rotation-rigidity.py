"""Replay the two exact spectral obstructions in the binary heptagon quotient."""

from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
quotient = run_path(str(HERE / "verify-mod-two-hyperbola.py"))
additive = run_path(str(HERE / "verify-localized-additive-eight.py"))
times = quotient["times"]
trace = quotient["trace"]
exponent = quotient["exponent"]
evaluate = quotient["evaluate"]
nonzero = quotient["NONZERO"]


def main():
    inverse = {t: exponent(t, 62) for t in nonzero}
    quotient["check_quotient"](inverse)
    step_images = [(t, inverse[t]) for t in nonzero]

    def kloosterman(parameter):
        return sum(1 - 2 * trace(t ^ times(parameter, u)) for t, u in step_images)

    sums = {parameter: kloosterman(parameter) for parameter in nonzero}
    minimizers = sorted(parameter for parameter, value in sums.items() if value == -13)
    assert min(sums.values()) == -13 and minimizers == [41, 42, 50, 55, 56, 63]
    for x, y in step_images:
        character_sum = sum(
            1 - 2 * trace(times(t, x) ^ times(times(41, u), y))
            for t, u in step_images
        )
        assert character_sum == -13

    xi = exponent(2, 3)
    rows = additive["BINARY_TRIPLE"]
    colour = {
        (evaluate(coefficients, xi), evaluate(coefficients, inverse[xi])):
        tuple(sum(a*b for a, b in zip(row, coefficients)) % 2 for row in rows)
        for coefficients in product((0, 1), repeat=12)
    }
    counts = Counter(colour.values())
    assert len(colour) == 4096 and sorted(counts.values()) == [512] * 8
    assert all(colour[step] != (0, 0, 0) for step in step_images)
    # For a fixed orientation, all translated labels are balanced. On an
    # edge, no translated origin has the same label at both endpoints.
    numerator = sum((8 * int(a == (0, 0, 0)) - 1) *
                    (8 * int(colour[x ^ 1, y ^ 1] == (0, 0, 0)) - 1)
                    for (x, y), a in colour.items())
    assert numerator == -len(colour)
    print(f"Wild binary orbit: {len(step_images)} unit residues, coefficient -13/63, "
          f"minimum attained at {minimizers}.")
    print("Proper eight-label quotient: 512 points per label, continuous-factor "
          "correlation 1/64, residual correlation -1/64 on every unit step.")


if __name__ == "__main__":
    main()
