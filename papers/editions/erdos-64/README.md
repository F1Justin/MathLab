# Power-of-two cycles in Petersen covers and sparse graphs

[Manuscript](erdos-64.pdf) · [LaTeX source](erdos-64-source.zip) · [Reproduction](erdos-64-reproduction.zip) · [Checksums](SHA256SUMS)

From `verification/petersen/`, run `python3 -B verify.py cert.json`. This checks an independent finite certificate for the abelian Petersen-cover result. The classification of the weaker adjacent commutation assumptions is proved in the manuscript.

The two-defect enumeration is in `verification/two-defects/`. Use nauty 2.9.3 from [the official distribution](https://pallini.di.uniroma1.it/), unpack its `nauty2_9_3` directory next to `Makefile.geng` and `cycle_prune.c`, run `./configure` in the nauty directory, then build with `make -f makefile -f ../Makefile.geng geng-eg64`. The make target builds `gengL` as a dependency. From the verification folder run `python3 -B check.py nauty2_9_3 replay --last 24`. The original completion logs cover even orders 4 through 24. The 108-vertex corollary uses the one-defect exclusion reported by Olsen as stated in the paper. The archive does not bundle nauty or the third-party cubic inputs for the illustrative inverse-code examples.
