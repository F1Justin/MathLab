# Support width in symmetric Wiener–Turán approximation

[Manuscript](wt-width.pdf) · [LaTeX source](wt-width-source.zip) · [Reproduction archive](wt-width-reproduction.zip) · [Checksums](SHA256SUMS)

The rate results use written analytic proofs. The ramp argument uses Akwei’s proposed connection with the Akwei–Williams stability estimate and Rouché’s theorem. Akwei’s checker verifies the finite signed witness from the earlier qualitative paper.

Run `python3 verify.py` for the rational pole, two-cell and Pell calculations. With `python-flint==0.9.0` installed, run `python3 -I -B akwei/check_single_window_flint.py certificate.json` for the signed-witness verification. John Akwei wrote and published the MIT checker. The JSON is unchanged from Zenodo 10.5281/zenodo.24644408. The checker and certificate hashes and environment are in `akwei/replay.txt`.

[Earlier qualitative preprint](https://hexagonmath.org/abs/2611.01336v1) · [Earlier uniform radius paper](https://hexagonmath.org/abs/2611.01436v1) · [Akwei’s checker](https://github.com/FromAriel/mathis-sidon-frontier/issues/1#issuecomment-7280772840) · [Citation metadata](CITATION.cff)
