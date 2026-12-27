# Five ranks determine strict interlacing for Motzkin excursions weighted at times one and two

[Paper](https://github.com/F1Justin/MathLab/releases/download/motzkin-threshold-v1.0.0/motzkin-threshold.pdf) · [Proof sources](Modules.txt) · [Axiom checks](Axioms.txt) · [Build log](logs/lake.log) · [Replay log](logs/build.log)

## Formal correspondence

| Manuscript | Lean source | Statements in namespace `Schubert` |
|---|---|---|
| (1), degree, parity, substitution and root count | [Basis](SchubertBasis.lean), [Roots](SchubertRoots.lean) | `motzkin`, `zPoly`, `motzkin_transform`, `root_count`. `SimpleNegative` includes exact degree, splitting over the reals, a duplicate-free root multiset and strict negativity. |
| Free polynomial, (2), free nodes and adjacent signs | [Catalan](SchubertCatalan.lean), [Nodes](SchubertNodes.lean), [Gap](SchubertGap.lean) | `catCount`, `A`, `jacobi_step`, `jacobi_nodes`, `PositiveRecurrence.nodes`, `at_most_half`. `Nodes` supplies a complete descending list. Existence for every rank prevents a vacuous universal quantifier in `MovesRight`. |
| (3), definition of the gaps | [Motion](SchubertMotion.lean) | `blend`, `blend_eval`, `MovesRight`. The weighted coefficient at $b$ is the free count plus p times the difference from rank n−1, plus q times the difference from the sum of the b and b−1 entries at rank n−2. The out-of-range entry is zero. |
| (4), strict sign and rank reduction | [Sharp](SchubertSharp.lean) | `nodal_identity` uses the bonus part `twoTimes`, which equals the full value at a free zero by `blend_eval`. See also `outward_iff` and `sharp_two_times`. |
| Lemma 3 and (5) | [Guard](SchubertGuard.lean) | `Guard.propagate`, `Guard.pass`, `Guard.no_root`. The test uses truncated natural subtraction, so a failed denominator stays zero. |
| Lemma 4 and (6) | [Guard](SchubertGuard.lean), [Sharp](SchubertSharp.lean) | `Guard.certified`, `rank_separation`, `rank_twelve_probe`, `threshold_bounds`, `unique_maximum`. Finite rank checks use kernel reduction. The displayed integer recurrence for the rational probe is an alternative to the formal direct expansion. |
| Theorem 1 | [Extremum](SchubertExtremum.lean) | `exact_threshold` packages the extremal root, bounds, all-rank equivalence, simple negative zeros above threshold, contact and backward zero. `rank_twelve_iff` proves (ii) iff (iii). `forward_except_twelve` proves the strict comparison at every other rank on the nonzero boundary. `rank_twelve_obstruction` uses the independent degree bound `moves_right_excludes`. |
| (1), (3), (4) with simultaneous reward | [Joint](SchubertJoint.lean) | `Joint.coeff`, `Joint.eval`, `Joint.nodal`, `Joint.first`, `Joint.least`, `Joint.forward`, `Joint.contact`. The sign test uses the expression `Joint.barrier`, with `Joint.cut` its value at the smallest free node. |
| Even-rank obstruction | [Even](SchubertEven.lean) | `Joint.at_origin`, `Joint.backward`, `Joint.even_iff`. |
| Lemma 5 and (7) | [Probes](SchubertProbes.lean), [Witness](SchubertWitness.lean) | `Joint.probes`, `Joint.brackets`, `Joint.positive_penalty`, `Joint.separated`, `Joint.expose`. The rationals in the table are exact bounds and explicit witnesses. |
| Theorem 2 | [Five](SchubertFive.lean), [Witness](SchubertWitness.lean) | `Joint.tail`, `Joint.odd_cut`, `Joint.three`, `Joint.inactive`, `Joint.five_ranks`, `Joint.five_iff`, `Joint.five_negative`, `Joint.indispensable`. The last one quantifies over every other rank, including ranks above 12. |
| Changes of maximizing rank | [Switch](SchubertSwitch.lean) | `Joint.line`, `Joint.crossing`, `Joint.order` give the adjacent differences, root brackets and ordering. The envelope description follows by chaining these comparisons in the paper. |
| Words and free counts | [Paths](SchubertPaths.lean), [PathCounts](SchubertPathCounts.lean) | `Excursion.mem_paths`, `Excursion.ways_step`, `Excursion.impossible`, `Excursion.ballot`, `Excursion.paths_count`, `Excursion.path_free`, `Excursion.path_recurrence`. The formal count clears the factorial denominator and inducts on length, independently of the reflection count in the text. |
| Actual path weights and final statements | [PathWeights](SchubertPathWeights.lean), [PathTheorem](SchubertPathTheorem.lean) | `Excursion.return_one`, `Excursion.return_two`, `Excursion.return_either`, `Excursion.weighted_coeff`, `Excursion.additive`, `Excursion.two_bonuses`, `Excursion.three_bonuses`, `Excursion.test_ranks`, `Excursion.path_negative`, `Excursion.each_necessary`. |

The identification with conventional Jacobi notation, the grouping of rook placements, and the background comparison against the previous rank are in prose.

## Relation to earlier work

- [C. Fang, *Weighted Schubert matroid Z-polynomials with one or two long columns*, Theorem 1](https://hexagonmath.org/pdf/2612.00305v1#page=2), 3 December 2026, covers nonnegative nonincreasing row weights with at least one positive entry. [Table (5)](https://hexagonmath.org/pdf/2612.00305v1#page=3) gives the first bonus directly, the second by subtracting row one from row two, and the simultaneous bonus in row three. Together these give (4). The additions here are the unique global maximum, the further strict range $cq<p<q$, necessity with contact and reversal, and the irredundant five-rank test with ordered transitions.

- [Alexandersson, *Z-polynomials of Schubert matroids*](https://www.symmetricfunctions.com/schubertMatroidZ.htm), section on the combinatorial model. The model uses positive times and one activity per column. For a single height-two column this specializes to $p=q, h=0$.
- [MathLab, *Appending a unit part for every Schubert board with at most two occupied rows*, eq. (1)](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/priority-frontier/schubert/two_row_extension.md). Its first comparison uses the zeros of $A_{n-1}$. Its row-set coefficients are exactly the three independent bonuses here. This already proves simple real-rootedness, leaving the stricter comparison with $A_n$.
- [MathLab, *Successive rows and common interlacers for Schubert matroid Z-polynomials*, §1](https://hexagonmath.org/pdf/2612.01381v1#page=1), 12 December 2026, describes the weighted placement convention and studies rank changes. The present comparison is with the unweighted polynomial of the same rank.
- [Ian Mogensen, curated research notes, obstruction 9](https://github.com/ianmogensen/math-notes/blob/9510212040233d9f72cd67d4a8c6f2b587f9be73/results/nested-matroid-z/OBSTRUCTIONS.md) and [residue families, Theorem B](https://github.com/ianmogensen/math-notes/blob/9510212040233d9f72cd67d4a8c6f2b587f9be73/results/nested-matroid-z/proofs/03-residue-families.md). The first gives a fixed-position failure at rank four. The second treats whole single cutoffs with equal position weights. Neither statement specifies the sharp rank-uniform unequal-weight boundary.
- [NIST DLMF §18.9(i)](https://dlmf.nist.gov/18.9#i) gives the recurrence used to identify Jacobi notation. No zero tables, historical numerical certificates or external scripts are premises of the Lean proof.

## Replay

Use Lean 4.36.0 and the supplied manifest, which pins Mathlib to `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. From this directory on Linux with Git and Python 3, run

~~~sh
sha256sum -c SHA256SUMS
lake exe cache get
LEAN_NUM_THREADS=1 lake --wfail build
python3 -B verify.py --kernel
~~~

The verification script checks the dependency revisions and module inventory. It compiles 20 modules in dependency order into an empty directory, treating warnings as errors. None of the 74 declarations in [Axioms.txt](Axioms.txt) depends on axioms outside `propext`, `Classical.choice` and `Quot.sound`.

The final step exports the dependency closure of those declarations and checks it with Lean's default kernel via `lake check --from-export`. For the additional external checkers use `--kernels` in place of `--kernel`.

These checks address the formal statements and their dependencies. The correspondence with the prose, the interpretation of the literature and priority require separate assessment.

The original code is [MIT licensed](LICENSE). The documentation is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
