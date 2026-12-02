# Independent audit of the stationary two-branch Gamma folds

The [stationary-fold theorem](../ordered/stationary-two-branch-folds.md) gives one transverse recovery per half-period of the conjugate phase throughout the stated real tube. I checked the sign of the mark curvature, the coefficient transfer to four terms, the derivative errors and the conversion back to physical coordinates. The fixed finite bands are chosen before the row limit. The same analysis identifies a crossing of four arms in the complex limiting zero measure at the stationary mark.

## Sign, order and separation of the bands

Write \(w=w_+\), \(g=X'(w)+s_\kappa\lambda Y'(w)\), \(L=w'/w=-s_\kappa Y/(wg)\) for a mark derivative. Differentiating this logarithmic derivative gives
\[
 L'=L\{(Y'/Y)w'-w'/w-[(X''+s_\kappa\lambda Y'')w'+s_\kappa Y']/g\}
    =L^2(2wY'/Y-1-w(X''+s_\kappa\lambda Y'')/g).
\]
Here \(Y=e^w(1+O_j(\eta^m e^{-\eta\Re\zeta}))\) and likewise \(Y'/Y=1+O_j(\eta^m e^{-\eta\Re\zeta})\). The polynomial contribution to \(w g_w/g\) is bounded; its exponential contribution is \(O_j(\eta e^{-b\eta})\). Thus when \(h=\Im L=0\), \(L\) is real and nonzero, and \(\Im L'=(2q\eta+O_j(1))L^2>0\). The common simple conjugate pair is separated from every other denominator root by the Lambert and polynomial root classification on the selected compact interval strictly left of \(-be^{-b}\).

The exponentially small perturbation of the polynomial root extends to fixed complex \(\eta\)-disks. Its derivative and the derivative of the analytic error in \(L=-e^{(\zeta-1)(\eta+1)}(1+O(1/\eta))/\eta\) consequently have the bounds needed to differentiate the normalized sine approximation. With \(T_l=l\pi/q-1, E_l=e^{-b(T_l+1)}\), at the critical curve this yields \(h_\eta=-(-1)^l q E_l/T_l(1+O(1/T_l))\) and \(a=h_\lambda=2q E_l^2/T_l(1+O(1/T_l))\). Hence \(d\eta_l/d\lambda=2(-1)^l E_l(1+O(1/T_l))\). In particular every sufficiently high band has positive length and the bands are disjoint since the centers are separated by \(\pi/q\). Along its stationary curve the term from \(\lambda_s'\) vanishes and \(\Theta_s'=-q/\eta^2+O(\eta^{-3})\).

## Four local singular terms and exact transverse roots

The coefficient ratio of a local term of order \(r\) to the leading binomial factor is exactly
\[
 [z^n](1-z)^{r-\kappa}/[z^n](1-z)^{-\kappa}
        =\prod_{a=1}^{r}(\kappa-a)/(n+\kappa-a).
\]
For each of the two roots, subtracting orders \(0,1,2,3\) leaves singular size \(O(|1-w/w_\pm|^{4-\Re\kappa})\). On the circle of relative radius \(1/n\) the length gives coefficient error \(O(n^{\Re\kappa-5}|w_\pm|^{-n})\). The outer radial slit contributes the same by integration of \(t^{4-\Re\kappa} e^{-c n t}\) from \(1/n\) upwards. Exponent variations on a compact band with \(\Re\kappa>5\) preserve these bounds, also at integer exponents where the slit jump vanishes. The other root's local models are analytic at this tip and may be integrated around it. Dividing by \(d_n(\kappa)\asymp n^{\Re\kappa-1}\) in modulus gives order \(n^{-4}\). On complex parameter disks of radius \(c/n\), multiplication by \(e^{nM}\) leaves both exponential magnitudes bounded, giving \(O(n^{k-4})\) after \(k\) derivatives. The effective amplitude has a nonzero analytic logarithm on a slightly smaller fixed tube, since it differs in all fixed derivatives from the initial amplitude by \(O(1/n)\). Its phase and the positive normalization use both conjugate branches analytically.

