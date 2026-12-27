# Induced paths and stable substitutions in independence polynomials

[Paper](https://github.com/F1Justin/MathLab/releases/download/induced-paths-v1.0.0/induced-paths.pdf) · [Proof sources](Modules.txt) · [Axiom checks](Axioms.txt) · [Build log](logs/lake.log) · [Replay log](logs/build.log)

## From the paper to Lean

| Manuscript | Lean declaration in namespace `InducedPaths` | Module |
|---|---|---|
| Theorem 1, all four equivalent conditions | `theorem_one` | [MainTheorems](MainTheorems.lean) |
| Theorem 1, homogeneous polynomial versus finite geometry | `stableF_iff_geometry` | [MainTheorems](MainTheorems.lean) |
| Theorem 2, every positive choice of magnitudes | `theorem_two`, `signed_failure_iff` | [MainTheorems](MainTheorems.lean) |
| Corollary 3, fixed family of distinct normalized rows | `stableF_iff_component_lines` | [DistinctRows](DistinctRows.lean) |
| Corollary 3, existence in arbitrary finite dimension and realization in two coordinates | `proper_interval_iff_distinct`, `AdmitsDistinct.proper_interval`, `ProperInterval.two_variables` | [ProperRealization](ProperRealization.lean) |
| Strict betweenness and the order along a single line | `proper_iff_middle`, `GeometryTest.ordered` | [ProperOrder](ProperOrder.lean), [ProperLines](ProperLines.lean) |
| Lemma 1, exact phase-marked expansion | `phase_identity` | [PhaseIdentity](PhaseIdentity.lean) |
| Lemma 2, general graph and claw-free sufficient criteria | `nonvanish_of_connected_gaps`, `phase_criterion`, `gap_levels` | [PhaseCriterion](PhaseCriterion.lean), [LevelBound](LevelBound.lean) |
| Lemma 3, arbitrary affine activities on a forbidden path | `path_obstruction` | [Obstruction](Obstruction.lean) |
| Lemma 4, two segments and the finite test | `separated_iff_edgeTest`, `theorem_one_34` | [FiniteCriterion](FiniteCriterion.lean) |
| Extracting a shortest pair of opposite-parity switches | `forbidden_iff_failure` | [Forbidden](Forbidden.lean) |
| Real factorization, coefficient inequality and perturbation | `NoUpperZero.lag_nonneg`, `negative_lag_perturbation` | [Laguerre](Laguerre.lean) |
| Restriction to induced subgraphs and the claw obstruction | `LagTest.restrict`, `LineTests.claw_free` | [ContinuousFamilies](ContinuousFamilies.lean), [AffineTests](AffineTests.lean) |
| Separating the halves of an odd path | `Induced.center_recurrence` | [PathDeletion](PathDeletion.lean) |

The functions `indSum`, `rank`, `homSum`, `StableI`, `StableF`, `SignedRoots` in PhaseIdentity and Independence are actual finite sums and nonvanishing predicates. The exponent is the maximum independent set size minus the set cardinality. `Free` in Components is adjacency-free membership in the ambient graph, including the automatic loop condition. `Induced` in PathForms uses an arbitrary function from the naturals to vertices, restricted to indices 0 through n. Every nonempty finite path can be so encoded. The singleton is allowed. No path is needed on the empty graph. `GeometryTest` uses the Mathlib `openSegment` and `Disjoint` predicates after handling degenerate edges. `SignTest` explicitly requires nonzero evaluations at every vertex. `AllPositive` is pointwise strict positivity. The non-real root exclusion is stated on complex arguments with nonzero imaginary part.

The supplement covers both theorems and Corollary 3. `ComponentLines` quantifies over connected components and exempts complete components. For every other component it exhibits an affine line and an injective real ordering on that line. `ProperInterval` is defined by the ordering property in the text. `AdmitsDistinct.proper_interval` handles arbitrary finite coordinate types. The two coordinates in `ProperInterval.two_variables` are the two Boolean values, carrying the coefficients t and 1−t. The classic equivalence with a unit-interval representation is cited only for context.

The independent-set pairing builds on [Bencs](https://arxiv.org/pdf/1409.2527#page=2). The proportional-row and independent-coordinate special cases are in [Leake and Ryder](https://arxiv.org/pdf/1610.00805#page=9). For each fixed choice of positive magnitudes, equivalence of the first two conditions in Theorem 1 also follows from [Borcea, Brändén and Liggett, Theorem 4.5](https://arxiv.org/pdf/0707.2340#page=23). The formal proof uses a direct phase argument, finite level sums and a local obstruction based on the Laguerre inequality.

## Replay

Use Lean 4.36.0 and the supplied manifest, which pins Mathlib to `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. From this directory on Linux with Git and Python 3, run

~~~sh
sha256sum -c SHA256SUMS
lake exe cache get
LEAN_NUM_THREADS=1 lake --wfail build
python3 -B verify.py --kernel
~~~

The verification script checks the dependency revisions and module inventory. It compiles 27 modules in dependency order into an empty directory, treating warnings as errors. None of the 22 declarations in [Axioms.txt](Axioms.txt) depends on axioms outside `propext`, `Classical.choice` and `Quot.sound`.

The final step exports the dependency closure of those declarations and checks it with Lean's default kernel via `lake check --from-export`. For the additional external checkers use `--kernels` in place of `--kernel`.

These checks address the formal statements and their dependencies. The correspondence with the prose, the interpretation of the literature and priority require separate assessment.

The original code is [MIT licensed](LICENSE). The documentation is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
