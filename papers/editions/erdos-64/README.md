# Power-of-two cycles in Petersen covers and sparse graphs

A nonempty finite simple cubic bipartite graph with fewer than 164 vertices contains a cycle of length 4, 8, 16 or 32. Up to order 158 such a cycle can avoid any one prescribed vertex. The proof uses binary Hamming balls, parity and an exhaustive finite enumeration. The general minimum-degree conjecture remains open.

[Earlier version](https://doi.org/10.5281/zenodo.25058929).

[Paper](erdos-64.pdf) · [Source](erdos-64-source.zip) · [Reproduction](erdos-64-reproduction.zip) · [Checksums](SHA256SUMS) · [BibTeX](citations.bib)

Build the extracted source twice with pdflatex -no-shell-escape erdos-64.tex. Run shasum -a 256 -c SHA256SUMS in the complete edition directory.

## Verification

For the 164 bound use verification/two-defects/README.md, including the coverage argument, exact compilation flags, comparison runs and commands to generate the three orderly records. The original C++20 searches are resource intensive. Inspect the archived orderly-01, orderly-02, orderly-03 JSON Lines runs before considering regeneration. These records document a computer-assisted proof, without formal verification.

Earlier checks retained from version 1 follow.

From `verification/petersen/`, run `python3 -B verify.py cert.json`. This checks an independent finite certificate for the abelian Petersen-cover result. The classification of the weaker adjacent commutation assumptions is proved in the manuscript.

The two-defect enumeration is in `verification/two-defects/`. Use nauty 2.9.3 from [the official distribution](https://pallini.di.uniroma1.it/), unpack its `nauty2_9_3` directory next to `Makefile.geng` and `cycle_prune.c`, run `./configure` in the nauty directory, then build with `make -f makefile -f ../Makefile.geng geng-eg64`. The make target builds `gengL` as a dependency. From the verification folder run `python3 -B check.py nauty2_9_3 replay --last 24`. The original completion logs cover even orders 4 through 24. The 108-vertex corollary uses the one-defect exclusion reported by Olsen as stated in the paper. The archive does not bundle nauty or the third-party cubic inputs for the illustrative inverse-code examples.

## Provenance

Chengyi Fang directed the MathLab project. AI systems developed the proofs, code and manuscript and carried out internal adversarial checks. The sponsor has not independently verified the proofs. No external peer review is claimed. Original text CC BY 4.0 and original code MIT. Third-party materials retain their respective terms.
