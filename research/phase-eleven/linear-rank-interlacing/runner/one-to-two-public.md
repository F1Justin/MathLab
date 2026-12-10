# Replacing one runner by two in two published starting configurations

**Result.** Delete any one trajectory from tomdif's published 57-runner configuration. Keep the surviving speeds and allow their phases to change independently by at most \(1/4000\) turns. Two new runners of any admissible distinct positive integer speeds and any real phases cannot give closed coverage at radius \(1/59\). The corresponding deletion and two-addition test from the published 80-runner configuration excludes closed coverage at \(1/82\) with surviving phases held fixed. [57-runner source and attribution](https://github.com/1337isnot1337/solved-conjectures/pull/660) · [80-runner source](https://www.munimtech.com/research/shifted-lonely-runner-80)

The frozen source inputs are the published rational speed and phase lists. The conclusions apply to their deletion and addition families, so a strict cover in either family is impossible. [57-runner input](../verification/public-57.txt) · [80-runner input](../verification/public-80.txt)

## Bounding both speeds

If the closed test radius is \(r\) and the survivor phase half-width is \(\eta\), replace each nominal survivor band by the radius-\((r+\eta)\) band. This is the union of its possible bands. Every gap in this enlarged union, including the gap's endpoints by closure, must be covered by the two additions. Write their speeds \(v<w\).

On an interval of length \(L\) a radius-\(r\) runner of speed \(v\) covers measure at most \(2rL+2r/v\), by separating the full periods and the last part of a period. Thus a positive-length residual interval gives
\[
               v\le\frac{4r}{(1-4r)L}.
\]
To cap \(w\), test a rational slack \(\delta>0\). If \(2r/w\le\delta\), a residual interval of length greater than \(2\delta\) must be covered on its middle interval \([a+\delta,b-\delta]\) by a single band of the slower runner. Indeed a single fast band has length at most \(\delta\). Meanwhile the separation between consecutive slow bands is \((1-2r)/v>2r/w\), so a residual interval cannot cross between them. Any part of the residual interval outside its intersected slow band is at one end and has length at most \(\delta\).

For each allowed \(v\) within the slow cap, intersect the resulting phase intervals on the phase circle. Their lengths are at most \(2r\), so, after lifting the first one, every other constraint has at most one overlapping lift. Empty intersections for all \(v\) give \(w<2r/\delta\). A finite cap is obtained in every certified deletion at the stated parameters.

## Exact endpoint capacity

Collect the distinct rational endpoints of the residual intervals. For a given speed \(v\), the largest number of these probes coverable by one phase is the largest number of the points \(vt\bmod1\), counted with the multiplicities of the original endpoint times, in a closed circular arc of length \(2r\). Sort the lifted positions and count by a moving window, using a common integer scale for all rational points. This accounts for all real phases, including equality at arc ends.

At each deletion, twice the largest such capacity over all allowed speeds is strictly less than the number of probes. This proves the stated exclusions by a necessary condition. The highest admissible speed caps used were 35,151 and 6,169 in the two respective families. [Exact checker](one_to_two.py) · [All 57 deletions](../verification/runner-57-two-helpers-250.log) · [All 80 deletions](../verification/runner-81-two-helpers.log)

With half-width \(1/2000\), the enlarged survivor bands after deleting speed 5 admit a relaxed cover using speeds 5 and 25. They are a definite pair to test with shared phases. The phase-lattice solver returns unsatisfiable at \(1/59\) even when all 56 survivors have half-width \(1/500\), and the two added phases are unrestricted. The use of an integer lattice for the continuous boxes follows from integral difference constraints on any covering chain. [Relaxed candidate](../verification/runner-relaxed-5-25.json) · [Phase-lattice argument](../../row-cones-and-runner-thresholds/runner/joint-replacements.md#exact-reductions-and-replay) · [Solver replay](../verification/runner-shared-5-25.log)

## New critical covers from the 63-runner seed

Exact cyclic-chain retiming of the saved 58- and 60-runner scouts from the 63-runner seed gives two additional configurations attaining \(1/59\) and \(1/61\). These speed rosters differ from the [affine threshold configurations](../../row-cones-and-runner-thresholds/runner/truncated-affine-threshold.md). At 58 the speeds 2 and 116 exchange their roles at \(5047/10266\) and \(5221/10266\). At 60 speeds 42 and 80 exchange roles at \(77491/105042\) and \(40037/52521\). At each contact every other track is strictly outside the common radius.

The exact covers give upper bounds at the displayed radii. The opposite contacts give attaining times and the [fixed-speed local optimality](../../runner/search.md#why-a-forced-pair-gives-a-genuine-local-minimum) of each configuration. No strict cover follows at either size. [Rational configurations](../verification/runner-58-60-thresholds.json) · [Independent interval-merge replay](../verification/runner-58-60-thresholds.log)
