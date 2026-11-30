# Support width in symmetric Wiener–Turán approximation

For a prescribed finite WT law on a common grid with a compact even root, the nearest uncancelled poles of the deconvolved table edge determine both the logarithmic width term and its log–log correction. A fixed two-cell autocorrelation gives a strict exponential penalty for requiring the approximant's autocorrelation to be pointwise nonnegative. For a mixture of boxes of widths 1 and √2, the Pell lower bound applies to the full WT problem and the matching upper bound applies to signed autocorrelation approximation.

Section 5 gives a separate near-optimal result for a single real even window, using the stability theorem of Akwei and Williams and the simple zero of the limiting ramp autocorrelation. The manuscript explains the relation to the spherical correlation in Ehm–Gneiting–Richards and credits Akwei for proposing the connection to WT stability. [Paper](wt-width.pdf) · [LaTeX source](wt-width.tex)

Run `python3 verify.py` for the exact illustrative computations. The width conclusions use the analytic proofs in the paper. The [separate FLINT replay](../../wt-derandomization/reproduction/akwei/) verifies the finite signed single-window witness from the earlier paper. [Earlier paper and certificate](https://doi.org/10.5281/zenodo.24644408)
