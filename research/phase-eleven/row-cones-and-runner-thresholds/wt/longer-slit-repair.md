# A complete WT repair at physical radius \(1.96482a+o(1)\)

For every sufficiently large core radius \(a\), the canonical ramp-factor cutoff has a bounded even mass-one repair of exact energy \(4/3\), nonnegative autocorrelation, and physical support radius \((98241/50000)a+o(1)\). With \(\delta_a=a^{-3/2}e^{-\rho a}\), the autocorrelation error is \(\asymp\delta_a\); the exterior first moment and the infimum of the two-cover table excess are \(\asymp a\delta_a\). A deterministic symmetric table realizes the upper order. At prescribed window radius \(R\) the achievable autocorrelation and cost exponents are \(50000\rho/98241\), with the earlier \(R^{-3/2}\) and \(R^{-1/2}\) factors, respectively.

This improves the [radius \(1.9652a+o(1)\)](../../wide-board-interlacing/wt/affine-repair-radius.md). The unconditional optimal exponent remains open.

## Enclosing the first two branch heights

Use the [branch parameterization](../../../phase-ten/wt/arcsine-radius-barrier.md) in which \(y\) is the unique positive root on the first relevant sine lobe of
\[
            y\cot y=1+\log(y/\sin y),\qquad
            e^{2\rho}-(1+\rho)^2=y^2 .
\]
The first equation brackets \(y\) between \(7.46148928\) and \(7.46148930\). The function in the second equation is increasing for \(\rho>0\), and its values at \(2.0888430,2.0888431\) bracket the square of this whole interval. The next lobe has \(y_2>13.87905600\) and the same height equation gives \(\rho_2>2.6640680\). For later lobes the height is at least \(\log(6\pi)\). Therefore \(b=0.5752\) is an admissible first-cut length, since \(2.0888431+b<2.6640680\).

## Affine source and strict comparisons

For the [Green and Gaussian criterion](../../../phase-ten/wt/half-plane-cut-radii.md) use the following rational parameters.

| \(B\) | \(H\) | \(X\) | \(s\) | \(e\) | \(\tau\) | \(\zeta\) |
|---:|---:|---:|---:|---:|---:|---:|
| 1.96482 | 1.527371 | 1.912541 | 1.912529 | 0.035184 | 0.073486 | 0.0000002 |

The core cutoff is \(u_c=1.025\), and the declared source interval is \((1.10576,1.286275)\). On \([A,C]=[1.105778,1.286261]\) put mass \(M=0.095688\) with law \(M(1+\sigma(2p-1))\,dp\), \(p=(x-A)/(C-A)\), \(\sigma=0.129446\). Its physical density stays below one, hence below \(y/(2\pi)\). The support is compactly inside the source interval.

Use the [integral and concavity formulas](../../wide-board-interlacing/wt/affine-repair-radius.md#direct-bounds-on-the-two-active-potentials). Upper-bound the maximum of \(G(A+t(C-A))\) by its tangent at \(t=0.532655\), and upper-bound the maximum after subtracting \(\rho_{\mathrm{lo}}(A+t(C-A)-1)\) by the tangent at \(t=0.012757\). The value plus the absolute derivative bounds the tangent on the whole unit interval. Use the gain \(g=G(-e)\) in the source inequalities and subtract it from the first tangent bound to obtain an upper bound on \(L\). In the Gaussian tests use the lower and upper values of the variance obtained from the two branch-height endpoints.

The scalar bounds use rational intervals at resolution \(10^{-28}\), with each arithmetic operation rounded outwards. The branch signs use the sine and cosine series through their first 16 terms after reducing the argument by \(2\pi\) or \(4\pi\), with error padded by \(10^{-24}\) on the reduced interval \([0,1.4]\). The logarithms use dyadic reduction and the first 24 terms of the atanh series, where \(|(x-1)/(x+1)|<0.334\) after reduction. The remainder is bounded by \(2(0.334)^{49}/[49(1-0.334^2)]<10^{-22}\). The exponential on \([0,5.4]\) uses terms through degree 80 with error below \(10^{-24}\). The listed positive margins include the density bound and every source and Gaussian comparison. [Rational scalar enclosures](../verification/wt-scalar-bounds.json) · [Prepared Arb cross-check](check_radius.py)

The Green criterion yields a positive interior lag band at distance \(a+O(1)\), all-lag nonnegativity, and the support indicated above after smoothing and mass-preserving energy normalization. The [two-cover moment theorem](../../../phase-nine/wt/moment-cost.md) gives the matching table excess order. Taking \(a=(R-1)/(98241/50000)\) gives the prescribed-window-radius rate.
