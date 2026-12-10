# Exact strict-coverage tests for the exposed runner pairs

Fix the phases and speeds of every track except the two indicated. Replacing those two slots by any distinct positive integer speeds outside the survivor set, at arbitrary real phases, cannot yield a strict counterexample in any of the following configurations.

| Size | Removed speeds | Threshold | Isolated residual times | Slow and fast speed caps | Endpoint-compatible phase cell pairs |
|---:|:---|---:|---:|:---|---:|
| 58 | \(2,116\) | \(1/59\) | 122 | \(21,327\) | 0 |
| 60 | \(42,80\) | \(1/61\) | 132 | \(148,277\) | 0 |
| 62 | \(86,40\) | \(1/63\) | 89 | \(124,233\) | 0 |
| 81 | \(86,160\) | \(1/82\) | 0 | \(133,507\) | 1 |
| 94 | \(136,54\) | \(1/95\) | 72 | \(168,322\) | 0 |

At 81 the one compatible pair of open phase cells fails the interval constraints. This settles the fixed-survivor, two-slot subproblem left undecided by the [earlier capped point search](../../phase-twelve/runner/search.md#two-replacement-tracks). The exact inputs are the [58- and 60-runner thresholds](../../phase-sixteen/verification/runner-58-60-thresholds.json) and the threshold configurations at [62](../../phase-eleven/verification/exact-polished-62.json), [81](../../phase-eleven/verification/exact-polished-81.json), and [94](../../phase-eleven/verification/exact-polished-94.json).

## Open bands and one relative delay

For a proposed strict counterexample it is equivalent to cover the entire time circle by open bands at the threshold \(r=1/(n+1)\). Indeed the finite minimum-distance function is continuous on the compact circle. The complement of the open survivor bands is a finite collection of closed intervals and isolated times. The [speed bounds](../../phase-sixteen/runner/one-to-two-public.md#bounding-both-speeds) apply to its positive-length intervals, since any open cover is also a closed cover.

For each allowed speed cut the phase circle at the phases where a required endpoint is on a band boundary. Within an open cell, every strictly covered endpoint has a fixed lifted band. A strict cover persists under sufficiently small phase movement, so an actual solution can be taken off all the finitely many phase cell boundaries. The endpoint tests include the isolated residual times.

For a pair of cells of speeds \(v<w\), let \(d\) be the time shift of the faster runner minus that of the slower runner. The shifts are independent within their cell intervals, so the possible values of \(d\) fill one open interval. A connected component of the two bands' union contains at most one slow band, because consecutive slow bands are separated by \((1-2r)/v>2r/w\) and the fast bands are pairwise disjoint. An interval with both endpoints covered is therefore filled in one of four ways.

- One band contains both endpoints.
- The left endpoint's slow band overlaps the right endpoint's fast band.
- The left endpoint's fast band overlaps the right endpoint's slow band.
- Two different fast bands contain the endpoints and a single slow band bridges them.

An overlap in the middle two cases gives one strict upper or lower bound on \(d\). In the bridge case the slow lap is an integer in a finite interval, and for each lap the two overlaps give an open interval of values of \(d\). The reverse overlap comparisons in the bridge case follow from the separation of the two fast bands. Taking the union of the choices for one required interval and intersecting over required intervals gives an exact relative-delay test. It avoids the accumulation of point cuts near equality.

All speed bounds and phase-cell computations here use rational or integer arithmetic. The [checker](two_open_helpers.py) tested the published [80-runner strict input](../../phase-sixteen/verification/public-80.txt) as a positive control. Removing speeds 2 and 160 and allowing the two phases to vary recovers a strict cover with radius \(511/41472<1/81\), which passed the independent interval merge. [First three tests](../verification/two-open.log) · [Additional tests and control](../verification/two-open-additional.log) · [Control phases](../verification/strict-80.json)

## Trying different contact chains

In a prescribed periodic list of bands, let the lifted first band repeat one unit later at the end of the list. Requiring the next left endpoint to be at or below the current right endpoint is sufficient for coverage. Whenever the running maximum of right endpoints increases, the band that raises it intersects the interval already covered up to the previous maximum. The repeated first band then extends the covered interval by a full period. Thus the search can use just the forward difference bound at each link, even when the perturbed endpoints no longer have the original order.

The [detour search](contact_detours.cpp) extracted a negative cycle of those bounds and tried insertions, deletions, and replacements of local bands along its links. The tests kept speeds fixed, used the original phases and a time-origin shift of \(137/1000\), and allowed each phase to move by \(0.035\) or \(0.08\) turns. Each run targeted \(1/(n+1)-10^{-10}\) with 60 layers, a beam width of 16, seed 1709, and a 35-second limit. Sixteen runs completed their search limits at 58, 60, 62 and 81. Four 94-runner runs reached the time limit. The searches yielded no strict cover. [Guarded search receipt](../verification/detours.log)
