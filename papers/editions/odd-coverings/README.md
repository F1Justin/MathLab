# Exact covering deficits and exclusive residue classes for divisor families

[Manuscript](ternary-tower.pdf) · [LaTeX source](odd-coverings-source.zip) · [Reproduction archive](odd-coverings-reproduction.zip) · [Checksums](SHA256SUMS)

Version 2 retains the all-height result for two outer primes and the divisor-closed exclusivity criterion. The new theorems give exact minima with three and four outer primes. Lean verifies the earlier prefix and cycle implications. The higher-layer reductions and global bounds are written proofs.

Run `python3 prefix_minimum.py`, `python3 cover_cycles.py`, `python3 verify-odd-covers.py`, `python3 verify-odd-height-four.py` and `python3 verify_deficits.py` from the archive root. The height-four script uses NumPy. The smaller height-four CRT example checks attainment at primes below the range of the global lower bound. The Lean file and toolchain concern the version 1 cycle argument.

[Hexagon version 1](https://hexagonmath.org/abs/2611.01337v1) · [Zenodo version 1](https://doi.org/10.5281/zenodo.24644420) · [Citation metadata](CITATION.cff)

Version 2.0.1 corrects a section heading and identifies the v2 additions in the title material. The v2.0.0 results and reproduction archive are unchanged.
