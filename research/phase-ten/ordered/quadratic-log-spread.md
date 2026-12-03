# An exact law for the spread of threshold-two zeros as the Gamma shape changes

In the scaled quadratic marking \(P_n(x)=[w^n](1-w-xw^2U(\eta w))^{-a}\), let \(T_\eta\) have the positive limiting root-magnitude law, with \(U(z)=2(e^z-1-z)/z^2\). Its geometric mean is exactly one for every \(\eta\ge0\). The variance of its logarithm is
\[
        \operatorname{Var}(\log T_\eta)
           =\frac{\pi^2}{3}+4\int_0^\eta\frac{\log U(v)}{v}\,dv.        \tag{1}
\]
This variance strictly increases. Its small-shape expansion starts with \(\pi^2/3+4\eta/3+\eta^2/18+O(\eta^3)\). At large shape it is \(4\eta-4(\log\eta)^2+4\log(2)\log\eta+C+o(1)\). The same variance holds for the physical Gamma marking \(2T_\kappa/\kappa\) at \(\eta=\kappa\); its mean logarithm is \(\log(2/\kappa)\).

For \(0<\operatorname{Re}p<1\) the full Mellin formula is
\[
   M_\eta(p)=\mathbb E[T_\eta^{-p}]
     =\frac{2\sin(\pi p)}{\pi}
       \int_0^1\frac{w^{2p-1}U(\eta w)^p}{(1-w)^p}\,dw .              \tag{2}
\]
For every real \(-1/2<p<1\), \(p\ne0\), these Mellin moments are strictly increasing in \(\eta\). Thus both the positive fractional moments below \(1/2\) and the inverse fractional moments below 1 increase. Any two different positive shape scales have crossing distribution functions.

## Proof

The [Stieltjes formula](quadratic-bulk-law.md) reads \(S_\eta(s)=\mathbb E[1/(s+T_\eta)]=-2w'(s)/w(s)\), where \(w+s w^2U(\eta w)=1\). It continues to \(\eta=0\) directly from the quadratic \(1-w-xw^2\). Integrating from 0 gives \(L_\eta(s)=\mathbb E\log(1+s/T_\eta)=-2\log w(s)\). At positive infinity \(w(s)\sim s^{-1/2}\). The law has a gap at zero and tail \(O(t^{-1/2})\), so \(\mathbb E\log(1+T_\eta/s)\to0\). The identity
\[
   L_\eta(s)=\log s-\mathbb E\log T_\eta+\mathbb E\log(1+T_\eta/s)
\]
gives the asserted zero logarithmic mean.

For \(0<\operatorname{Re}p<1\), integrate \(s^{-p}S_\eta(s)\) on the positive ray. The beta integral contributes \(\pi/\sin(\pi p)\) times \(M_\eta(p)\). Change variable to \(w\) from 1 to 0 and use \(s=(1-w)/(w^2U(\eta w))\) to obtain (2). For any \(\eta_2>\eta_1\), subtract (2) at its endpoints and integrate its derivative in \(\eta\). The resulting identity
\[
 M_{\eta_2}(p)-M_{\eta_1}(p)=
  \frac{2p\sin(\pi p)}{\pi}\int_{\eta_1}^{\eta_2}\!\int_0^1
       \frac{w^{2p}U(\eta w)^{p-1}U'(\eta w)}{(1-w)^p}\,dw\,d\eta      \tag{3}
\]
extends analytically to \(-1/2<\operatorname{Re}p<1\). Indeed the right integral now converges on the full strip and the left Mellin transforms are holomorphic there by their endpoint and tail bounds. The integrand is positive on the real range and \(p\sin(\pi p)>0\) on either side of zero. The coefficient of \(p^2\) in (3) equals \(2\int_{\eta_1}^{\eta_2}\log U(\eta)/\eta\,d\eta\), by integrating \(U'(\eta w)/U(\eta w)\) over \(w\). It is one half of the difference of logarithmic variances. At \(\eta=0\) the beta integral gives \(M_0(p)=\Gamma(1+2p)/\Gamma(1+p)^2\), whose logarithmic second derivative at zero is \(2\sum_{m\ge1}m^{-2}=\pi^2/3\). This proves (1). Its endpoint expansions follow by expanding \(U(v)=1+v/3+v^2/12+O(v^3)\) and \(\log U(v)=v-2\log v+\log2+O((1+v)e^{-v})\), respectively.

The crossing can also be seen at the two actual ends of the support. Its lower endpoint is the maximum of \((w-1)/(w^2U(\eta w))\) over \(w>1\). This follows either from the positive double-root equation or from the two positive real branches meeting at the unique lower crossing of the [Lambert description](quadratic-all-shapes-asymptotic.md); the expression vanishes at both ends and its only positive stationary value corresponds to that meeting. For \(\eta=0\) the maximum is \(1/4\). At a maximizing \(w\) for a larger \(\eta\), the expression at the smaller \(\eta\) is strictly larger, so the lower endpoint strictly decreases. Near that lower end the bigger shape has larger distribution function, while at large \(t\) it has the larger upper-tail coefficient \((\eta+3)/(3\pi)\). Continuity gives a crossing. Alternatively strict increase of a positive moment and an inverse moment in (3) already rules out either stochastic ordering.
