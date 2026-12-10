# Strict three-runner replacement with fixed survivors

**Theorem.** In the recorded 58-runner configuration, remove speeds \(2,116\) and any third speed. In the recorded 81-runner configuration, remove speeds \(86,160\) and any third speed. In each case no three distinct positive integer speeds outside the survivor set at any real phases give a strict counterexample. Every surviving track retains its recorded speed and phase. [58-runner archive](../../linear-rank-interlacing/verification/runner-58-60-thresholds.json) · [81-runner seed](../../verification/exact-polished-81.json)

| Runners | Fixed deleted pair | Third choices excluded | Phase-cell triples entering interval checks |
|:--|:--|--:|--:|
| 58 | \(2,116\) | 56 of 56 | 0 |
| 81 | \(86,160\) | 79 of 79 | 135 |

The 58-runner cases already fail the endpoint conditions. The 81-runner family needs whole-interval checks. The certificate derives speed caps separately for each third deletion. The coordinatewise maxima of the slow, middle and fast caps are \((34,802,869)\) at 58 and \((205,1067,832)\) at 81. The value 6000 in the log is the resource cutoff on cap discovery. [Exact replay](../verification/runner-three-all-speed-families.log)

**Proposition.** Fix a rational roster of \(n\) distinct positive integer speeds and delete three tracks. Let \(R\) be the points of the time circle at which every surviving track has distance at least \(r=1/(n+1)\) from the origin. A strict counterexample extending the fixed survivors exists exactly when three allowed tracks cover \(R\) by their open bands of radius \(r\). By compactness, an open cover of the whole circle at \(r\) gives a closed cover at some strictly smaller rational radius.

## Bound the replacement speeds

Assume \(r<1/6\) and that at least one residual interval has positive length. Write the proposed new speeds as \(u<v<w\) and let \(L\) be the maximum length of a residual interval. One speed \(z\) can cover at most \(2r|I|+2r/z\) of any interval \(I\). To see this, split \(I\) into whole periods and a remainder shorter than one period. Applying this bound to all three speeds gives
\[
 u\le U=\left\lfloor\frac{6r}{(1-6r)L}\right\rfloor .
\]
When \(U<1\) the first inequality already excludes all replacements. The other two bounds use separate rational erosions of the residual.

Choose \(0<\delta<(1-2r)/U\). If \(v\ge 4r/((1-4r)\delta)\), every interval covered entirely by the two faster speeds has length at most \(\delta\), by the same measure inequality. A residual interval \([a,b]\) longer than \(2\delta\) must meet a slow band. The gap between slow bands has length \((1-2r)/u>\delta\), so the residual interval meets only one slow band. Both flanks outside the band have length at most \(\delta\), so \([a+\delta,b-\delta]\) must fit in its closure. At each allowed \(u\le U\), intersect the closed phase arcs of this necessary condition for all the long residual intervals. If all intersections are empty, then \(v\le V=\lceil 4r/((1-4r)\delta)\rceil-1\). Each phase arc has length at most \(2r\), so intersecting the short circular arcs amounts to intersecting the unique compatible lifts.

Given this bound \(V\), choose a new rational \(\delta>0\) and probes \(t\) each lying at distance at least \(\delta\) from its residual interval endpoints. If no two allowed speeds up to \(V\) can cover the probes at closed radius \(r+V\delta\), then for any choice of the first two tracks some probe is missed by both. The distance-to-origin function is \(z\)-Lipschitz at speed \(z\), so the whole interval \([t-\delta,t+\delta]\) is missed by both at radius \(r\). One open band at speed \(w\) must cover it. This forces \(w<r/\delta\) and hence \(w\le\lceil r/\delta\rceil-1\). The finite probe test uses exact closed phase masks at the enlarged radius. [Closed-mask search](../../quartic-colouring/runner/multitrack.py)

## Decide feasibility at the exact threshold

The residual is a finite union of closed intervals and isolated points, computed by a rational endpoint sweep. For bounded speeds, partition each candidate's phase circle at all phases that put a residual endpoint or isolated point on a band boundary. A strict cover is stable under a sufficiently small change of the three phases, so it can be moved off all partition boundaries. Inside an open phase cell every probe's covering band is fixed. For each speed triple, keep all cell triples whose endpoint masks jointly cover the probes.

On one such cell triple, parameterize the bands by time delays \(d_i\) so the \(k\)-th band of speed \(v_i\) is
\[
 \big((k-r)/v_i+d_i,\ (k+r)/v_i+d_i\big).
\]
For each residual interval, enumerate the simple paths of intersecting candidate bands that begin with a band containing the left endpoint and end with a band containing the right endpoint. The existence of such a path is equivalent to coverage of the interval by the open bands. Each potential overlap yields two strict inequalities \(d_j-d_i<b_{ij}\), and each phase cell gives lower and upper strict bounds on a delay relative to \(d_0=0\). Discard a choice of paths exactly when its difference constraints contain a cycle of nonpositive total bound. With all cycle sums strictly positive, shrinking each rational bound by a sufficiently small rational amount gives a system of closed difference inequalities solvable by shortest paths. The search combines the alternatives across all residual intervals before choosing actual phases. Isolated points are handled by the endpoint masks.

The exact solver checks any returned phases by recomputing the open residual and then merging closed rational intervals at a smaller radius. It excludes every surviving speed and enforces three distinct new speeds. In `--all-speeds` mode it issues an exclusion only after deriving finite speed bounds. An exhausted resource limit or failed bound leaves that case undecided. [Exact solver](three_open_helpers.py)

## Replay

For instance, the following checks one of the 58-runner deletions from the repository root.

```sh
scratch=$(mktemp -d)
python3 - "$scratch/58.json" <<'PY'
import json
from pathlib import Path
import sys

archive = Path('research/phase-eleven/linear-rank-interlacing/verification/runner-58-60-thresholds.json')
seed = next(row for row in json.loads(archive.read_text())['cases'] if row['n'] == 58)
Path(sys.argv[1]).write_text(json.dumps(seed))
PY
python3 research/phase-eleven/full-height-columns/runner/three_open_helpers.py \
  "$scratch/58.json" "$scratch/cover.json" 2 81 116 --all-speeds --cap 6000
```

The search first used iterative point cuts at radius \(1/(n+1)-10^{-9}\). It found obstructions for 24 selected third deletions of the 94-runner seed around speeds \(54,136\), with replacement speeds bounded by 400. At 81, 18 cases reached the cut limit. The open-cell algorithm resolved all 18 at the exact threshold under the same speed cap before the all-speed run. [94-runner seed](../../verification/exact-polished-94.json) · [Point-cut log](../verification/runner-three-slot.log) · [Open-cell log](../verification/runner-three-open-81.log)

The positive control finds a strict cover after deleting speeds \(2,160,162\) from a known 80-runner seed. The separate closed-cover verifier confirmed radius \(31274997412295/2533274790395904<1/81\). [80-runner seed](../../linear-rank-interlacing/verification/public-80.txt) · [Recovered certificate](../verification/control-open-three.json) · [Closed-cover verifier](../../runner/verify_cover.py)
