# What the 64- and 66-runner covers imply for nearby sizes

Zehao Ma published strict covers for 64 and 66 runners on 9 December 2026. An independent exact interval merge recovers both claimed maxima and their attainment. The source JSON is reproduced unchanged under CC BY 4.0, with Zenodo MD5 \(\mathtt{c054c8759d506816cc089c078a6ccaed}\). [Ma's data and attribution](https://doi.org/10.5281/zenodo.25010443) · [Source JSON](ma-certs.json) · [Independent checker](check_ma_seeds.py)

| Runners | Verified covering radius | Attaining time | Strict margin below \(1/(n+1)\) |
|---:|:---|:---|:---|
| 64 | \(10213/670000\) | \(579959/1340000\) | \(1231/8710000\) |
| 66 | \(10131/680000\) | \(629821/1360000\) | \(1223/45560000\) |

**Proposition.** Neither of these exact covers extends to a strict cover of the next size by adding just one runner and keeping every original track fixed. Deleting any two tracks from the 66-runner cover and adding one runner while keeping the surviving tracks fixed also fails to give a strict 65-runner cover. The new runner can have any admissible positive integer speed and any real phase.

At the target radius \(r\), compute the residual after the open bands of the surviving tracks. When a positive-length component \([a,b]\) remains, a runner of speed \(v\) covering it strictly must have \(v(b-a)<2r\). The residual endpoints and isolated times give exact open circular phase intervals to intersect. The lone-addition speed caps are 1231 and 505, with 1167 and 439 speed cases after excluding the original tracks. For the two-deletion route from 66 to 65, all 2145 deletion pairs have positive-length residual and the largest speed cap is 562. The phase intersections are all empty. [Kanako replay](../verification/verify-full.log) · [Two-deletion verifier](../../quartic-colouring/runner/one_after_two.py)

## Independent retiming in the smaller rosters

**Proposition.** Use the \(n-1\) speeds \((\{2,4,\ldots,2n\}\setminus\{8,32,96\})\cup\{3,9\}\). At \(n=58,65\) take their nominal phases from Ma's 64-runner cover, and at \(n=67\) take them from his 66-runner cover. Allow each retained phase to change independently by at most \(1/200\) of a turn. At each size, no single extra runner with one of the speeds below and any real phase makes the covering radius strictly smaller than \(1/(n+1)\).

| Target size | Extra speeds |
|---:|:---|
| 58 | \(1,96,118,128\) |
| 65 | \(1,32,96,132,138,264\) |
| 67 | \(1,96,136,272\) |

For each fixed roster use the critical-radius spacing theorem with the common denominator of the phase data and the box widths. This replaces strict coverage at \(1/(n+1)\) by closed feasibility at the adjacent rational test radius. The boxes of half-width \(1/2\) for the new tracks represent their entire phase circles. A prospective cover at the test radius admits an integer-offset covering chain at the prescribed common time scale. The constraints allow any active arcs and test necessary coverage of probe points and continuation at band endpoints. Both Z3 and cvc5 give infeasibility in all 14 cases. [Critical-radius spacing](../../two-column-interlacing/runner/critical-radius-spacing.md) · [Search](nearby_cover.py) · [Exact results](../verification/nearby-exact.log) · [Second-solver replay](../verification/cvc5-reviewed.log) · [Replay inputs](../verification/exact)

## Search scope

A separate chain calculation lets one extra speed bridge adjacent ordinary arcs while each ordinary phase remains adjustable. The chain is selected at the reference phases by retaining successive furthest-right endpoints in left-endpoint order. Each link is a disjunction of an ordinary overlap and two overlaps with an intervening band of the new runner. Periodic continuation across the last link gives a sufficient condition for coverage of the whole circle. The calculation rules out the selected chains at radius \(1/(n+1+10^{-4})\) for 212, 210 and 219 chain-and-speed choices at 65, 67 and 58 respectively. Mixing the two seed phase menus on the \(10^{-4}\)-turn grid reached the time limit at all three sizes. No new strict cover resulted from these searches. [Chain calculation](bridge_chain.py) · [Chain replay](../verification/bridge.log) · [Menu search](mix_seed_phases.py)
