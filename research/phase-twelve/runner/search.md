# Exact multi-track checks near the runner thresholds

**Result.** Starting from [Poliakova's 95-runner configuration](seed-095.json), deleting any two tracks and adding any one track of allowed positive integer speed and arbitrary real phase cannot give a strict 94-runner counterexample. The same conclusion holds for the 63-to-62 reduction from the [pinned 63-runner configuration](seed-063-normal.json).

The 95-track input is the gain-one local rule of [Poliakova, Theorem 7](https://arxiv.org/html/2609.23952v1#S3), applied to even speeds through 192 with \(\delta=1/97\). The 63-track input normalizes the [pinned Munim MV2 ledger](https://github.com/munimtechnologies/shifted-lonely-runner/tree/633f7f5db4bca44d3a9b5466815bdde2c41d755a) used in the [last phase](../../phase-eleven/runner/search.md).

## Exhaustive deletion of two, addition of one

At the exact target \(d=1/(n+1)\) look at the complement of the open bands of the retained tracks. The single added track must cover this compact residual strictly. An exposure sweep indexes all positive-length arcs by the set of runners covering their interiors, and each event point by the set whose bands contain it strictly. A source interval belongs to the residual whenever its covering set is contained in the two deletions. This also includes any isolated contact, including at the seam of the circle.

For a residual lift \([a,b]\), the admissible phases at speed \(v\) form a circular open interval of length \(2d-v(b-a)\), with lower endpoint \(-va-d\bmod1\). A nonpositive length rules out the speed. Since \(d<1/4\), any two such nonempty intervals have total length below one. Fixing a real lift of the first interval thus leaves at most one overlapping translate of each following constraint. Their interval intersection is exact, also when \(a=b\). A longest positive-length residual interval makes the list of speeds finite, with \(v<2d/(b-a)\). If only rational points remain, one sufficiently large common multiple of their denominators covers them strictly at phase zero. The [exact verifier](one_after_two.py) implements both alternatives.

| Retained construction target | Deletion pairs | Integer speed cases tested | Largest finite cap |
|---:|---:|---:|---:|
| 94 | 4,465 | 340,417 | 580 |
| 62 | 1,953 | 99,354 | 494 |

No phase intersection was nonempty in either search. The finite caps come from the longest residual interval in each deletion pair. This is a fixed-survivor result. [Kanako receipt](../verification/kanako-fourth.log)

## Two replacement tracks

For a fixed rational residual and a finite speed universe, one can rule out a continuous cover using only finitely many rational points. For each trial speed, cut its phase circle at the boundary phases for the specified points. The set of points covered by a closed band is constant in each open phase cell and can change at its endpoints. Enumerating both kinds of cells gives all covered-point subsets. When the same subset is realized by at least \(k\) distinct speeds, any \(k\) representatives suffice for a cover with at most \(k\) tracks because at most \(k-1\) other speed assignments can conflict. A set-cover search then checks whether \(k\) distinct speeds can cover the point set.

The [multi-track implementation](multitrack.py) starts with the endpoints of each positive-length frozen residual gap. Coverage of each gap interior by closed replacement bands would force them also to cover its endpoints by continuity. Whenever a point-cover candidate fails the exact interval merge, a rational point in each remaining gap is added. A finite point obstruction excludes all continuous phases for the tested speeds. A round limit means the continuous-phase query is still undecided. Any positive result requires a final independent rational merge on the entire circle.

At \(d=10^6/[10^6(n+1)+1]\), the exact point test ruled out all two-track removals involving either exposed bottleneck runner in each of the fixed 94- and 62-runner threshold configurations, with replacement speeds up to 360 and 300 respectively. At 81 it ruled out 158 of 159 such removals for speeds up to 360. Removing the pair 86 and 160 stopped at the round limit. The same test gave point obstructions on the 160 least-exposed two-track removals in each saved 58- and 84-runner configuration, at caps 300 and 360, and on the tested three-deletion, two-addition cases from the 95- and 63-runner seeds. No new strict size was obtained. [Inputs and full scope](run-first.sh) · [Kanako receipt](../verification/kanako-first.log)
