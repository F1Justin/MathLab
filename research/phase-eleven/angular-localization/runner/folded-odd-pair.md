# Two odd trajectories and independent retiming of an even core

**Theorem.** For \(n=58\), take the even parent \(2,4,\ldots,116,128\). Set \(r=1/59\), assign phases \((1+r)/2\) to \(12,24,48\), phases \(-r\) to \(16,64\), phase \(r\) to \(128\), and zero to the others. Delete any three even speeds. Let each of the 56 retained phases vary independently by at most \(1/118\) turns. Add two distinct positive odd integer speeds at arbitrary real phases. The smallest achievable covering radius over this entire class is \(1/59\). In the analogous constructions at 59 and 60 the smallest achievable radii are \(1/60\) and \(1/61\) for even-phase half-widths \(1/240\) and \(1/244\), respectively.

These parents restore three even tracks to the truncated affine threshold construction, so the deletions choose a new even roster. The 58-runner half-width is one half of its conjectured radius. For equality at each size, delete \(8,32,96\), retain the nominal even phases and use speeds \(3,9\) with phases \(3/4,3/4\). Independent rational interval merging verifies the closed threshold coverage, and the time \(1/[2(n+1)]\) attains its radius. [Threshold construction](../../row-cones-and-runner-thresholds/runner/truncated-affine-threshold.md) · [Exact configurations](../../row-cones-and-runner-thresholds/verification/runner/tight-58-to-62.json) · [Exact run](../verification/folded-final.log)

## Deciding strict extension by the two odd speeds

Write \(r<1/8\). On the time circle fold the copy pair \(t=x/2,(x+1)/2\) to \(x\in[0,1]\). A core track of speed \(2a\) and phase \(p\) has position \(ax+p\) modulo one at both copies. Let \(R\) be the closed set missed by all the even tracks at open radius \(r\). For any odd speed \(v\) a phase \(p\) covers at most one copy of each \(x\in R\), since its positions there differ by \(1/2\). It covers a copy exactly when
\[
                          \|v x + 2p\|<2r .
\]
If \(k\) is the integer to which \(v x+2p\) is within \(2r\), the covered copy is the first for even \(k\) and the second for odd \(k\). Thus both odd tracks must cover all of the folded residual at radius \(2r\), with opposite lap parities on every component.

On each closed component \([a,b]\), allowing \(a=b\) for an isolated point, the covering band of \(v\) has a constant lap \(k\) and imposes
\[
                    k-2r-va < 2p < k+2r-vb.
\]
Normalize the first lap to zero. Beginning with the first interval, intersect the remaining intervals one at a time, choosing the lift with the correct integer shift. The open intervals have length at most \(4r<1/2\), and the running intersection is at most as long. Thus each step has at most one compatible lift. The final phase interval determines the vector of lap parities, with entry zero at the first component. An odd-speed pair is feasible exactly when both intervals are nonempty and the two vectors are identical. The original phase of one of them is translated by \(1/2\) to make the parities opposite. Between the two global choices of which phase to translate, shifting time by \(1/2\) interchanges the choices and preserves all even tracks.

If the longest residual interval has length \(L>0\), each odd speed is strictly smaller than \(4r/L\). This gives all feasible speeds, independent of a work cutoff. If the residual has only rational isolated points, use \(Q\) equal to the least common multiple of their denominators. Adding \(2Q\) to an odd speed preserves all lifted lap parities at the points, while changing the speed. Thus a pair exists exactly if some odd representative modulo \(2Q\) can cover all the folded points. An empty residual admits any two odd tracks as completion. The code accepts any certified positive match and leaves a case unsettled if it reaches a work cap before proving an exclusion.

The implementation builds a single exact support index for the parent. A cell or endpoint remains in the residual precisely when all even tracks covering it were deleted. Deleting further even tracks only enlarges the residual, so a failed odd-pair test excludes the subtree of additional deletions. Strictness is checked on the residual intervals and on isolated ties in the exact rational sweep. Any recovered configuration is also verified by merging closed intervals at a smaller rational radius. [Folded solver](folded_odd_pair.py) · [Independent closed-cover verifier](../../runner/verify_cover.py)

## Recovering dependence between the two exposed contacts

If each surviving even phase can vary by at most \(w\), any time it can cover lies in its original open band expanded from radius \(r\) to radius \(r+w\). The folded residual of the expanded bands gives necessary phase intervals for the odd tracks. Every surviving deletion pattern, speed pair and interval pair still has to pass the original threshold, with one phase per track shared across all times.

For the truncated parent, the two contacts of speeds \(2\) and \(2n\) occur at \(t_1=1/[2(n+1)]\) and \(t_2=1/2-t_1\). At \(t_1\) the slow band ends where the fast band begins. At \(t_2\) their roles reverse. Write the two time delays as \(d_s,d_f\), assigning zero delay hypothetically to a deleted contact track. If \(d_s\le d_f\), test \(t_1+d_f\), which is the beginning of the fast band and at or after the end of the slow band. If \(d_f\le d_s\), test \(t_2+d_f\), the end of the fast band and at or before the beginning of the slow band. The bound \(2|d_f|+w<1-2r\) prevents the other band from wrapping into either test point. In both cases the time displacement is bounded by \(w/(2n)\).

For any other track of speed \(v\) with phase center \(p\) and allowed half-width \(h_v\), its distance to the origin at the corresponding moved test is at least
\[
                 \|vt_j+p\|-h_v-v\,w/(2n).
\]
Even tracks use \(h_v=w\) and the odd tracks use the independently derived phase intervals. If these lower bounds are at least \(r\) for both tests, the phase box cannot produce an open cover. For the 58-runner half-width \(1/118\), all 2,561 interval pairs surviving the folded test were excluded in this way. At 59 and 60 the quarter-radius tests excluded all remaining 329 and 404 interval pairs. In these runs all speed bounds and deletion branches were decided. [Exact run](../verification/folded-final.log)

## Fixed-phase tests and positive control

At zero retiming width the same folded test excludes the truncated parents at every \(n=58,\ldots,62\). It also excludes the 58-runner parent with the 58 unshifted even speeds \(2,\ldots,116\) and any two deletions, and two versions of the parent of 96 even speeds for target 94. The 94-runner tests use Poliakova's even phases with scales \(\delta=1/95\) and \(1/97\), retaining any 92 even speeds and adding any two odd tracks. At 58 the exact search also changes the common phase scale in the truncated rule to \(1/58,1/60,1/61\) while keeping the target at \(1/59\). [Exact run](../verification/folded-final.log) · [Poliakova's rule](https://arxiv.org/html/2609.23952v1#S3)

As a positive control, use the 96-even-speed parent at \(\delta=1/97\) and remove \(8,32,192\). The folded test rediscovers \(3,9\) at certain phases and independently verifies the 95-runner radius \(127/12288<1/96\). The construction size is already known. [Recovered certificate](../verification/folded-95-control.json)

A replay from the repository root at the widest proved width for 58 is

```sh
python3 research/phase-eleven/angular-localization/runner/folded_odd_pair.py 58 truncated /tmp/mathlab-58-folded.json \
  --even-halfwidth=1/118 --opposite-contacts
```
