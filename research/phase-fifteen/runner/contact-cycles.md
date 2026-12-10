# Exposed contact cycles at 84, 85 and 86 runners

**Result.** The new 84- and 85-runner retimings attain radius \(3/254\). The 86-runner retiming attains \(1/86\). All three radii are local minima for simultaneous phase changes at those fixed speeds. Each radius exceeds \(1/(n+1)\) at the corresponding size.

| Size | Exact radius | First exposed time | Opposite exposed time | Speeds |
| ---: | ---: | ---: | ---: | --- |
| 84 | \(3/254\) | \(150911/248920\) | \(195991/248920\) | \(160,94\) |
| 85 | \(3/254\) | \(593485/978916\) | \(770769/978916\) | \(160,94\) |
| 86 | \(1/86\) | \(15811/22790\) | \(2561/22790\) | \(160,98\) |

The first contact is an ending arc of speed 160 and a starting arc of the second listed speed. The roles reverse at the next contact, using the next lap for the displayed 86-runner times. Both contact times in each row are hit by exactly the two indicated arcs. Consequently the phase delays would have to be strictly ordered in both directions to lower the radius locally. [Exact rational phases and contact certificates](../verification/runner-chain-radii.json) · [Exact verifier](check_contact_cycles.py) · [Exposed-cycle argument](../../phase-eleven/runner/search.md#why-a-forced-pair-gives-a-genuine-local-minimum)

The speed pair accounts for the numerical plateau in the retiming search. If \(\Delta\) is the time to the opposite junction, and \(v,w\) are the starting and ending speeds at the first junction, then \(w\Delta=p-2d\), \(v\Delta=q+2d\) at the attained radius \(d\). For 84 and 85 the lap differences are \(p=29,\ q=17\). For 86 they are \(p=67,\ q=41\). In each case \(vp-wq=6\), giving \(d=3/(v+w)\). At \(r=200/17001\), the two required overlaps for the 84-runner chain have a combined deficit of
\[
 2(1/94+1/160)(3/254-r),
\]
which is \(1.5878290\cdot10^{-6}\) turns to eight significant figures. The six exploratory additive searches from public 82- and 83-runner seeds reached no strict cover. The table records exact retimings obtained after those searches. [Additive search and independent rational gap estimates](../verification/runner-additive-scout.log)

## Exact radius of a selected contact chain

Write the successive lifted centers in a periodic chain as \(k_i/v_i+d_i\), where \(d_i\) is a common time displacement for all arcs of speed \(v_i\). Include the first center plus one after the final center. Consecutive arcs overlap at radius \(r\) exactly when both directed difference bounds are satisfied. A forward bound is
\[
 d_j-d_i\le r(1/v_i+1/v_j)-(k_j/v_j-k_i/v_i).
\]
In the closing edge the lifted integer lap of the first arc includes one full period. The companion bound uses the negative center difference. This finite difference system is feasible exactly when it has no negative directed cycle, and any feasible set of displacements gives a connected chain spanning the circle.

All edge coefficients of \(r\) are positive. Therefore each directed cycle yields a lower bound on \(r\), its sum of signed center differences divided by its sum of inverse-speed weights. Starting at zero, find a negative cycle and increase \(r\) to that exact ratio. Each increase is strict and uses one of finitely many simple-cycle ratios. The first feasible iterate is the least feasible radius for that selected chain. The reported phases are the resulting rational potentials at feasible radii. Closed interval merging and direct evaluation at the exposed times verify the radii irrespective of how the chains were nominated.
