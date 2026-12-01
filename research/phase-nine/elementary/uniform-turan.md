# A sharp uniform Turán bound for the genuine three rows

Fix \(j\ge4,\ r=j-1\), and use the ordinary unordered set-partition rows \(A=P_{n,j}, B=P_{n-r,j}, C=P_{n-2r,j}\). Then
\[
          \lim_{n\to\infty}\ \sup_{\substack{t\le1\\B(t)\ne0}}
                              \frac{A(t)C(t)}{B(t)^2}=1.                \tag{1}
\]
For every fixed \(\mu>1\) there is \(N(j,\mu)\) such that for \(n\ge N(j,\mu)\),
\[
                         \mu B(t)^2-A(t)C(t)>0\qquad(t\le1).
\]
This includes every root of \(B-d(1-t)C\) at every \(d>0\), as the [partial-fraction construction](all-rank-anchors.md) places them all below 1. The threshold-four sampled comparison takes \(\mu=10\) and \(d=1\). At \(t=0\) the ratio tends to one. The endpoint \(\mu=1\) actually fails at genuine moving anchors when \(d\) is large: at \(t=1\) the rows are Bell numbers, the moments of a Poisson variable of mean one by the EGF \(\exp(e^z-1)\). Strict Cauchy–Schwarz gives \(A(1)C(1)>B(1)^2\) since the powers at the distinct indices are not proportional on the positive integers. The strict reverse inequality persists just below \(1\), where the last pencil root tends as \(d\to\infty\).

## The far-left region

Use \(n-r=jM+b\) and \(a=(b-1)\bmod j,\ c=(b+1)\bmod j\). In the [common coordinate](positive-density-anchors.md), \(P_N=D_NG_N\) and \(t=-j!M/((j+1)u/M)^j\). The absolute value of \(D_AD_C/D_B^2\) tends to one uniformly in \(u\): all powers of \(w\) cancel, and successive quotients of the finitely shifted factorials and powers of \(M\) give \(1+O_j(M^{-1})\). Its sign, denoted by \(\sigma\), is negative for \(b=0,j-1\) and positive otherwise. The positive normalizations \(k_{m_A}k_{m_C}/k_{m_B}^2\) in that proof likewise tend to one.

