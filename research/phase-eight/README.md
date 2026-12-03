# MathLab Phase Eight — proved subfamilies and new structural problems

Research date: **1 December 2026**. Baseline:
**529dca03680f98aca20f9e06b7ee059aa4e2dc5b**.

This package records three substantive research advances, exact replay programs,
a kernel-checked algebraic component, and the precise remaining obligations.
It was developed by parallel mathematical derivation and independent checks
within this research session. External peer review and upstream acceptance
are separate future events. No paid API calls were made for this work.

## Main results

| Front | Result | Proof and evidence |
|---|---|---|
| WT | For a single nonnegative symmetric window, with signed/random tables allowed, αβ > 8/9 + 3/20,000,000 | [Full proof](wt/ramp-root.md), [exact rational verifier](wt/verify_negative_mass.py), [independent review](verification/wt-review.md) |
| WT structure | Canonical-profile L² convergence; sharp relaxed error Θ(exp(−ρR)R^(−3/2)); a leading-order negative dip for every large hard cutoff; unavoidable limiting negative mass >0.014974529 | [Analytic note](wt/ramp-root.md) |
| Schubert | Every rank n≥H+1, every board 1^p,2^q,H, H=4,…,17, and arbitrary finite nonnegative column weights: n simple negative zeros | [Theorem](schubert/fixed-height-theorem.md), [exact verifier](schubert/verify_fixed_heights.py) |
| Ordered/unordered bridge | For every real α≥20,000,000, the j=9, n=18,420 row of (1−B/α)^(−α) has nonreal zeros | [Theorem](ordered/gamma-bridge.md), [exact verifier](ordered/check_gamma_bridge.py) |
| Refinement obstruction | The natural total-block/large-block bivariate ordered polynomial is not stable already at n=3, j=2 | [Exact example](ordered/refinement-obstruction.md) |
| Lean | Four H=4 Schubert numerator positivity statements for all real m≥0, 0≤s≤1, checked by the Lean kernel | [Source](lean/HeightFourPositivity.lean), [actual axiom output](lean/height4-build.log), [scope](lean/README.md) |

The WT additive floor 1.5×10⁻⁷ is 1,500,000 times the earlier explicit v05
floor 10⁻¹³ for the same nonnegative single-window class. This is a comparison
of proved additive lower bounds. The full signed WT width asymptotic is still
open.

The Schubert result covers infinitely many ranks and widths. The finite
arithmetic reduces to 588 coefficient-polynomial positivity proofs, plus 161
Jacobi-node base checks. The independent constrained-Motzkin computation
checks 756 exact identities, which guards against errors in the reduction.

The Gamma result covers a continuous half-line of real shape parameters.
Its 256 interval boxes enclose every parameter in the interval, rather than
sampling finitely many values. The α=1 ordered conjecture remains open here.

## Reproduction

The three primary certificate programs require only Python's standard library.
Run without optimization; each primary checker explicitly rejects disabled
assertions.

~~~sh
python research/phase-eight/schubert/verify_fixed_heights.py
python research/phase-eight/wt/verify_negative_mass.py
python research/phase-eight/ordered/check_gamma_bridge.py
python research/phase-eight/verification/gamma-small-check.py
~~~

The Gamma program recomputes all coefficient disks each time. Its exported
gamma-coefficients.json is an audit artifact, never trusted as an input.
Expected key outputs are:

- Schubert: 56 group polynomials, 588 coefficient polynomials, 161 base nodes,
  all heights 4 through 17 accepted.
- WT: negative mass >14974529/10⁹ and nonnegative single-even product
  αβ > 8/9 + 3/20,000,000.
- Gamma: all parameter boxes accepted, uniform Laguerre ratio upper bound
  707170/10⁶ < 1.
- Small Gamma model: 108 exact row equalities and 309 coefficient equalities
  by object enumeration, EGF expansion, and recurrence.

Additional independent checks:

~~~sh
python research/phase-eight/verification/independent_motzkin_audit.py
~~~

This independent algebra audit requires python-flint (the recorded run used
version 0.9.0). It is a cross-check, not a dependency of the main exact verifier.
Lean build instructions and the actual theorem scope are in [lean/README.md](lean/README.md).
The numerical-only WT grid diagnostic is exploratory and is not used by any
theorem or acceptance condition.

The final run receipts, source hashes and toolchain metadata are recorded in
[verification/final-verification.json](verification/final-verification.json).
The witness constants and reproducible assertions, rather than timing figures,
are the mathematical evidence.

## Remaining original targets

| Original target | Current state |
|---|---|
| All n,j ordered-set-partition real-rootedness and consecutive interlacing | Open in this package |
| Sharp width law under all signed WT constraints | Lower bound retained; relaxed upper bound closed; full construction open |
| Elementary unordered-partition classification via a propagated rootwise invariant | Propagation remains open; exact obligation documented |
| Kernel-only row 18,420 counterexample and formal combinatorial bridge | Open; bounded arithmetic probes and a different kernel-certified positivity component completed |
| General Schubert boards | Fixed heights 4–17 added; arbitrary heights and two long columns remain open |

See [elementary/handoff.md](elementary/handoff.md) for the exact threshold-four
p=7 cancellation obligation. It still requires a transition between changing
anchor root sets. The old-column interlacing assumptions alone do not supply
that transition.

## Next mathematical questions

1. **Schubert rootwise positivity for every height.** The whole-interval
   positivity method fails at H=18, n=21, s=197/200, beyond the largest squared
   Jacobi node. Use the root location or a quotient-algebra certificate to
   prove the signs only where required.
2. **Two long columns.** Extend 1^p,2^q,H to 1^p,2^q,H,K by controlling
   mixed prefix groups.
3. **WT boundary correction.** Determine whether a correction of exact order
   exp(−ρR)R^(−3/2) can restore nonnegative autocorrelation and satisfy the
   separate table/slack constraints.
4. **Gamma phase diagram.** Determine whether every 0<α≤1 has all-row,
   all-cutoff real-rootedness, and whether real-rooted shape sets are intervals.
5. **Certified root collision.** Find a double negative root satisfying
   R=∂R/∂t=0 and certify its unfolding in α; a fixed-point Laguerre witness
   alone does not locate the first root collision.
6. **Kernel certificate infrastructure.** Formalize the analytic tail lemmas
   and dyadic disk soundness once, then reuse them for the old row and the
   new parameter family.

## Priority audit

The current public record is more developed than the initial six-front
proposal suggests. SymCat still lists the full ordered conjecture; Scott
Schubr's public 27 November manuscript claims all-order cutoffs 2,3,4 and
eventual fixed-cutoff interlacing windows. The long-cycle excedance target also
has a 27 November all-n≥k≥3 candidate proof by Qiyuan Ma, explicitly presented
as awaiting independent mathematical review. These manuscripts should be
audited before assigning “first proof” status to overlapping targets.

Primary sources and exact scope are collected in
[priority-and-sources.md](priority-and-sources.md). The new results above are
stated relative to the fixed MathLab baseline and their displayed definitions.
