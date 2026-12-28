# Maximum-volume projections of a regular simplex in codimension two

[Paper](https://github.com/F1Justin/MathLab/releases/download/simplex-projections-v1.0.1/simplex-projections.pdf) · [Proof sources](Modules.txt) · [Axiom checks](Axioms.txt) · [Build log](logs/lake.log) · [Replay log](logs/build.log)

## Statements and definitions

| Manuscript | Checked Lean declaration | Source |
|---|---|---|
| Theorem 1, upper bound and all equality planes | `Gale.simplex_projection` | [GaleProjection](GaleProjection.lean) |
| Theorem 1, attainment for every vertex count | `Gale.simplex_maximum`, `Gale.exists_balanced_plane` | [GaleProjection](GaleProjection.lean), [GalePlanes](GalePlanes.lean) |
| Theorem 2, weighted periodic equation | `Gale.odd_cycle_bound` | [GaleSpectral](GaleSpectral.lean) |
| Lemma 1, intrinsic volume for every transverse pair of axes | `Gale.volume_projection_gale`, `Gale.galeSum_eq` | [GaleSubspaceVolume](GaleSubspaceVolume.lean) |
| Lemma 2, odd transfer gap | `Gale.odd_gap` | [GaleCycle](GaleCycle.lean) |
| Corollary 1, the odd-gap polynomial | `Gale.Diagram.polynomial_root_bound`, `Gale.Diagram.eval_eq_trace` | [GalePolynomial](GalePolynomial.lean) |

The projection is the image under `H.orthogonalProjectionOnto` of the convex hull of the coordinate unit vectors. The codomain is the subspace itself. Its Euclidean volume is multiplied by `(N-3).factorial` in `Gale.projectionContent`. The only geometric hypotheses in Theorem 1 are a vertex count at least four, the rank condition and the zero coordinate sum of every vector in the subspace.

`Gale.BalancedPlane` in [GalePlanes](GalePlanes.lean) uses `Gale.BalancedPartition` and `Gale.BlockSums` in [GalePartition](GalePartition.lean). The partition consists of three positive-sized disjoint blocks covering every coordinate. `Gale.Balanced` in [GaleRounding](GaleRounding.lean) compares every ordered pair of sizes, and `Gale.best` is the product of the three integer quotients.

`Gale.PeriodicSolution` in [GaleSpectral](GaleSpectral.lean) specifies a nonzero first pair, the recurrence on a complete period, and return of the pair. For this second-order recurrence any adjacent zero pair forces the entire cycle to vanish. Theorem 2 allows total weight three as well as the range needed for projections.

`Gale.Diagram.polynomial` is a polynomial over the complex numbers. Its masks select weighted positions with the omitted positions counted by the exponent. [GaleRootMasks](GaleRootMasks.lean) proves completeness and uniqueness of the masks and characterizes the allowed masks by an even number of omitted positions between selections, including the cyclic gap. [GaleRootTransfer](GaleRootTransfer.lean) gives a nonzero periodic vector at each zero of the trace. [GaleRootBound](GaleRootBound.lean) proves pure imaginarity and the modulus bound, with the equivalence at equality. Identifying half-turn order with the terminology of Filliman's star polygons is a historical explanation in the text. The formal statement uses the self-contained odd-gap definition.

## Choices in the proof

A direct volume calculation covers every configuration, including projections with coincident vertices. [GaleFiber](GaleFiber.lean) constructs a minimizing barycentric lift and proves uniqueness on cell intersections. [GaleMinor](GaleMinor.lean) and [GaleMeasureProjection](GaleMeasureProjection.lean) identify the volume. [GaleSubspace](GaleSubspace.lean) supplies a transverse basis for every admissible space. [GaleMeasureSpace](GaleMeasureSpace.lean) transports volume to orthonormal coordinates.

The quadratic form is indexed by a word of signs sorted by slope. Its variation is taken on all centered lists. The function `Gale.energy` is twice the manuscript's energy, so `Gale.Normal` fixes it at two. [GaleOptimize](GaleOptimize.lean) turns the stationary equations into the two shear updates. [GaleRuns](GaleRuns.lean) proves that the two partial end runs can be joined when required, retaining the multiset of vectors. [GaleEquality](GaleEquality.lean) and [GaleFrameBound](GaleFrameBound.lean) give both directions of equality, including membership in the three coordinate kernels.

The last reduction in [GaleGap](GaleGap.lean) establishes a loss strictly greater than half the square of the minimum weight. The integer comparison is made with squared totals. The totals seven and eight are covered by exact inequalities. The equal five-cycle is handled by its exact trace polynomial. The elementary reduction and the polynomial corollary have no external computational inputs.

## Extent of the checks

The 28 December literature revision leaves the Lean sources, dependency manifest and formal statements unchanged. Section 7 compares the notation and results of Ye and Eriksson in prose. The build and replay logs at the top of this page are from 27 December.

The dependency export passed Lean's default kernel. Two attempts to run all six checkers on release day stopped at a host memory-pressure limit.

On 28 December a clean build reproduced the 37 axiom reports and the same proof export. A [separate replay](logs/recheck.log) of that export with a single CPU affinity completed in one run. Lean's default and paranoid kernels, lean4lean, nanoda, con-leche and con-ron all accepted it.

The SHA-256 of the exported dependency closure is
`b12adc21fda1e1afe778bf39346576fea612334955c72bf2fae143b998439736`.

## Replay

Use Lean 4.36.0 and the supplied manifest, which pins Mathlib to `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. From this directory on Linux with Git and Python 3, run

~~~sh
sha256sum -c SHA256SUMS
lake exe cache get
LEAN_NUM_THREADS=1 lake --wfail build
python3 -B verify.py --kernel
~~~

The verification script checks the dependency revisions and module inventory. It compiles 45 modules in dependency order into an empty directory, treating warnings as errors. None of the 37 declarations in [Axioms.txt](Axioms.txt) depends on axioms outside `propext`, `Classical.choice` and `Quot.sound`.

The final step exports the dependency closure of those declarations and checks it with Lean's default kernel via `lake check --from-export`. For the additional external checkers use `--kernels` in place of `--kernel`.

These checks address the formal statements and their dependencies. The correspondence with the prose, the interpretation of the literature and priority require separate assessment.

The original code is [MIT licensed](LICENSE). The documentation is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
