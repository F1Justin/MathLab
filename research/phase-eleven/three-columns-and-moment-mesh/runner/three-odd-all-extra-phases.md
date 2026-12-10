# Three odd runners and a freely phased extra even multiple

**Theorem.** Let \(n=58\) or \(60\). Take the even tracks of the [truncated affine threshold construction](../../row-cones-and-runner-thresholds/runner/truncated-affine-threshold.md), including speed 128 and excluding 8, 32 and 96. Delete any two of these \(n-2\) tracks and keep the surviving phases fixed. Add the even speed \(2(n+1)\) with arbitrary real phase and any three distinct positive odd speeds with arbitrary real phases. No such \(n\)-runner configuration has covering radius strictly below \(1/(n+1)\).

The speed bounds below cover all positive integers where the solver issues an exclusion. The computation verifies all \(1540\) deletion pairs at 58 and all \(1653\) at 60 over the full circle of phases for the extra even track. This excludes the proposed extra-multiple mechanism with three odd tracks and those fixed ordinary even phases. Other even rosters, changes to their phases, and the unrestricted sizes remain open. [Exact solver](three_odd.py) · [Guarded complete replay](../verification/three-odd-58-60-full-phase.log)

## The two-copy requirement produces a middle-speed bound

At radius \(r=1/(n+1)\), fold \(t=x/2,(x+1)/2\) to one point \(x\) on the unit circle. The even tracks have identical positions on both copies. Any odd track covers at most one copy, since \(r<1/4\), and its folded open bands are given by \(\|vx+2p\|<2r\). Every point of the folded even residual therefore needs at least two of the three odd tracks. For speeds \(u<v<w\) each pair in particular covers the folded residual at least once.

On any interval of length \(L>0\), one folded track of speed \(j\) covers measure at most \(4rL+4r/j\), by splitting into full periods and a remainder. Summing all three bounds for the double coverage, and the two faster bounds for a single coverage, gives
\[
 u\le\frac{6r}{(1-6r)L},\qquad v\le\frac{8r}{(1-8r)L} .
\]
The largest positive-length residual component gives the smallest such bounds. Round down and let \(V\) be the resulting bound on \(v\).

To cap \(w\), choose a rational erosion distance \(\delta\) and probes at least \(\delta\) inside the folded residual. At the enlarged radius \(r+V\delta\), test whether two distinct odd tracks of speeds at most \(V\) can cover both copies of every probe. This uses the [folded parity criterion](../../angular-localization/runner/folded-odd-pair.md): each speed must cover every folded probe, and the two vectors of lap parities must agree up to an overall flip. The speeds run through a finite list. If there is no such pair, for any phases of the two slower trajectories some copy of a probe is missed by both at the enlarged radius. Their speeds are at most \(V\). They consequently miss the whole original interval of length \(\delta\) corresponding to the folded interval of radius \(\delta\) at that probe, by the Lipschitz bound in time. The faster track must cover that interval inside a single open band, so \(w<2r/\delta\). The algorithm starts with \(\delta\le1/(64V)\), keeping the parity test's arcs short, and halves \(\delta\) as needed. If this cap discovery fails within the configured computational bound, the branch remains unresolved and further deletions are still tested.

## Whole-phase exclusion

Phase boxes for the extra speed have centers \(j/(n+1)\), \(0\le j\le n\), and half-width \(r/2\). They cover the full phase circle. In a given box, take the union of that speed's possible open bands, thus enlarging the bands at the center to radius \(3r/2\). Equivalently use the union of the open bands of radius \(r\) at the two endpoint phases, which overlap in each period. This relaxation can only shrink the missed set. A fixed absence of a three-odd open cover of that smaller residual therefore holds throughout the continuous box, with one common phase per track in the original problem.

Run the [exact rational support sweep](../../angular-localization/runner/folded_odd_pair.py) at each box, leaving the two virtual extra tracks undeletable. At an exclusion prefix of deletions, every further deletion only enlarges the residual. For all decided prefixes, the bounds on \((u,v,w)\) produce a finite speed list. On the original circle include both copies of every residual endpoint and singleton as probes. The [strict phase-cell enumerator](../../full-height-columns/runner/three_open_helpers.py) covers all phases for these probes, because a strict solution can be perturbed away from the finitely many cell boundaries. In the replay each resolved prefix fails already on the endpoint masks. The branches with an unproved cap are the full undeleted cores. Every first deletion is decided, so no final roster is left unresolved.

Strict open coverage at \(r\) is equivalent to a covering radius below \(r\) by compactness. The proof uses rational endpoints and the whole continuous phase boxes throughout.
