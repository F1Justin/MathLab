# WT phase-eight results

Read [the complete proof note](ramp-root.md). Its main finite certificate gives

`alpha beta > 8/9 + 3/20000000`

for a single nonnegative symmetric WT window, with signed or random tables allowed. The same note proves quantitative convergence to the canonical signed ramp root, sharp approximation in the signed autocorrelation relaxation, and a leading-order negative dip after every sufficiently large hard cutoff.

Run the exact finite comparisons with Python's standard library:

```sh
python -B research/phase-eight/wt/verify_negative_mass.py
```

The verifier uses rational Taylor remainders and integer square roots, requires no package installation, and refuses Python's `-O` mode. Its arithmetic supports the negative-mass and finite-gap theorems; the contour and functional-analysis arguments remain written mathematical proofs.

An optional `numpy` illustration is available separately:

```sh
python -B research/phase-eight/wt/grid_diagnostic.py
```

The numerical output is explicitly labeled as a finite-grid proxy and is not used by the proof or exact verifier. The full signed WT sharp-width constant remains an open problem; the proof note specifies a boundary-layer problem and finite trigonometric-certificate optimization problem for the next step.
