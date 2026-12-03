# Priority, attribution and source audit

Checked on 2026-12-01. The new claims in this package are measured against
MathLab commit 529dca03680f98aca20f9e06b7ee059aa4e2dc5b. This is a bounded
priority audit of the relevant primary records, not a claim of exhaustive
coverage of all literature.

## 1. Ordered set partitions

[SymCat's current open-problem page](https://www.symmetricfunctions.com/realRootedOpenProblems.htm)
states the all-n, all-j ordered real-rootedness and consecutive-interlacing
conjecture. Its defining EGF is 1/(1−B_j), and its displayed finite checks
cover j≤5, n≤30.

The public frontier goes further than those displayed small checks.
Scott Schubr's public edition dated 2026-11-27,
[Interlacing windows for ordered set partitions counted by large blocks](https://research.luminaryoddities.org/all-research?edition=1&paper=interlacing-windows-ordered-set-partitions-large-blocks),
claims all-order cutoffs j=2,3,4, eventual fixed-j full windows, and a
proportional-cutoff regime. Its [full PDF](https://research.luminaryoddities.org/interlacing-windows-ordered-set-partitions-large-blocks/v/1/files/Ordered_Set_Partitions_Interlacing_Windows.pdf)
was inspected for scope and overlap. It concerns standard ordered counts.

Further primary records are
[ProgramComputer](https://github.com/ProgramComputer/open-math-research/tree/main/topics/ordered-large-blocks),
[Bowen Zuo's package](https://github.com/AlexZander-666/ordered-partition-large-blocks),
and [Cinna Davis's progress note](https://itsdavis.com/solved-conjectures/docs/research-results/alexandersson-ordered-set-partitions/progress/).
The last source was read for definitions, recurrences and edge regimes.

The Gamma interpolation and the quantified continuous half-line theorem in
this package were not found in the inspected Schubr and Davis texts. This
claim is deliberately limited to those inspected texts and the pinned
MathLab baseline. The new certificate does not use any of their claimed
theorems.

## 2. Long-cycle excedance target

The original suggestion to make k=3 the next new flagship needs a priority
review. The primary repository
[Qiyuan Ma, long-cycle-excedance](https://github.com/KevinMaSAI/long-cycle-excedance)
describes a verification draft dated 2026-11-27 covering all n≥k≥3. It
explicitly calls its argument a computer-assisted candidate proof and says
that independent mathematical review and formal verification are unclaimed.
It concerns excedances. DOI: [10.5281/zenodo.24583559](https://doi.org/10.5281/zenodo.24583559).

Schubr's archive also lists a k=3 excedance manuscript. The next useful
activity is to inspect these arguments and isolate a gap or a genuine
extension before claiming priority for the same theorem.

## 3. WT inherited results and new contributions

The normalization, stability estimate and old explicit nonnegative-window
gap come from J. Akwei and A. Williams,
[The sharp WT-triple bound: stability and witness width, v05](https://doi.org/10.5281/zenodo.24326518).
The original source archive and verification supplement were read directly.

In particular, the [verification supplement PDF](https://zenodo.org/api/records/24326518/files/Akwei_Williams_WT_Verification_Supplement_v05.pdf/content),
Section 1, equation window-gap, states αβ>8/9+10⁻¹³ for a fixed nonnegative
symmetric window in every outcome, allowing signed/random tables. The source
file stability-width.tex normalizes actual window energy to 4/3, preserves
the product and gives η≤24√Δ+31Δ for Δ=αβ−8/9. Those are the exact
conventions used here.

Two recent MathLab papers are also inherited background:

- [Approximation by compact even convolution squares on the line](https://hexagonmath.org/2611.01436v1),
  dated 2026-11-30. Its general constrained approximation theorem has
  minimax order R⁻², fixed-input o(R⁻²), and a nonnegative-autocorrelation
  repair construction.
- [Deterministic symmetric approximation of Sidon window–table witnesses](https://hexagonmath.org/2611.01336v1),
  dated 2026-11-29. It proves per-input deterministic signed symmetric
  approximation preserving the two constraints and the two actual costs.

The [phase-six ramp-tail note](https://github.com/F1Justin/MathLab/blob/529dca03680f98aca20f9e06b7ee059aa4e2dc5b/research/phase-six/wt-ramp-tail.md)
already supplies the nearest complex root, smoothed oscillatory tail, and
the lower bounds η≥c exp(−ρR)R^(−3/2) and ρv≥L−3log L−O(1).

The present additions are:

| New part | Exact distinction from baseline |
|---|---|
| Universal profile | Quantified convergence of every fixed-energy near-optimal even window to the same root, rather than a construction of one approximating family |
| Unsmoothed tail | Removal of the large-frequency 2/abs(t) term gives the actual root's tail and logarithmic central singularity |
| Relaxed upper bound | Matches the inherited exponential lower bound for the fixed ramp target |
| Cutoff obstruction | Negative autocorrelation of leading order for every sufficiently large hard-cutoff radius |
| Finite Fourier tests | Explicit negative-mass floor and nonnegative-window product gap 3/20,000,000 |

The qualitative positive gap and the generic Fourier-root/truncation ideas
remain attributed to the earlier work. The new additive floor is exactly
1,500,000 times 10⁻¹³ in the same window class; this ratio compares certified
lower bounds.

## 4. Schubert and formalization scope

The [baseline Schubert manuscript](https://github.com/F1Justin/MathLab/blob/529dca03680f98aca20f9e06b7ee059aa4e2dc5b/papers/editions/schubert-jacobi/schubert.tex)
supplies the Motzkin–rook model, Jacobi anchor, all single-column heights,
and decorated slices H=2,3,n−2,n−1. The fixed-height theorem in this package
adds H=4,…,17 uniformly over every admissible rank, short-column multiplicity
and nonnegative column weight. Its positivity reduction and certificates
are displayed in full.

The Lean file proves the four H=4 numerator-positivity components only. The
full Schubert theorem and the old row-18,420 combinatorial counterexample
are not advertised as new end-to-end Lean formalizations.

## 5. Research provenance and delivery

The mathematical derivations, exact arithmetic programs and proofs were
developed with AI assistance in this session, with separate internal
derivations/reviews and reproducible checking. No external reviewer or
upstream project has yet accepted the phase-eight results. The package is
prepared for mathematical review; current source hashes and actual run
receipts are in verification/final-verification.json.
