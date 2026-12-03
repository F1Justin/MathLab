# Threshold nine, row 18,420

For a partition of the labelled set \([18\,420]\) into an unordered set of blocks, mark each block of size at least nine by \(t\). Write \(P(t)\) for the sum of those monomials. At \(x=-60293/125000\) the Lean kernel proves
\[
  P'(x)^2 < P(x)P''(x),\qquad \neg\,P.\mathrm{Splits}\quad\text{over }\mathbb R .
\]
The proof also identifies the executable coefficients with the cardinalities of the corresponding finite sets of partitions. For the convention \(Q=tP\) the same nonreal pair persists. The minimality of the failing index, the exact count of nonreal zeros, and the classification of all block thresholds have separate mathematical and computational certificates.

## Reproduce on a Linux machine with the pinned mathlib cache

Download the source archive from the [kernel certificate release](https://github.com/F1Justin/MathLab/releases/tag/row18420-kernel-v1.0.0). It contains every transitive local Lean source, the literal proposed integers, the independent terminal type check, library pins and the original acceptance receipts. No precompiled local proof objects are shipped. Standard Python 3 suffices for this packaged route. Lean and Mathlib must match the included pins. Use one worker and allow time for the integer block checks. The repository's own compute jobs use its guarded Kanako runner.

```sh
unzip row18420-kernel.zip
cd row18420-kernel
python3 verify.py --check-inputs
lake exe cache get
lake env python3 verify.py
```

The first Python call checks file integrity. The second elaborates the modules in dependency order, running one Lean process at a time. After an interruption use `lake env python3 verify.py --resume` in the same directory to reuse your own successful local checkpoints. A fresh run always elaborates the literal finite certificate. No numerical proposer, Python-FLINT installation, or site-specific wrapper is required for this route.

The original recorded runs used Lean 4.35.0 and Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679`. There are 288 residual blocks, 23 marking-input blocks, and 46 square blocks. All 357 are dependencies of the final proof. The kernel checks proposed integers; the acceptance step is `decide +kernel`. The terminal process printed

```text
'MathLab.PhaseTen.Counterexample.row18420_laguerre' depends on axioms: [propext, Classical.choice, Quot.sound]
'MathLab.PhaseTen.Counterexample.row18420_not_splits' depends on axioms: [propext, Classical.choice, Quot.sound]
```

A second process independently elaborated the final source against the checked blocks, then imported its new object and checked the literal rational point and the labelled-partition statement. The recorded peak for that replay was 688,349,184 bytes with one CPU and zero worker swap. All raw checks have individual source/dependency and object receipts. The public source-only driver packages those stages for independent replay. The archived timings refer to the recorded block checks and terminal runs.

The [original question](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials) and [RealRooted discussion](https://github.com/PerAlexandersson/RealRooted/issues/1773) give the two marking conventions. The earlier integer witness at \(-41/85\) was independently reproduced by Per Alexandersson. This formal certificate uses the displayed rational point. Chengyi Fang initiated and directed the project. AI systems developed the mathematics, formalization and computational checks. The author has not independently checked the full proof. Original software is MIT licensed.
