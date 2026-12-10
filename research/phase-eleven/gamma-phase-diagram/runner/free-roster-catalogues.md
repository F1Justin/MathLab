# Runner search with free choice of the entire roster

This round tested 58, 65 and 94 runners at \(r=1/(n+1)-10^{-9}\). The finite search chooses speeds and phases from whole catalogues with no required retained speeds. It aligns source configurations in time, adds nearby phases and interpolants at shared speeds, and proposes further speeds and phases from residual gaps after trimming and deleting tracks. Phase choices are rational with denominator \(10^{10}\). [Catalogue construction](global_catalog.py) · [Source of the Ma seeds](../../central-interlacing-and-incidence/runner/ma-seed-extensions.md)

## Exact interval constraints

For a finite catalogue the open cells between successive rational band endpoints have constant covering sets. To obtain closed coverage at \(r\) it is necessary and sufficient for every open cell to have at least one selected track. The endpoints then follow by closure. A cell can be skipped if either neighbour has a proper subset of its covering set. A pure insertion at the left endpoint or pure removal at the right endpoint supplies such a neighbour, except at an edge of the time interval. Recursing through proper subsets shows that this pruning keeps a sufficient cover condition. The C++ sweep groups equal rational endpoints by integer cross multiplication before deciding what to keep. An independent rational midpoint oracle agreed with the pruned sweep on every subset of 24 small test catalogues. [Cell sweep](cover_cells.cpp) · [Independent check](../verification/support-reduction.log)

The solver selects at most one phase per speed and at most \(n\) speeds. Its initial constraints are a subset of the cell supports. Each violating model adds constraints from missed cells. A solver exclusion on a subset therefore excludes the full catalogue at the test radius. Any positive model still requires a direct rational closed-interval merge.

| Target \(n\) | Speed and phase choices | Distinct speeds | Outcome |
|---:|---:|---:|:---|
| 58 | 3181 | 119 | Time limit |
| 65 | 3275 | 119 | Infeasible |
| 94 | 1895 | 132 | Infeasible |

The exclusions for 65 and 94 use 5456 and 3898 exact support constraints respectively. They apply to the specified catalogues at the test radius. The machine-readable files give the complete finite choices and the support lists passed to the solver. [65-runner input](../verification/scout-65-unsat.json) · [94-runner input](../verification/scout-94-unsat.json) · [Guarded search](../verification/polish.log)

## Continuous retiming of proposed speed sets

The separate retiming step frees every chosen phase within \(1/175\) of a turn of its proposed value, with no prescribed covering chain. It uses the rational spacing bound for each fixed speed set to test the strict threshold \(1/(n+1)\). The solver excluded all eight saved 65-runner phase boxes, both saved 94-runner boxes and both saved 58-runner boxes. These boxes come from discrete near covers. They leave other centres and other speed sets open. No new strict counterexample was found. [Continuous phase search](polish_catalog.py) · [Spacing proof](../../two-column-interlacing/runner/critical-radius-spacing.md) · [Retiming runs](../verification/polish.log)
