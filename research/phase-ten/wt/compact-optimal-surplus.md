# Compact support of the optimal WT cover surplus

Fix a target \(B\) from the [positive-measure projection theorem](positive-measure-projection-cost.md). Let \(\tau_*\) be the optimal positive measure, \(v=\tau_*-\mu\in H^{-1}(\mathbb R)\), and \(G=B*v\in H^1(\mathbb R)\). The optimal positive-half-line cover is \(1+G/2\).

There is a finite \(L_B\) such that
\[
             \operatorname{supp}G\subset[-1,L_B].
\]
On each open half-line \(G'\) has a Lipschitz representative with a finite one-sided trace at zero. The correction \(v\) is a possible atom at zero plus a bounded density supported on \([0,\infty)\), and its density decreases exponentially at positive infinity. For each smooth interior target, including a target with signed reference measure \(\mu\), and every sufficiently large \(r\), there is a complete finite table of declared radius \(O_B(r)\) with
\[
 \|V_r*V_r-B\|_\infty+\|(1+|t|)(V_r*V_r-B)\|_1=O_B(e^{-c_Br}),\qquad
       |\Delta_r-\mathcal C(B)|=O_B(r e^{-c_Br})
\]
for some \(c_B>0\). Both covers and the energy normalization hold exactly.

## A second-order equation for the projection potential

The projection gives \(G\ge0\) on \([0,\infty)\), and \(\tau_*\) is concentrated on its zero set there. Since \(B\) is supported on \([-1,1]\) and \(v\) on \([0,\infty)\), distributional convolution already gives \(G=0\) on \((-\infty,-1)\). Write \(\mu=\delta_0+m(t)\mathbf1_{t>0}\,dt\), where \(m\) is bounded and tends to two.

The inverse covariance multiplier has the expansion
\[
 \frac1{\widehat B(\xi)}
   =\frac{\xi^2}{4}+\frac{\xi\sin\xi}{2}
            +\frac{\cos\xi-\cos(2\xi)}2+M_B(\xi),\qquad M_B\in L^2.     \tag{1}
\]
In fact \(M_B(z)=O((1+|\Re z|)^{-1})\) on a fixed narrow horizontal strip. To see this, \(1/\widehat B-1/\widehat A\) is rapidly decreasing there since \(\widehat B/\widehat A-1\) is rapidly decreasing and the ratio is bounded away from zero. Put \(u(z)=\widehat U(z)=(1-e^{-iz})/(iz)\) and \(u_-(z)=u(-z)\). The identity \(1/\widehat A=z^2/[4(1-u)(1-u_-)]\) gives at horizontal infinity the expansion of the reciprocal product through degree two in \(u,u_-\), with error \(O(|z|^{-3})\) before multiplying by \(z^2/4\). The linear and quadratic terms give exactly the two trigonometric expressions in (1). All functions are analytic on a smaller fixed strip, using the removable value at zero.

Put \(J=\mathcal F^{-1}[(1/\widehat B-\xi^2/4)\widehat G]\). At first \(J\in L^2\) by \(G\in H^1\) and the multiplier bound \(O(1+|\xi|)\). In distributions on the full line,
\[
                       v=-G''/4+J.
\]
On \(x>0\) this gives \(G''=q\,dx-4\tau_*\), where \(q=4(m+J)\) has \(L^2\) norm bounded uniformly on all positive intervals of length one. On the open set \(\{x>0:G(x)>0\}\) one has \(G''=q\).

For completeness, the one-dimensional contact condition removes every singular measure in \(G''\) on the open half-line. Locally \(G'\) has bounded variation since \(G''\) is a Radon measure. At each contact point \(x>0\), its two traces satisfy \(G'(x-)\le0\le G'(x+)\), by nonnegativity of \(G\) and \(G(x)=0\). The nonpositive jump imposed by \(G''\le q\,dx\) forces both traces to be zero. On each open positive component \(G'\) is absolutely continuous locally, with derivative \(q\). There are no jumps anywhere, so take the continuous representative of \(G'\). On a compact \([u,w]\subset(0,\infty)\), integrate \(q\) on the intersections with these components. Every complete component inside \([u,w]\) contributes zero by its two zero endpoint derivatives and integrability of \(q\). The partial components at the endpoints contribute \(G'(w)-G'(u)\) in total, also when the two endpoints lie in one component. Summation is absolutely convergent by \(\int_u^w|q|<\infty\). Hence
\[
          G''(x)=q(x)\mathbf1_{\{G>0\}}(x)\quad\text{a.e. on }(0,\infty)
\]
as a weak derivative, and \(G\in H^2_{\rm loc}(0,\infty)\). In particular \(G'\) is uniformly \(1/2\)-Hölder on positive intervals of unit length. Since \(G'\in L^2\), this implies \(G'(x)\to0\) uniformly on the positive tail.

## The end of the positive region

Inverting (1) decomposes \(J\) into
\[
 \tfrac14[G'(x-1)-G'(x+1)]
   +\tfrac14[G(x-1)+G(x+1)-G(x-2)-G(x+2)]
   +\mathcal F^{-1}(M_B\widehat G)(x).
\]
The last function is continuous and tends to zero, since \(M_B\widehat G\in L^1\) by Cauchy–Schwarz. The other terms tend to zero at positive infinity by \(G\in H^1\) and the preceding derivative estimate. Thus \(q=4(m+J)\) has essential infimum at least \(2\) on some sufficiently far positive half-line. Every positive component wholly in that region has \(G''\ge2\). A bounded component with two zero endpoints is impossible by strict convexity. An unbounded component would make \(G'\) grow without bound. At most the component crossing the start of the region can meet it, and that component must terminate at a finite point. This proves the stated compact support.

On \((-\infty,0)\), \(G''=4J\in L^2\). On \((0,\infty)\), the compact support and the preceding weak derivative formula now give \(G''\in L^2\). In particular \(G'\) is bounded on both sides and has finite traces at zero. The displayed inversion formula then gives a bounded \(J\) everywhere up to null sets. Hence \(G''\) is bounded on both open half-lines, proving the Lipschitz derivative assertion. The sole possible singular measure in the full-line \(G''\) is its derivative jump times \(\delta_0\). Thus \(v\) is also an atom at zero plus a bounded density. More specifically the density of \(\tau_*\) on \(x>0\) is \((m+J)\mathbf1_{\{G=0\}}\).

The compact support and finite measure \(G''\) imply \(|\widehat G(z)|\le C_B(1+|\Re z|)^{-2}\) on the chosen strip, by integrating the second derivative as a distribution. Consequently \(M_B\widehat G=O_B((1+|\Re z|)^{-3})\) there. Inverting on shifted horizontal lines gives an exponentially decreasing physical-space remainder. Outside the compact supports of \(G''\), the translates of \(G'\), and the translates of \(G\), this remainder is the entire correction \(v\). This proves the exponential tail.

## Direct recovery of optimal cost

The optimal infinite shoulder is
\[
             P_{\rm opt}=P_B+\tfrac12 W_B*v,\qquad P_B=W_B*\mu/2 .
\]
The new increment is \(L^2\) and exponentially bounded outside a fixed central interval. For the atom use the tail of \(W_B\), and for the density use the weighted \(L^1\) bound of \(W_B\) and the exponentially weighted \(L^\infty\) bound of the density of \(v\). The surplus on the positive half-line is \(G/2\), compactly supported and Lipschitz, with its actual endpoint value at zero. The projection identity gives exactly \(\mathcal C(B)\) for this infinite shoulder.

Use the [finite recovery for an interior target](exact-interior-cost.md) with this single shoulder for all radii. Its window approximation has error \(p_r=O_B(e^{-c_Br})\) in first-moment weighted \(L^1\) and \(L^2\). Clip the shoulder to its constants at distances \(O_B(r)\) and mollify with \(L^2\) error \(O_B(p_r)\), using its exponential tails. Before the positive cover correction the discrepancy from \(1+G/2\) on the positive half-line is \(O_B(p_r)\) uniformly. Past distance \(O_B(r)\) the cover equals one and the prescribed surplus vanishes. The same nonnegative square correction ensures both covers and changes the shoulder by \(O_B(p_r\sqrt r)\) in \(L^2\). The \(K\)-integral of the difference of the actual and prescribed surplus is \(O_B(rp_r)\) in absolute value. Under the exact-energy dilation \(1+O_B(p_r)\), the change in \(G\) is \(O_B(p_r)\) in uniform and \(L^1\) norms by compact support and Lipschitz continuity. The atom value is preserved under dilation. The [renewal dilation bound](small-shift-cost.md) gives a change of \(O_B(p_r)\) in the residual norm, in addition to its simultaneous length rescaling. The exterior slack is \(O_B(p_r)\), as is the final autocorrelation error in the two stated norms. The exact symmetric-table slack identity now gives \(|\Delta_r-\mathcal C(B)|=O_B(rp_r)\), as claimed.
