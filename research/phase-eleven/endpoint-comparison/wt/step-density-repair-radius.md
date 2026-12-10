# A complete WT repair at physical radius \(1.96355a+o(1)\)

For all sufficiently large core radii \(a\), there is a bounded real even WT window of mass one and energy \(4/3\), with nonnegative autocorrelation at every lag and physical support radius at most \((39271/20000)a+o(1)\). With \(\delta_a=a^{-3/2}e^{-\rho a}\), it has autocorrelation error \(\asymp\delta_a\) and exterior first moment and optimal complete two-cover table excess \(\asymp a\delta_a\). The construction improves the radius \(1.96482a+o(1)\). At prescribed support radius \(R\), the two error bounds have exponential rate \(20000\rho/39271\), approximately \(1.06380946\), with factors \(R^{-3/2}\) and \(R^{-1/2}\), respectively.

The unconditional optimum still lies between this achievable rate and the [unconditional upper bounds](../../../phase-ten/wt/cost-forced-net-tails.md#a-rate-envelope-for-the-real-laplace-transform).

## Parameters and the source interval

Use the [Green and Gaussian criterion](../../../phase-ten/wt/half-plane-cut-radii.md#the-interval-of-radii-and-a-limit-on-universal-sampling) with a first cut of length \(0.5752\) and \(2.0888430<\rho<2.0888431\), \(7.46148928<y<7.46148930\), \(\rho_2>2.6640680\). The branch equations and sufficient bounds are as in the [preceding certificate](../../row-cones-and-runner-thresholds/wt/longer-slit-repair.md#enclosing-the-first-two-branch-heights). The new certificate checks their numerical signs again.

| \(B\) | \(H\) | \(X\) | \(s\) | \(e\) | \(\tau\) | \(\zeta\) |
|---:|---:|---:|---:|---:|---:|---:|
| 1.96355 | 1.526109136 | 1.912570709 | 1.912568709 | 0.036452 | 0.076140329 | 0.0000002 |

The source has 24 equal cells on \([1.104874264,1.300593112]\), inside the declared source interval \((1.104872264,1.300595112)\). Its densities are listed as rational decimals in the [certificate](check_step_density.py). They are positive and bounded by \(1.15<y/(2\pi)\). The core cutoff parameter is \(1.025\).

At fixed geometry and gain target the log-potential constraints are linear in the source densities. A finite grid suffices to propose densities, and the following verification bounds the continuum of test points. The source can raise density near the right edge while retaining the physical-cost margin on the left. This freedom yields the smaller radius.

## A certificate on the full continuous interval

For \(F(t)=t(\log|t|-1)\) with \(F(0)=0\), the integral of \(\log|t|\) over an interval is the difference of its \(F\)-values. Each uniform source cell \([l,r]\) contributes a density times the difference of two such integrals to \(G(x)\). The numerator term \(\int_l^r\log(2s-x-v)\,dv\) decreases in \(x\). The negative log-distance term \(-\int_l^r\log|x-v|\,dv\) increases to the cell midpoint and then decreases, by its derivative \(\log|x-r|-\log|x-l|\) away from the two endpoints. On a test interval in \(x\), bound the numerator at the left endpoint and the other term at the closest point to that cell midpoint. This bounds \(G\) pointwise on the entire test interval, including test intervals crossing a cell endpoint. For \(G(x)-\rho(x-1)\), subtract the linear term evaluated at the left endpoint and the lower height.

The [guarded Arb replay](../verification/analytic-checks.log) evaluated these bounds at 144 bits, accepting 2,917 dyadic intervals. It certifies positive margins above \(1.05\cdot10^{-6}\) for the upper contour and above \(1.06\cdot10^{-6}\) for the physical coefficient cost. The coarse margin at \(X\) exceeds \(3.9\cdot10^{-6}\) and the Gaussian switch margin exceeds \(1.79\cdot10^{-6}\). The remaining comparisons and output bounds are in the same receipt. For the outer mixed zone a lower bound for the entire left-hand expression in the Green criterion uses the linear term at \(2H\) and the quadratic penalty at \(B+u_1\).

All hypotheses of the Green criterion follow. It supplies the bounded real even window after mass-preserving energy normalization and a positive lag band at distance \(a+O(1)\). The [two-cover moment theorem](../../../phase-nine/wt/moment-cost.md) yields the matching table excess order. Taking \(a=(R-1)/(39271/20000)\) gives the claimed rates at prescribed radius.
