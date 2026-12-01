# Complete WT tables with cost smaller than linear in the autocorrelation error

For every \(1<\sigma\le5/3\) there are bounded even windows \(V\) with exact mass one, exact energy \(4/3\), compact support, and \(V*V\ge0\) everywhere, such that
\[
 \varepsilon=\|V*V-A\|_1+\|V*V-A\|_\infty\longrightarrow0,\qquad
 \inf_{\rm tables}\Delta\ \asymp\ \int_1^\infty x(V*V)(x)\,dx
                                \ \asymp\ \varepsilon^\sigma .
\]
The upper bound is realized up to constants by deterministic symmetric tables meeting both WT covers; the declared radii and window radii are \(O_\sigma(\log(1/\varepsilon))\). The lower bound includes arbitrary admissible tables for the specified window. This gives rates strictly below the linear and \(\varepsilon\log(1/\varepsilon)\) conversions obtained previously. The construction uses signed corrections to the **table profile**, while the window is smoothed by a positive probability measure.

## Perturbing the window and its tail

Write \(k\ge2\) for the real number with \(\sigma=(k+3)/(k+1)\). Fix \(0<\gamma<\rho/2\) and \(0<b<\gamma/(k+3)\). At large source radius \(r\), put
\[
 h=e^{-br},\qquad a=h^k,\qquad p=e^{-\gamma r}=o(ah^3).
\]
Use a [phase-nine localized window](../../phase-nine/wt/localized-repair.md) \(V_0\) with its complete symmetric table. In centered coordinates the base left shoulder \(P_0\) is zero sufficiently far left and identically one sufficiently far right, with transition contained in \([-C r,C r]\) for a fixed \(C\). Write \(A_0=V_0*V_0\) and \(\Omega_0=K*V_0/2\), where \(K=\delta_0+(2+g_0(s))\mathbf1_{s\ge0}ds\). In these coordinates the full-line left cover is \(V_0*P_0\); evenness of \(V_0\) gives the usual orientation. Inherited estimates give
\[
 \|A_0-A\|_\infty+\int(1+|x|)|A_0-A|\,dx=O(p),\qquad
 \|P_0-\Omega_0\|_2^2+\int_0^\infty F_0(s)dK(s)=O(p),
 \quad F_0=V_0*P_0-1\ge0\quad(s\ge0).
\]
The shoulder estimate can be used on the full centered line: both profiles vanish before the left support boundary of the uncentered table. The cost identity and the inherited support placement give the displayed estimates. Also \(\|V_0\|_1=O(1)\) and \(\|V_0\|_2^2=4/3\). Uniformly on the full line \(V_0*P_0=O(1)\), because \(K*A_0/2\) is bounded by its atom and bounded density, and convolution of the \(L^2\) residual with \(V_0\) costs \(O(\sqrt p)\).

Let \(L_h=(\delta_{-h}+\delta_h)/2-\delta_0\) and \(f=\delta_0+aL_h\). Then \(f\) is an even probability measure. Put \(Y=V_0*f\), with square \(A_Y=A_0*f*f\ge0\). If \(S\) has distribution \(f*f\), then \(\mathbb E|S|=(2a-a^2)h\), \(\mathbb E S^2=2a h^2\), and \(|S|\le2h\). On \([-1,1]\),
\[
                  A(x)=4/3-2|x|+(2/3)|x|^3
\]
and \(A=0\) outside. The energy-restoring dilation \(c=\|Y\|_2^2/(4/3)\) therefore satisfies
\[
          1-c=\tfrac32(2a-a^2)h+O(ah^3+p)\asymp ah,\qquad c\le1.
\]
Set \(V(x)=c^{-1}Y(x/c)\); its mass, boundedness, compact support, nonnegative square and energy now have their required values.

The autocorrelation error is \(O(ah+p)\) in both norms, by translation of the compact Lipschitz \(A\) (in \(L^1\) use its integrable derivative), dilation, and the estimates on \(A_0\). At the fixed interior point \(x=1/4\), smoothing the polynomial part by \(f*f\) costs \(O(ah^2)\) by its zero first signed moment. Dilation contributes \((1-c)(A+xA')(1/4)+O((1-c)^2)\), and \((A+xA')(1/4)>0\). Thus \(\varepsilon\asymp ah\).

For the exterior first moment \(T\), normalization by \(c\le1\) can only lower the exterior weighted contribution. The \(A_0-A\) term costs \(O(p)\) by the weighted bound. The atom of \(f*f\) at zero contributes no exterior mass from \(A\). The other atoms have total probability \(O(a)\), lie within \(2h\), and the quadratic vanishing of \(A\) at the endpoint bounds their exterior mass by \(O(h^3)\). For a lower bound take \(s\in[1+h/4,1+h/2]\) before dilation. The \(+h\) atom of \(f*f\) has mass \(a(1-a)\), and \(A_0(s-h)\gg h^2\) since \(p=o(h^2)\). The other contributions are nonnegative. After dilation the whole interval remains exterior since \(1-c=O(ah)=o(h)\). Therefore
\[
                                T\asymp ah^3 .                          \tag{1}
\]

## An approximate convolution inverse on the table side

