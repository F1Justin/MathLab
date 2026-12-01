# A sharp-size repair of the ramp cutoff at twice the core radius

Put \(\delta_a=a^{-3/2}e^{-\rho a}\), and let \(b_a\) be the mass-normalized hard cutoff of the canonical even ramp root \(W\) at radius \(a\). At every sufficiently large real \(a\) there exists a bounded even mass-one window \(V\) of exact energy \(4/3\), with nonnegative autocorrelation \(B=V*V\), such that
\[
 \operatorname{supp}V\subset[-2a-1,2a+1],\qquad
 \|V-b_a\|_1+\|V-b_a\|_2=O(\delta_a),\qquad
 \varepsilon=\|B-A\|_1+\|B-A\|_\infty\asymp\delta_a .
\]
Its exterior first moment \(T=\int_1^\infty x B(x)\,dx\) and the optimum product excess of all admissible tables for this window are both \(\asymp a\delta_a\). A deterministic symmetric compact table realizes this order. In terms of a prescribed window radius \(r\), these are \(\Theta(r^{-3/2}e^{-\rho r/2})\) and \(\Theta(r^{-1/2}e^{-\rho r/2})\). The declared half-width can be \(H=5r/2+O(1)\).

The size of the change in \(L^2\) is optimal, even if arbitrarily large support is permitted. Among repairs of size \(O(\delta_a)\) in \(L^1\), the least asymptotic ratio of final radius to core radius lies between \(\rho/(\rho-d_+)>1\) and \(2\), where \(d_+\) is the phase-nine strict-loss constant. These two radius statements use different radii and this distinction matters.

## Window and the interior mixed term

