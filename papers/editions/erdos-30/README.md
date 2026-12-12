# Difference constraints, rigidity, and windows for finite Sidon sets

New bounds for integer Sidon sets depend on the discrepancy at a grid of sites. With equal counts on an aligned grid of width comparable to the square root of N, the positive excess is O(N^(1/8) sqrt(log N)). The companion constructions test averaged constraints. The unrestricted problem remains open.

[Earlier version](https://doi.org/10.5281/zenodo.25058848).

[Paper](erdos-30.pdf) · [Source](erdos-30-source.zip) · [Reproduction](erdos-30-reproduction.zip) · [Checksums](SHA256SUMS) · [BibTeX](citations.bib)

Build the extracted source twice with pdflatex -no-shell-escape erdos-30.tex. Run shasum -a 256 -c SHA256SUMS in the complete edition directory.

## Verification

Run `check_moments.py`, `check_missing.py`, and `check_singer.py` with Python 3. The first checks finite examples of the averaged law, the second checks the finite missing-difference inequality, and the third checks the explicit large-field Singer example and integer carry counts. `check_critical.py` uses NumPy for the numerical Fourier illustration and exact arithmetic for the finite-field portion. `check_ruzsa.py` and `check_ternary.py` use SymPy for finite examples. The asymptotic theorems are proved in the manuscript.

New in version 2, run python3 -B check_laws.py for the exact small instances and OPENBLAS_NUM_THREADS=1 python3 -B check_grid.py for the NumPy illustration. The receipt grid-and-laws.log records both runs. These experiments are not inputs to the proofs. As in version 1, the older illustrative scripts are provided without a new execution claim. The two positive-part corrections are in the missing-difference and cyclic-cut sections.

## Provenance

Chengyi Fang directed the MathLab project. AI systems developed the proofs, code and manuscript and carried out internal adversarial checks. The sponsor has not independently verified the proofs. No external peer review is claimed. Original text CC BY 4.0 and original code MIT. Third-party materials retain their respective terms.