Use the even signed measure of mass one
\[
 G=\delta_0-aL_h+a^2L_h^{*2}-a^3L_h^{*3},\qquad
 f*G=\delta_0-a^4L_h^{*4}.
\]
The identity is exact. Its remainder has total variation at most \(16a^4\) and support within \(4h\). The tentative shoulder \(P_1=P_0*G\) retains its constant endpoint values, with transition enlarged by \(3h\). Its cover minus one differs from \(F_0\) by at most \(C a^4\) uniformly on the full line by the preceding bound on \(V_0*P_0\). In particular its deficit is at most \(C a^4\) on the required positive half-line. Let \(D=C' r\) be large enough that the tentative cover is identically one for \(s\ge D\), and define
\[
 P_2=P_1+C_1a^4\,Y*\mathbf1_{[-1,D+1]} .
\]
Its cover increment is \(C_1a^4 A_Y*\mathbf1_{[-1,D+1]}\), nonnegative everywhere. On \(0\le s\le D\) this includes \(\int_{-1}^1 A_Y>1/2\) for large \(r\). Choose \(C_1\) to cover the deficit. The increase in the cover is bounded by \(C_1a^4\) and supported inside a set of length \(O(r)\) on the required half-line. The tentative error also vanishes past \(D\); consequently the full nonnegative excess satisfies
\[
 F_2=Y*P_2-1\ge0\quad(s\ge0),\qquad
       F_2(0)+\int_0^\infty F_2(s)\,ds=O(p+r a^4).
\]
The atom of \(K\) is accounted for here, using the lower bound 1 on its density in the inherited \(F_0\) estimate.

For the squared residual, \(G-f=L_h*(-2a\delta_0+a^2 L_h-a^3L_h^{*2})\). A translation by \(h\) changes \(V_0\) in squared \(L^2\) norm by \(2(A_0(0)-A_0(h))=O(h+p)\). The atom and integrable \(g_0\) in \(K\) thus give \(\|L_h*((\delta_0+g_0)*V_0)\|_2=O(\sqrt{h+p})\), extending \(g_0\) by zero on the negative axis. A translate of the step \(\mathbf1_{[0,\infty)}\) differs by an interval of length \(h\), so its contribution after convolution with \(V_0\) is \(O(h\|V_0\|_2)\). Together these estimates and the bounded total variation of \(G\) give
\[
 \|P_1-K*Y/2\|_2
 \le \|(P_0-\Omega_0)*G\|_2+\|\Omega_0*(G-f)\|_2
 \ll\sqrt p+a\sqrt{h+p}.
\]
The added profile has \(L^2\) norm \(O(a^4\sqrt r)\) by Young's inequality.

## Energy normalization preserves the cost estimate

Set \(P(z)=P_2(z/c)\), in centered coordinates for the normalized \(V\). Its excess is \(F_2(s/c)\); the preceding estimate and the bounded renewal density give \(\int_{[0,\infty)}(V*P-1)dK=O(p+r a^4)\). A finite declared radius \(H=O(r)\) contains both the support of \(V\) and the transition of \(P\) inside \([-H,H]\). Translating the shoulder by \(H\), and placing it at both ends of the table as in the [complete-table construction](../../phase-nine/wt/feasible-windows.md), gives both covers. Enlarging \(H\) to accommodate the correction affects neither the centered residual nor the cover.

For completeness, the dilation error in the ideal shoulder is \(O(|1-c|)\) in \(L^2\). If \(D_c\) denotes push-forward of measures by \(x\mapsto cx\), the difference between \((K*Y)(\cdot/c)\) and \(K*V\) is \((cD_cK-K)*V\). This kernel is
\[
 (c-1)\delta_0 + [g_0(s/c)-g_0(s)]\mathbf1_{s>0}\,ds .
\]
One has \(\int_0^\infty s\,d|Dg_0|(s)<\infty\). Indeed the renewal density \(q=2+g_0\) equals \(\mathbf1_{[0,1]}+\mathbf1_{[0,1]}*q\): it is absolutely continuous off \(1\), has only a finite jump there, and \(q'(s)=q(s)-q(s-1)\) for \(s>1\). Exponential decay of \(g_0\) makes its derivative integrable with this weight. Integrating the variation over the interval with endpoints \(s,s/c\) gives \(\int|g_0(s/c)-g_0(s)|\,ds\le|1-c|\int s\,d|Dg_0|(s)\). Young's inequality with \(\|V\|_2= \sqrt{4/3}\) proves the claim.

It follows that \(\|P-K*V/2\|_2^2=O(p+a^2h+ra^8+(ah)^2)\). The exact normalized WT slack identity for two identical shoulders gives
\[
 \frac43 T\le\Delta
   \le C\big(T+p+r a^4+a^2h+(ah)^2\big).
\]
The exterior term is at most \(eT\); all remaining terms are the two squared residuals and the integrated nonnegative excess. With \(a=h^k,\ k\ge2\), one has \(a^2h\le ah^3,\ ra^4=o(ah^3)\) and \(p=o(ah^3)\). By (1) every table for this window pays at least a constant times \(ah^3\), and the constructed table pays \(O(ah^3)\). Finally \(ah^3=(ah)^{(k+3)/(k+1)}\) and \(\varepsilon\asymp ah\). The case \(k=2\) yields exponent \(5/3\). A compact interior deformation gives a separate [quadratic-cost family](quadratic-cost.md), for which the exterior first moment can be arbitrarily smaller than the cost.
