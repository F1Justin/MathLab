# Minimum Lubell weight of maximal antichains

[Paper and resources](https://github.com/F1Justin/MathLab/tree/lubell-weight-v1.0.0/papers/editions/lubell-weight) · [Build and six-kernel replay](logs/build.log) · [Lake output](logs/lake.log)

## Statements

A ground set is `Fin n`, a subset is a finset, and an antichain is a finset of subsets. The order is inclusion. [Lubell.isMaxAC_iff](Lubell/Limit.lean) identifies the working maximality predicate with Mathlib's `IsMaxAntichain`. The infimum in [Verify](Verify.lean) uses that library predicate directly. It agrees with the attained minimum.

| Paper | Lean declaration | Scope |
| --- | --- | --- |
| Theorem 1, (1) | [Lubell.finite_bounds](Lubell.lean) | Both inequalities for every integer $1\le r\le n$. The positive powers in the ratios are natural powers. |
| Theorem 1, exponent | [Lubell.hpw_one](Lubell.lean) | A family attaining the minimum in each dimension and an exponent error both $O(\log n)$ and $o(n)$. |
| HPW, questions 1 and 2 | [CheckHPW.q1 and CheckHPW.q2](Verify.lean) | Existence and the exact limit, directly in the library formulation. |
| Lemma 2 | [cut](Lubell/Boundary.lean#L24) | For a monotone predicate the proof explicitly takes the filter in (2) and proves its maximality. The private lemma returns the existential form used by the binary construction. |
| Theorem 3, finite | [Lubell.mirror_strong](Mirror.lean) | Every $d\ge1$ with $2d+1<n$. All lower supports have size at most $d+1$ and pairwise odd intersection, including self-intersections. |
| Theorem 3, specialization | [Lubell.mirror_construction](Mirror.lean) | The prescribed $d=\lfloor(n-2)/2\rfloor$ for every $n\ge4$. |
| Theorem 3, asymptotics | [Lubell.Mirror.asymptotic_upper and Lubell.Mirror.limit](CheckMirror.lean) | The asserted bound and root limit for the complement-closed minimum. |

The formal proof uses finite double counts for the probabilistic estimates. [Incidence](Mirror/Incidence.lean) proves transitivity by explicit symplectic transvections. The paper uses symplectic bases. The proof checks concern the formal statements and their dependencies. They do not evaluate the literature search, the informal exposition or historical priority.

## Replay

Install the pinned Lean 4.36.0 toolchain through elan. From this directory on Linux with Git and Python 3, run

```sh
sha256sum -c SHA256SUMS
lake exe cache get
LEAN_NUM_THREADS=1 lake --wfail build
python3 -B verify.py --kernels
```

The manifest pins Mathlib to `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The script checks dependency revisions, compares the source list with [Modules.txt](Modules.txt), creates a fresh output directory, compiles in dependency order with warnings treated as errors, and checks the exact [list of axiom reports](Axioms.txt). Omitting `--kernels` stops after these checks.

For this edition all 27 reports listed only `propext`, `Classical.choice` and `Quot.sound`. The optional step exports the dependency closure of these 27 declarations from the freshly built objects. It runs `lake check --paranoid --from-export` on that export. Lean's default and paranoid kernels, lean4lean, nanoda, con-leche and con-ron all accepted the export. The replay uses one export shared across checkers. The [log](logs/build.log) includes the export digest for this run. Rebuilds need not have byte-identical traversal order.

## Context

The questions are in [Horn, Paprzycki and Walsh, Section 6](https://arxiv.org/pdf/2612.22488v1#page=21). The [AFTD conditional theorem](https://github.com/rainwangphy/aftd/blob/20e76a724984f6beb122f9cdd351a572bb32c3ea/lean/AFTD/Kb/Tcs/MinLymWeightSubmultiplicativeImpConvergent.lean#L59-L65) assumes submultiplicativity. The results here need no such hypothesis. The case with a fixed upper rank bound is a different problem.

The original code is [MIT licensed](LICENSE). The documentation is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