At a genuine multiple root, \(\cos p_n=O(n^{-4})\) implies \(|\sin p_n|\ge1/2\), hence \(|p_{n,\lambda}|=O(n^{-3})\). The lower bound \(p_{n,\lambda\lambda}\gg_l n\) places it within \(O_l(n^{-4})\) of the unique stationary mark of \(p_n\). Its shape is within \(O_l(n^{-5})\) of the associated center \(P_n=(k+1/2)\pi\), using \(|P_n'|\gg_l n\). Conversely on the chart \(v=P_n-(k+1/2)\pi\), \(\xi=\sqrt n(\lambda-\lambda_{s,n})\), the frozen normalized model is \(\sin(v+a\xi^2/2)\) up to sign. The Jacobian of the function and its \(\xi\)-derivative has determinant of magnitude \(a>0\) at zero. The compactness of each fixed band makes the inverse bound uniform over the centers. The derivative estimates for the remainder and Taylor expansion yield the requisite \(C^2\) stability, so each chart contains exactly one transverse fold and the exclusion locates every real-mark multiple root of the tube in such a chart. Centers are spaced by order \(n^{-1}\) in \(\eta\). This proves the half-period count, including distinctness of the shapes.

At a simultaneous zero of the row and its mark derivative, multiplication by a nonvanishing analytic normalization cancels in the quotient of the first shape derivative and the second mark derivative. Since \(t=s_\kappa\lambda\) and \(d\kappa=X'(\eta)d\eta\), the extra drift of physical mark makes zero contribution there. Thus, uniformly over folds in each fixed compact interior band,
\[
 -2 R_\kappa/R_{tt}
      =\frac{2s_\kappa^2}{X'(\eta)}\frac{-\Theta_s'(\eta)}{a(\eta)}
             +O_l(n^{-1})>0.
\]
At an individual fold the two real roots for increasing \(\kappa\) consequently split with leading coefficient \(\sqrt{-2R_\kappa/R_{tt}}\) in \(\sqrt{\kappa-\kappa_{\rm fold}}\). On a fixed band the expression converges uniformly to the positive continuous function of the fold location specified by this formula. In particular it has a single limit along each sequence whose locations converge. Sending \(l\to\infty\) **after** the row limit gives for this positive coefficient
\[
       \sqrt{X'(\eta)/\eta}\,e^{-(1-b)\eta+b}
                    (1+O_j(1/\eta)),
\]
using the preceding estimates for \(a\) and \(\Theta_s'\). Consequently there is no uniform positive lower splitting coefficient across all the narrow high-shape bands.

## A four-arm crossing and the finite-row square-root scale

For each fixed shape in the interior of one of these bands, the two inverse roots remain jointly separated from all other roots on a complex marking disk about \(\lambda_s\). Define the holomorphic phase by \(\Theta=(\log w_+-\log w_-)/(2i)\), real on the real diameter. Its simple stationary point has \(\Theta'=0,\Theta''=a>0\). The local coordinate
\[
        Z=(\lambda-\lambda_s)
        \sqrt{\frac{2(\Theta(\lambda)-\Theta_s)}
                         {a(\lambda-\lambda_s)^2}}
\]
uses the analytic square root equal to one at the center. It preserves conjugation, and \(\Theta=\Theta_s+aZ^2/2\). Equality of the two root moduli is exactly \(\Im\Theta=0\), so the support consists locally of the real and imaginary \(Z\) axes. In the original plane the nonreal arc crosses the negative real ray at right angles. On each of the four arms the two-branch density is exactly
\[
             \frac{j}{\pi}|d\Theta|
                      =\frac{j a}{\pi}|Z|\,|dZ| .
\]
The center has no atom by continuity of the potential. Thus each arm in \(|Z|<d\) carries mass \(j a d^2/(2\pi)\) for all sufficiently small fixed \(d\). The physical mark dilation transfers the same mass. [Fixed-cutoff zero law](../ordered/fixed-cutoff-zero-measure.md)

For this fixed shape let \(\varphi_n=n\Theta_s-\psi_n(\lambda_s)\). Along each subsequence on which \(\varphi_n\) converges modulo \(\pi\) to \(\varphi\), the row in the complex coordinate \(\xi=\sqrt n(\lambda-\lambda_s)\), after the same analytic normalization and real signs, tends locally uniformly to \(\cos(\varphi+a\xi^2/2)\). Indeed \(n\Im\Theta=O_l(|\xi|^2)\) on compact complex disks in this variable, since its first derivative vanishes at \(\lambda_s\). The cut transfer therefore still gives uniform \(O_l(n^{-4})\) error on those disks and Taylor expansion gives the stated phase. Each nonzero simple zero of this cosine attracts one actual zero. When \((k+1/2)\pi>\varphi\), the two limiting roots are real, so conjugation makes the two nearby actual roots real. When \((k+1/2)\pi<\varphi\), the actual conjugate pair has purely imaginary limiting \(\xi\). This describes the finite-row neighbors on both crossing arms, in addition to the double roots attained when the shape is varied.
