# Exact radius spacing for runner phase boxes

Let \(v_1,\ldots,v_n\) be distinct positive integer speeds and let the \(i\)-th phase range over a rational box \(p_i+[-w_i,w_i]\) modulo one. Let \(P\) be a common integer denominator of the \(p_i,w_i\), \(V=\operatorname{lcm}(v_1,\ldots,v_n)\), and \(B_{\max}=2\sum_i V/v_i\).

**Theorem.** The minimum covering radius \(r_*\) over the full continuous phase box is a fraction with denominator of the form \(P B\) before reduction, where \(1\le B\le B_{\max}\). For a reduced rational target \(h/q\), strict improvement is possible exactly when the same phase box permits closed coverage at
\[
                     \frac hq-\frac1{qP B_{\max}}.                  \tag{1}
\]
This converts an open coverage question to one exact closed coverage test and provides a certified separation from equality.

Use time shifts \(d_i\) in place of phase shifts, so \(|d_i|\le w_i/v_i\) and the lifted interval for lap \(k\) has endpoints \((k-p_i\pm r)/v_i+d_i\). There are finitely many possibly relevant laps because the boxes are bounded and \(r\le1/2\). Fix a chain of intervals that begins with one covering zero, ends with a right endpoint at least one, and satisfies the forward overlap inequalities. The chain is sufficient for coverage. Whenever its running maximum of right endpoints increases, the interval that raises the maximum joins the already covered portion of the unit interval. In the reverse direction any closed cover supplies such a chain by extending the right endpoint until it reaches one.

With one anchor coordinate for the seam, every phase bound or chain inequality is a directed difference bound. Its right-hand side has the form \(a/(PV)+rb/V\) with \(a\in\mathbb Z\) and \(b\ge0\) an integer. A forward link from \(i\) to \(j\) uses slope \(1/v_i+1/v_j\), and an endpoint against the anchor uses slope \(1/v_i\). A phase bound has slope zero. Feasibility is equivalent to nonnegative cycle weights, and suffices to check simple directed cycles. Each speed appears at most once as a vertex of a simple cycle, so the total slope of a cycle is \(B/V\) with \(B\le B_{\max}\). A cycle of positive slope gives a radius floor of the form \(-A/(PB)\). If a chain is feasible at some radius, its smallest radius is the maximum of zero and those floors. Minimizing over finitely many chains yields the stated denominator, since total band measure gives \(r_*\ge1/(2n)>0\). If \(r_*<h/q\) the two distinct fractions differ by at least \(1/(qPB_{\max})\), which proves (1).

## Retaining the additional multiple

**Proposition.** For \(n=58,60\), start with the [truncated affine even parent](../../angular-localization/runner/folded-odd-pair.md), retain the new even speed \(2(n+1)\), delete four ordinary even tracks, and add two different odd speeds at arbitrary phases. At each of the new track's fixed phases \(0,\pm1/[2(n+1)]\), the exact half-circle test at the target excludes every deletion pattern with the other even phases fixed.

The former contact lattice \(k/[2(n+1)]\) is covered by the new track at phase zero. The full parent already leaves a residual that no admissible odd pair can cover, so no deletion improves it. This accounts for 455,126 masks at 58 and 521,855 at 60 for each fixed phase. [Folded search](retain-multiple.py) · [Initial log](../verification/phase21.log) · [Completed three-phase replay](../verification/critical21-restored.log)

The independent retiming scout returned the first twelve relaxed boxes at each of three even half-widths \(1/[10(n+1)]\), \(1/[5(n+1)]\) and \(1/[2(n+1)]\). All 36 boxes per size were infeasible under the exact radius in (1). This excludes each box throughout its specified continuum. The wider retiming family remains open. The same solver accepted the fixed phases of the independently known 95-runner strict cover, which passed the rational interval merge. [Box search](critical-boxes.py) · [Full replay](../verification/critical21-all.log) · [Positive control](../verification/critical-control-95.json)