Write \(R=2a\). From the [preceding two-peak proof](tapered-two-peaks.md) use the same closed-strip positive Laplace minimum \(m\), fixed large \(L,D\), and phase \(\Phi\) with \(0\le\Phi(s)\le\rho|s|\), \(|\Phi'|\le\rho\), \(\|\Phi''\|_\infty\le C\rho/L\), exactly linear in \(|s|\) for \(|s|\ge2L\). Now use
\[
 f(s)=e^{-\Phi(s)}(1+|s|/D)^{-1/2},\quad
 G(x)=(D+R-|x|)/a,\quad
 U(x)=Z^{-1}G(x)[f(x-a)+f(x+a)]\mathbf1_{[-R,R]}(x).
\]
The normalizing constant has fixed upper and lower positive bounds, as do the mass near the right peak and its height. Take \(p=K\delta_a\), \(J=(1-p)b_a+pU\) with a fixed sufficiently large \(K\).

For a fixed \(H_0\), throughout \(0\le x\le R-H_0\),
\[
 b_a*U(x)\ge c\,G(x)[f(x-a)+f(x+a)] .                         \tag{1}
\]
Here is the tail estimate with the additional linear factor. For \(|t|\le H_0\), both cutoffs are inactive. Dividing by \(G(x)f(v)\), \(v=x-a\) or \(x+a\), the integrand multiplier differs from \(e^{\Phi'(v)t}\) by an arbitrarily small relative error when \(L,D\) are sufficiently large after \(H_0\): the log error is \(O(\rho H_0^2/L+H_0/D)\). For \(|t|>H_0\) the absolute relative tail *without* the \(G\) factor is \(o_{H_0}(1)\) uniformly in \(a,x,D,L\). The proof in the linked note applies verbatim since replacing the first power of the ratio of linear factors by its square root bounds it by one plus the original ratio.

If \(x\le a\) the ratio \(G(x-t)/G(x)\) is at most two inside the cutoffs. For \(a\le x\le R-H_0\), negative \(t\) give ratio at most one. In the remaining positive tail \(H_0\le t\le a\), \(v\ge0,\ x-t\ge0\), and the ratio is exactly \(1+t/(D+R-x)\). Use the [root expansion](https://github.com/F1Justin/MathLab/blob/48457ced4426d5b3e2db0fe31da29bab92d1e0c2/research/phase-eight/wt/ramp-root.md)
\[
 e^{\rho t}W(t)=t^{-3/2}(c e^{iyt}+\overline c e^{-iyt})+O(t^{-5/2}),\qquad y>0 .
\]
In the extra term the absolute contribution of the remainder is bounded by the preceding \(o_{H_0}(1)\) tail times \(1/(D+R-x)\). For either oscillatory exponential its amplitude, apart from this last denominator, is
\[
 P_v(t)Q_v(t),\qquad
 P_v(t)=e^{-\rho t+\Phi(v)-\Phi(v-t)},\qquad
 Q_v(t)=\sqrt{\frac{D+v}{t(D+|v-t|)}}.
\]
Here \(P_v\) decreases from one. On \(t\le v\) the denominator squared of \(Q_v\), up to a constant, is a concave quadratic; on \(t\ge v\) it increases. Thus \(Q_v\) has at most three monotone pieces and \(Q_v^2\le 1/t+1/(D+|v-t|)\). The sup norm and total variation of the product on every subinterval of \([H_0,a]\) are \(O(H_0^{-1/2}+D^{-1/2})\). One integration by parts bounds the oscillatory integral by the same order. Choose \(H_0\), then \(L\), then \(D>4(L+H_0+2)\) sufficiently large. These tail bounds and the positive minimum \(m\) prove (1).

## Hard square and the ends of the support

If \(0\le x\le a\), \(s=a-x\), the part removed from \(W*W\) has absolute size \(O(e^{-\rho(a+s)}a^{-3/2}(1+s)^{-3/2})\), by the two tail estimates in the preceding note. It is dominated by \(p\) times (1). If \(a\le x\le R-H_0\), put \(s=x-a\). The overlap \([s,a]\) gives
\[
 |b_a*b_a(x)|\le C e^{-\rho x}a^{-3/2}(1+s)^{-1/2}
                           \frac{D+a-s}{a}.                         \tag{2}
\]
For \(s\le a/2\) the last factor is at least \(1/2\); integrate the smaller argument on the weighted tail \([s,\infty)\) and use that the larger is at least \(a/2\). For \(s\ge a/2\) both weighted factors are \(O(a^{-3/2})\) and the overlap length is \(a-s\). Equation (1), weighted by \(p\), dominates (2).

For \(x=R+h,\ -H_0\le h\le a\), integration over \(a+1\le t\le a+2\) gives
\[
 U*U(R+h)\ge c e^{-\rho h_+}(1+h_+)^{-1/2}(D+a-h)/a .             \tag{3}
\]
For \(2L+2\le h\le a\) we have the complementary estimate
\[
 |b_a*U(R+h)|\le C e^{-\rho(a+h)}a^{-3/2}(1+h)^{-1/2}
                                  (D+a-h)/a .                     \tag{4}
\]
Indeed \(h\le t\le a\) in the convolution. For either peak put \(S=a+h\) or \(3a+h\); factor out \(e^{-\rho S}\). Fixed constants apart, the oscillatory amplitude is
\[
 C_h(t)=\frac{t^{-3/2}(D+t-h)}{a(D+S-t)^{1/2}} .
\]
Its logarithmic derivative is rational with numerator of degree at most two and positive denominator. Its variation is therefore at most a fixed multiple of its maximum. For \(h\ge a/2\) each factor bounds \(C_h\) by the right side of (4) after removal of the exponential. For \(h\le a/2\) the final factor \((D+a-h)/a\) is at least \(1/2\). On \(t\le S/2\) use \(C_h(t)\le C_D a^{-3/2}t^{-1/2}\); on \(t\ge S/2\) use \(t\ge a/2,\ S-t\ge h\). Hence the same maximum bound holds. Integrating by parts once treats both oscillatory terms. The remainder is at most \(C\int_h^a C_h(t)\,dt/t\): on the first half in the small-\(h\) case integrate \(t^{-3/2}\), and on all intervals with \(t\ge a/2\) use \(\int dt/t\le\log2\). This proves (4).

For bounded \(h\in[-H_0,2L+2]\), the mixed term is \(O(a^{-3/2}e^{-\rho a})\). To see this, write \(G(x-t)=(D-h+t)/a\) on its actual overlap \(h\le t\le a\). The constant term is bounded by \(C f(v)/a\) with \(v=a+h\) or \(3a+h\), using the absolute estimate without \(G\). For the term containing \(t\) apply the \(P_vQ_v\) integral estimate above to \(t\ge H_0\) on the truncated interval; the remaining \(t\) range is bounded independently of \(a\). It gives the same \(C f(v)/a\) bound. If \(h\le0\) the hard square has overlap of bounded length and both arguments exceed \(a-H_0\), giving \(O(a^{-3}e^{-2\rho a})\). It vanishes for \(h>0\). Consequently (3) times \(p^2\) dominates both the possibly negative mixed term including its factor \(2p(1-p)\) and the hard square, by increasing \(K\). Beyond \(R+a\) only the nonnegative square of \(U\) remains. This proves positivity on all lags.

## Norms, exact energy and radius

The cutoff tail has size \(O(\delta_a)\) in \(L^1,L^2\), and \(U\) has uniformly bounded norms in both. Thus \(\|J-W\|_1+\|J-W\|_2=O(p)\). On \([a,a+1]\) the positive mixed contribution is at least \(cK\delta_a\) whereas the negative hard term costs at most \(C\delta_a\), so a fixed sufficiently large \(K\) leaves mass \(\gg p\) there. Young's inequality, Cauchy–Schwarz and compact support give the claimed upper error and first moment; this band supplies both lower bounds.

Smooth with an even nonnegative compact probability kernel, of radius at most \(p\), chosen to change \(J\) by at most \(p\) in both norms. Its effect on the square preserves nonnegativity and the mass on the central portion of the preceding band. Make the mass-preserving energy dilation by \(c=1+O(p)\), as in the preceding note. The final support radius is at most \(2a+1\). The dilation changes \(W\) by \(O(|c-1|)\) in both norms. Indeed \(g=\widehat W=\sqrt{\widehat A}\) is smooth on the real axis and its explicit formula gives \(g',g''=O(|t|^{-2})\) at infinity: writing \(g=2\sqrt{D(t)}/t^2\), one has \(D=t^2-2t\sin t+2-2\cos t,\ D'=2t(1-\cos t),\ D''=O(1+|t|)\). Thus \(tg'(t)\) and \(g'(t)+tg''(t)\) belong to \(L^2\). Integrating \(\partial_c g(ct)\) in \(H^1\), then using Plancherel and weighted Cauchy–Schwarz on the inverse transform, proves the claim. Comparing the dilated window to \(W\) gives the same \(O(p)\) distance to \(b_a\).

For the short declared radius take the actual construction at \(R=r-2\) and clip the ideal renewal shoulder with \(b=\lceil r/2\rceil\), in the notation of the [short-table estimate](half-height-endpoint.md). The hard-core part has unit-translate tail envelope of integral and supremum at most \(C e^{-\rho b}r^{-1/2}\). This is the core estimate there: the missing boundary moment of \(W\) is \(O(r^{-1/2})\), while the mass and dilation errors are \(O(p)\) and \(O(p\sqrt r)\). The added component has mass and supremum \(O(p)\), compact support of length \(O(r)\). Its translated pointwise and primitive envelopes have integral \(O(rp)\) and supremum \(O(p)\); convolution with the exponentially decaying renewal remainder has the same bounds. The shoulder repair therefore fits into \(H=2r+b+1\) and the full cost is \(O(\varepsilon+T+e^{-\rho b}r^{-1/2}+rp)=O(r^{-1/2}e^{-\rho r/2})\). The unconditional bound \(4T/3\) matches it. Equivalently this table family has \(\Delta\asymp H^{-1/2}e^{-\rho H/5}\).

Finally the [uniform negative cutoff dip, Theorem 3](https://github.com/F1Justin/MathLab/blob/48457ced4426d5b3e2db0fe31da29bab92d1e0c2/research/phase-eight/wt/ramp-root.md) has size at least \(c\delta_a\) for the mass-normalized cutoff at every large \(a\). Replacing \(b_a\) by \(b_a+h\) changes its square in uniform norm by at most \(2\|b_a\|_2\|h\|_2+\|h\|_2^2\). This proves the matching \(L^2\) lower bound on any repair. If \(\|h\|_1=O(\delta_a)\), Young's inequality gives \(\|B-A\|_1=O(\delta_a)\). Applying the [strict-loss theorem](../../phase-nine/wt/strict-loss.md) at the final radius \(R_f\) gives \(R_f/a\ge\rho/(\rho-d_+)-o(1)\) for mass-one real even positive-square repairs. A bounded final radius cannot recur, by using the same theorem at a larger fixed radius. The construction gives \(R_f/a\le2+o(1)\).
