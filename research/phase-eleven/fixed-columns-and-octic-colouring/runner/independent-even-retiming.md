# Independent even-track retiming with three odd runners at 58 and 60

**Theorem.** Let \(n=58\) or \(60\), and put \(r=1/(n+1)\). Start with the even tracks of the [truncated affine construction](../../row-cones-and-runner-thresholds/runner/truncated-affine-threshold.md), including speed 128 and excluding 8, 32 and 96. Delete any two of these \(n-2\) even tracks and allow every surviving phase to vary independently by at most \(r/32\) turns from its original value. Add the even speed \(2(n+1)\) and any three distinct positive odd speeds, each with arbitrary real phase. These configurations cannot cover the time circle at a radius strictly less than \(r\).

The result allows genuinely independent phase changes on all the ordinary even tracks. Its fixed-phase version was [proved previously](../../three-columns-and-moment-mesh/runner/three-odd-all-extra-phases.md). The allowable phase shifts are \(1/1888\) at 58 and \(1/1952\) at 60. The unrestricted sizes remain open.

## From phase boxes to four remaining speed sets

For the ordinary tracks enlarge each open band at its nominal phase from radius \(r\) to \(r+r/32\). This is the union of all open bands of that track over its continuous phase box. Cover the phase circle of the extra even track with the \(n+1\) boxes centered at \(j/(n+1)\) and of half-width \(r/2\), as before. The union of its open bands in one box has radius \(3r/2\) at the center. In the support sweep this is equivalently the union of two overlapping bands of radius \(r+r/32\) with centers displaced by \(r/2-r/32\) to either side. The two extra-speed copies are never deletable. Fold the time circle in half. Every strict cover must cover both copies of each point missed by these enlarged even bands, using only the odd tracks. This gives a necessary condition throughout each closed phase box, with no phase sampling of the orbits.

Apply the existing [three-odd speed-bounding and phase-cell lemmas](../../three-columns-and-moment-mesh/runner/three-odd-all-extra-phases.md#the-two-copy-requirement-produces-a-middle-speed-bound) to the folded residual. If a deletion prefix fails this test, all extensions of the prefix fail because their missed set only grows. An unresolved prefix can be pursued after another deletion. In a decidable leaf, enumerate all odd speed triples and open phase cells that cover the residual endpoints. Check the residual intervals as well by strict overlap inequalities. The full circle replay leaves only the following possibilities for the odd speeds under the relaxation:

| \(n\) | Deleted even speeds | Three odd speeds |
|---:|:---|:---|
| 58 | \(4,116\) | \(1,3,9\) |
| 58 | \(36,116\) | \(3,9,27\) |
| 60 | \(4,120\) | \(1,3,9\) |
| 60 | \(36,120\) | \(3,9,27\) |

Each of the 59 boxes at 58 accounts for all 1540 deletion pairs, and each of the 61 boxes at 60 accounts for all 1653. At every box exactly the two indicated leaves pass the relaxation, each with the listed unique odd speed triple. No leaf remains with an unproved speed cap. [58 replay](../verification/retime-58-1-1888.jsonl) · [60 replay](../verification/retime-60-1-1952.jsonl) · [Exact screening program](retime_three_odd.py)

## Restoring one shared phase per trajectory

For each remaining speed set, restore the ordinary phase bounds and allow both the extra even speed and each odd speed its entire phase circle. Take representatives in a box of half-width \(1/2\) for those four phases. The [critical-radius spacing theorem](../../two-column-interlacing/runner/critical-radius-spacing.md) turns existence of a strict cover at target \(r=1/(n+1)\) into closed feasibility at \(r-1/(q P B_{\max})\), where \(q=n+1\), \(P\) is the common phase denominator and \(B_{\max}=2\sum_i\operatorname{lcm}(v)/v_i\). At that common time scale any feasible cover has a covering chain with integer offsets, by the integer difference bounds for the candidate chain. The final formulas consist of necessary point-coverage and arc-continuation constraints for these offsets. Z3 and cvc5 both return unsatisfiable in all four cases. [Exact reconstruction](try_retained_rosters.py) · [Two-solver replay](../verification/retime-cvc5.log)

From the repository root the full 58 screening and the individual solver replay have the following inputs. The replay file contains the rational boxes and exactly the constraints used in the two solvers.

```sh
python3 -B research/phase-eleven/fixed-columns-and-octic-colouring/runner/retime_three_odd.py 58 1/1888 --enumerate-rosters
python3 -B research/phase-eleven/row-cones-and-runner-thresholds/runner/phase_sat.py research/phase-eleven/fixed-columns-and-octic-colouring/verification/runner-receipts/58-1.json --replay
```
