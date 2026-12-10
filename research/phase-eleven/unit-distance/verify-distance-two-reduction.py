"""Verify the exact length-two chain totals for the mod-two lifting."""

from collections import Counter
import importlib.util
from math import comb
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("seeds", HERE / "verify-seed-amalgams.py")
seeds = importlib.util.module_from_spec(spec)
spec.loader.exec_module(seeds)


def main():
    parity_steps = set()
    totals = Counter()
    maximum = 0
    for k in (-1, 0, 1):
        scale = 7**abs(k)
        numerator = seeds.delta_power_numerator(k)
        for j in range(21):
            a = seeds.multiply(numerator, seeds.power(j))
            assert seeds.squared_modulus(a) == (scale**2,) + seeds.ZERO[1:]
            parity = tuple(x % 2 for x in a)
            assert parity not in parity_steps and any(parity)
            parity_steps.add(parity)
            odd = sum(parity)
            fixed = (scale-1)//2 + sum(abs(x)//2 for x in a)
            maximum = max(maximum, fixed+odd//2)
            # Each unordered quotient edge appears in two starts.
            aggregate = sum(comb(odd, j)*(fixed+min(j, odd-j))
                            for j in range(odd+1))
            totals[k] += 2**(12-odd)*aggregate//2
    assert totals == {-1: 794152, 0: 30416, 1: 794152}
    assert len(parity_steps) == 63 and maximum == 29
    assert sum(totals.values()) == 1618720
    print("63 distinct binary unit directions, up to 29 length-two links per quotient edge.")
    print("Total over all 129,024 quotient edges: 1,618,720 length-two links.")


if __name__ == "__main__":
    main()
