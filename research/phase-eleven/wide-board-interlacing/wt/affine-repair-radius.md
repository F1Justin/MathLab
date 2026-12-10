# A complete WT repair at radius \(1.9652a+o(1)\)

For every sufficiently large core radius \(a\), there is a bounded even mass-one repair of the canonical ramp-factor cutoff with exact energy \(4/3\), nonnegative autocorrelation at all lags, and physical radius at most \((4913/2500)a+o(1)\). With \(\delta_a=a^{-3/2}e^{-\rho a}\), the autocorrelation error is \(\asymp\delta_a\), the exterior first moment and optimal two-cover table excess are \(\asymp a\delta_a\), and a deterministic compact symmetric table realizes that upper order. At prescribed physical radius \(R\) the autocorrelation and table cost bounds have exponent \(2500\rho/4913\), improving the [prior \(500\rho/983\) construction](../../../phase-ten/wt/green-radius-1966.md).

Use the [Green criterion](../../../phase-ten/wt/half-plane-cut-radii.md) with first-cut length \(b=0.57\), \(2.088<\rho<2.09\), and carrier \(y>7.46\). The [preceding branch bounds](../../../phase-ten/wt/green-radius-1966.md#a-longer-admissible-slit) supply these inequalities. The source uses mass \(M=0.094851\) on \([A,C]=[1.105456,1.282481]\) with the law \(M(1+\sigma(2p-1))\,dp\), \(\sigma=0.146427\), \(p=(v-A)/(C-A)\). All the declared decimal parameters are rational. The full list is in the [certificate](check_affine_radius.py).

## Direct bounds on the two active potentials

Put \(w=C-A\) and \(x=A+tw\). Write \(I(N,\sigma)=\int_0^1(1+\sigma(2p-1))\log(N-wp)\,dp\). Integrating \(1,p\) against the logarithm gives
\[
 I(N,\sigma)=\frac{1-\sigma}{w}[F]_{N-w}^{N}
       +\frac{2\sigma}{w^2}\bigl(N[F]_{N-w}^{N}-[K]_{N-w}^{N}\bigr),
\quad F(z)=z(\log z-1),\quad K(z)=\tfrac12 z^2\log z-\tfrac14z^2 .
\]
The gain is \(g=M(I(2s+e-A,\sigma)-I(C+e,-\sigma))\). On the source, the potential is
\[
\begin{split}
 G(x)/M &= I(2s-x-A,\sigma)+1-\log w
      -t\log t-(1-t)\log(1-t)\\
 &\qquad+\sigma\left(t-\tfrac12+t(1-t)\log\frac{t}{1-t}\right).
\end{split}
\]
It is concave in \(t\). The logarithmic integral is concave, the entropy has second derivative \(-1/(t(1-t))\), and the second derivative of the affine-density term before multiplication by \(\sigma\) has absolute value at most \((1+2/\exp(1))/(t(1-t))\). The latter follows from \(|t(1-t)\log(t/(1-t))|\le 1/\exp(1)\). Since \(|\sigma|<1/2\), the entropy dominates. The same concavity holds after subtracting \(\rho_{\rm lo}(x-1)\). For each maximum the certificate evaluates a rational interior tangent, and bounds it on \(0\le t\le1\) by its value plus the absolute slope.

The logarithms use the first 32 terms of the atanh series after dyadically rescaling to \([1,2]\). The omitted tail is bounded by \(2\cdot3^{-65}/(65(1-1/9))\) per logarithm before undoing rescaling, so the final error is below \(10^{-25}\) per call. The linear combinations in the two potentials and their derivatives have coefficient sums below \(10^3\) at the displayed parameters. The certificate uses a \(10^{-12}\) outward debit in each comparison. This proves positive margins in both source bounds and every Gaussian comparison, including the required switching margin. [Rational output](../verification/wt-radius.json)

Apply the Green repair and the moment-cost theorem with \(2^{-q}\le\delta_a\). The returned window retains the exact energy, all-lag nonnegativity and both covers. Taking \(a=(R-1)/(4913/2500)\) gives the prescribed-radius bounds \(R^{-3/2}e^{-2500\rho R/4913}\) for the autocorrelation error and \(R^{-1/2}e^{-2500\rho R/4913}\) for the cost excess. The unrestricted optimal exponent remains open.