On every compact \(u\)-interval the three scaled rows converge to the exponential sections \(G_a,G_b,G_c\). Their derivative cycle gives
\(\sigma G_aG_c=G_c''G_c\), \(G_b^2=(G_c')^2\). The outer-section result in [Fang, “The reciprocal polynomial”](../../../papers/editions/large-blocks/large-blocks.tex) gives the genus-zero product
\[
                     G_c(u)=\frac{u^c}{c!}\prod_{\nu}(1-u^j/a_\nu),
                     \qquad a_\nu>0 .
\]
Its positive zeros are simple. At \(u>0\) away from those zeros, locally uniform differentiation gives
\[
 -(\log|G_c|)''=\frac{c}{u^2}
   +\sum_\nu\frac{j u^{j-2}(u^j+(j-1)a_\nu)}{(u^j-a_\nu)^2}>0.
\]
At a zero of \(G_c\) the square \((G_c')^2\) is positive. Consequently \(G_b^2-\sigma G_aG_c>0\) on \((0,\infty)\). On compact subintervals of \((0,\infty)\) this strict inequality transfers directly to the finite rows and prefactors. At \(u=0\) use the locally uniform convergence of \(G_N/u^s\) for residue \(s\). If \(b=0\) or \(j-1\), the two neighboring cofactors are positive near zero and \(\sigma=-1\). For \(1\le b\le j-2\), divide by \(u^{2b}\). The limiting difference at zero equals \(1/(b!)^2-1/((b-1)!(b+1)!)>0\). This treats all \(t\) up to the negative infinite end.

To join to the next range, use (3) of the [positive-density proof](positive-density-anchors.md) on \(U\le u\le\epsilon M\). Put \(v=\varphi-b\pi/j\). After positive scaling the denominator square is \((\cos v+O_j(e))^2\), and the signed numerator is
\[
 (\cos(v+\pi/j)+O_j(e))(\cos(v-\pi/j)+O_j(e))(1+O_j(M^{-1})),
 \quad e=\epsilon+M^{-1/2}+e^{-c_jU}.
\]
The residue wraps cancel exactly against \(\sigma\). The unperturbed square minus product equals \(\sin^2(\pi/j)>0\) at every phase. Choose \(\epsilon\) sufficiently small, \(U\) large and then \(M\) large to keep this bound strictly positive. Hence \(B^2-AC>0\) in the whole far-left region \(t\le-D_j n\) for a sufficiently large fixed \(D_j\).

## From bounded saddle radii to the Airy transition

Here use base row \(m=n-r\), so \(B\) is \(I_0\), \(A\) is the \(+r\) insertion, and \(C\) the \(-r\) insertion. The contour and the bounded backward multiplier estimates are those of the [all-rank proof, equations (2)–(3)](all-rank-anchors.md), now with row parameter \(m\). The forward multiplier is the ordinary one in [Fang, “A fixed threshold” and “Uniform passage between the three saddle regimes”](../../../papers/editions/large-blocks/large-blocks.tex). With \(q\) the upper saddle angle, set \(s=\sin(rq)>0,\ c_0=\cos(rq)\), and use one positive normalization \(J\). For every \(e>0\) the uniform estimates take the form
\[
 \frac{I_0}{J}=X,\quad |X-\cos G|\le e,\qquad
 \frac{I_r}{J}=c_0X+sY_+,\quad \frac{I_{-r}}{J}=c_0X-sY_-,
 \qquad |Y_\pm-\sin G|\le e .                                         \tag{2}
\]
They cover the whole middle from \(t=-D_j n\) to a fixed Airy cutoff, whose rank is chosen large enough for this \(e\). The exact factor converting \(I_rI_{-r}/I_0^2\) to \(AC/B^2\) is \((m+r)!(m-r)!/(m!)^2=1+O_j(m^{-1})\).

For \(|X|\ge1/2\) we may divide in (2). The resulting ratio differs by \(O(e)\) from
\[
          \frac{\cos(G-rq)\cos(G+rq)}{\cos^2G}
                      =1-\frac{s^2}{\cos^2G}\le1
\]
when \(e<1/8\). For \(0<|X|<1/2\), the two \(Y_\pm\) have the same sign and \(Y_+Y_-\) is bounded below by an absolute positive constant. Completing the square in \(s/X\) gives
\[
 \frac{I_r I_{-r}}{I_0^2}
 =c_0^2+c_0(Y_+-Y_-)\frac{s}{X}-Y_+Y_-\left(\frac{s}{X}\right)^2
 \le c_0^2+\frac{c_0^2(Y_+-Y_-)^2}{4Y_+Y_-}\le1+O(e^2).              \tag{3}
\]
At \(X=0\) the insertion product is strictly negative. The estimates remain uniform even when \(q\) tends to zero.

For the fixed Airy cutoff, use the compact interval in the fold coordinate \(\xi=(x-x_*)/\Delta\) from \(0\) through that cutoff, enlarged by one. The Airy estimate is locally uniform throughout this interval including both ends. Its normalized \(I_0\), now called \(X\), tends to \(f(\xi)=\operatorname{Ai}(-\xi)\). The common positive normalization \(J_A\), the fold radius \(a\), and the Airy length \(\delta\) give
\[
   I_r/J_A=X+s_A Y_+,\qquad I_{-r}/J_A=X-s_A Y_-,
   \qquad s_A=r\delta/a\to0,\qquad Y_\pm\to f'
\]
uniformly, by the two signed difference insertions in the [all-rank proof](all-rank-anchors.md). In neighborhoods of the finitely many simple Airy zeros, \(Y_+Y_-\) is bounded away from zero and the analogue of (3) with \(c_0=1\) applies. On the complementary compact set \(X\) stays bounded away from zero, so the ratio tends to one there. This treats the remaining oscillatory part up through \(t=-x_*\).

## Positive coefficients and the interval after the last zero

We first establish a uniform coefficient estimate for \(0\le t\le1\). Write
\[
 f(z)=S(z)+t(e^z-1-S(z)),\qquad S(z)=\sum_{k=1}^{r}z^k/k!,\qquad
 D=z\partial_z.
\]
Choose \(\rho>0\) from \(Df(\rho)=m\), and put \(V=D^2f(\rho)\). For every fixed integer \(h\),
\[
 [z^{m+h}]e^{f(z)}
     =\frac{e^{f(\rho)}}{\rho^{m+h}\sqrt{2\pi V}}\,(1+o_j(1)),        \tag{4}
\]
uniformly in \(t\) (with the error also depending on \(h\)). In particular \(\rho\gg\log m\), \(\rho=O_j(m^{1/r})\): the first follows from \(m\le\rho e^\rho\), the second from \(m\ge\rho^r/(r-1)!\). Furthermore \(V\ge m\), \(V\ll_j m(1+\rho)\), \(D^3 f(\rho)\ll_j(1+\rho)V\) and \(D^4 f(\rho)\ll_j(1+\rho)^2 V\). These follow by writing \(f=(1-t)S+t(e^z-1)\) and applying \(D\) to each summand. The polynomial moments have bounded ratios, and the exponential moments give successive ratios \(O(1+\rho)\).

On the coefficient circle put \(K(\theta)=f(\rho)-\Re f(\rho e^{i\theta})\). When \(|\theta|\le c/\rho\) for a sufficiently small fixed \(c\), the fourth moment and \(1-\cos v\ge v^2/2-v^4/24\) give \(K(\theta)\ge V\theta^2/4\). At fixed \(\theta\sqrt V\) the cubic remainder in the exponent after subtracting \(im\theta\) tends uniformly to zero, since \((1+\rho)/\sqrt m\to0\). Integration with the Gaussian majorant gives the main term in (4); the extra bounded shift \(h\) does not change it.

For \(c/\rho\le|\theta|\le\theta_0\) with \(\theta_0\) fixed and small, the full short-block coefficient at size \(r\) gives \(K\gg_j\rho^r\theta^2\gg_j\rho^{r-2}\). Also \(f=(1-t)S+t(e^z-1)\) gives
\[
 K\ge t e^\rho[1-e^{-\rho(1-\cos\theta)}]\gg_j t e^\rho/\rho .
\]
Their maximum is \(\gg_j m/\rho^2\), since \(m\ll_j\rho^r+t\rho e^\rho\). This is at least a constant times \(m^{1-2/r}\). For \(\theta_0\le|\theta|\le\pi\), the two short-block coefficients of coprime orders \(r-1,r\) give \(K\gg_j\rho^{r-1}\), as the two cosine deficits have no common zero on the compact arcs. Both exponent losses dominate \(\log V\), using \(r\ge3\) and \(\rho\gg\log m\). This proves (4) uniformly on the entire positive parameter interval.

Taking \(h=-r,0,r\) in (4) gives \(AC/B^2=1+o_j(1)\) uniformly on \(0\le t\le1\). At \(t=0\) write \(\rho_0\) for the saddle solving \(DS(\rho_0)=m\); it satisfies \(\rho_0^r\sim(r-1)!m\). Formula (4) also gives \(A(0)/B(0)\sim m^r/\rho_0^r\).

It remains to connect \(t=-x_*\) to zero. At the fold, \(a=\rho_0+1+O_j(\rho_0^{-1})\) and the normalized value tends to \(\operatorname{Ai}(0)>0\). Thus \(C(-x_*)/B(-x_*)\sim a^r/m^r\). The same fixed-rank Airy positioning and degree count put the last roots of \(A,B,C\) strictly to the left of \(-x_*\): in this common coordinate all three last roots tend to the first positive Airy level. All three polynomials are positive to the right of that root interval. Directed interlacing implies \(A/B\) increases there and \(C/B\) decreases there. Indeed \(A/B\) and \(B/C\) have negative pole residues and nonnegative slopes in their polynomial parts. Consequently
\[
      0<\frac{A(t)C(t)}{B(t)^2}
       \le\frac{A(0)}{B(0)}\,\frac{C(-x_*)}{B(-x_*)}=1+o_j(1)
                \qquad(-x_*\le t\le0).
\]
Combining the regions and letting \(e\downarrow0\) proves the upper half of (1); equality in the limit follows at \(t=0\) from (4). At every \(B\)-zero ordinary directed interlacing gives \(AC<0\), which supplies the strict inequality also off the domain of the quotient.

## The full two-mark cancellation strip

Let \(M_{n,p}\) also mark the \(r\)-blocks wholly contained in a specified set of \(p\) labels. For every fixed \(j\ge4\), all sufficiently large \(n\), and every \(2r\le p<3r\), one has the directed strict interlacing
\[
                    M_{n-r,p-r-1}\ \prec\ M_{n,p-1}.
\]
For \(2r<p<3r\), the exact [two-mark expansion](../../phase-six/partitions/elementary.md) writes the old and new rows as
\[
 F=B-d(1-t)C,\quad V=A-c(1-t)B+\tfrac12cd(1-t)^2 C,\qquad
 c=\binom{p-1}{r},\quad d=\binom{p-r-1}{r}>0 .
\]
Here \(c/d\ge[(p-1)/(p-r-1)]^r>(3/2)^r>2\). Hence (1) works at every \(F\)-root with \(\mu=c/(2d)>1\), simultaneously for the finitely many \(p\). They are all negative for large \(n\) by the [pencil theorem](all-rank-anchors.md). At such a root,
\[
 VC=AC-cB^2/(2d)<0,\qquad F'/C=(B/C)'+d>0 .
\]
Thus \(V/F'<0\) there. The exact degree formula for the marked rows gives \(\deg V=\deg F+1\), and \(V(0)>0\) by its combinatorial meaning, so the signs give strict directed interlacing. At \(p=2r\) the expansion gives \(F=B\) and \(V=A\) at each root of \(B\); this endpoint is the earlier direct consequence of ordinary directed interlacing.

The proof uses the existing asymptotics and ordinary-row interlacing. An effective joining row and an elementary finite-index proof at \(j=4\) remain open.
