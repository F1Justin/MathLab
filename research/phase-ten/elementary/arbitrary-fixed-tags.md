# Strict interlacing for every fixed number of eligible labels

Let \(P_n=P_{n,4}\) count ordinary labelled set partitions by their number of blocks of size at least four. In \(M_{n,e}\), each triple made entirely from \(e\) specified labels also contributes one mark. For every fixed \(e\ge3\) and all sufficiently large \(n\),
\[
                     M_{n-3,e-3}\ \prec\ M_{n,e}.                       \tag{1}
\]
Both rows have only simple negative roots. The upper row has one root on each outside of the lower row and one in every gap. Consequently every fixed finite range of tag counts admits a common starting row. The onset in (1) depends on \(e\). The [all-row result for the first two marked triples](all-rows.md) gives an effective proof at those initial tag counts. The [all-threshold theorem](fixed-tags-all-thresholds.md) also permits a uniform interval of continuous marking strengths and gives an algebraic proof for every residue section.

## The extra roots beyond the ordinary scale

Write \(n=4N+s\), \(0\le s<4\), \(m=\lfloor e/3\rfloor\), \(h=\lfloor(s+m)/4\rfloor\), and
\[
 a_k=\frac{e!}{6^k k!(e-3k)!},\qquad J_e(z)=\sum_{k=0}^{m}a_kz^k.
\]
The upper row has \(N\) roots in \(|t|\le C_e N^5\) and exactly \(h\) further roots. Their simplicity, negativity and the following asymptotics use only coefficient estimates. If \(s=0\), scaling \(t=24(8/3)^4N^9 x\) makes the \(h\) outer roots tend to the zeros of \(\sum_{\ell\ge0}a_{4\ell}x^\ell\). If \(s>0\) and \(h\ge1\), the same scaling makes \(h-1\) of them tend to the zeros of \(\sum_{\ell\ge0}a_{4-s+4\ell}x^\ell\). The last root satisfies
\[
 t\sim-\frac{24(8/3)^{4-s}}{5^s s!\,a_{4-s}}\ N^{9-s}.                \tag{2}
\]
All section sums stop at \(k=m\). When \(h=0\) there are no further roots.

Choose a disjoint collection of \(k\) eligible triples and expand their weights \(t=1+(t-1)\). This gives the exact identity
\[
 M_{n,e}(t)=\sum_{k=0}^{m}a_k(t-1)^kP_{n-3k}(t).                     \tag{3}
\]
Put \(S=z+z^2/2+z^3/6\), \(H=24(e^z-1-S)/z^4=1+z/5+\cdots\). In an ordinary row \(v=4b+c\), its leading coefficient is
\[
 p_{v,b}=\frac{v!}{24^b b!}[z^c]e^S H^b,\qquad
 [z^c]e^SH^b\sim b^c/(5^c c!).
\]
Indeed the coefficient is a degree-\(c\) polynomial in \(b\) with the displayed leading term. The exact coefficient \(p_{v,b-l}\) has \(b-l,c+4l\) in place of \(b,c\) in this same expression. At radius \(1/b\), positivity bounds \([z^{c+4l}]e^SH^{b-l}\le C b^{c+4l}\), since \(e^{S(1/b)}H(1/b)^b=O(1)\). Thus
\[
       0\le p_{v,b-l}/p_{v,b}\le C(24b^5)^l
       \qquad(0\le l\le b)
\]
uniformly for large \(b\). For \(|t|\gg N^5\) the ratio of \(P_{n-3k}(t)\) to its leading monomial is \(1+O(N^5/|t|)\), uniformly over the fixed set of \(k\). A sufficiently large fixed circle \(|t|=C_e N^5\) makes the absolute relative discrepancy less than \(1/4\).

Set \(T_N=n!/(24^N N!)\), \(\delta=\lfloor(s+k)/4\rfloor\) and \(u=s+k-4\delta\). The degree of the \(k\)th summand of (3) is \(N+\delta\). The leading coefficient divided by \(T_N\) equals
\[
  a_k(3/8)^k24^{-\delta}\frac{N^{s-k-5\delta}}{5^u u!}(1+o(1)).        \tag{4}
\]
This follows from \((n-3k)!/n!\sim(4N)^{-3k}\), the ratio \(N!/(N-k+\delta)!\sim N^{k-\delta}\), and the preceding fixed-residue coefficient. All leading terms have positive sign, giving \(\deg M_{n,e}=N+h\). On the fixed large circle the \(k\ge1\) summands are \(O_e(N^{-k})\) relative to the ordinary leading monomial. With the preceding \(1/4\) bound, Rouché gives exactly \(N\) zeros inside.

Now put \(t=24(8/3)^4N^9 x\) and divide (3) by \(T_N t^N N^{2s}(8/3)^s\). For \(x\) in compact annuli, (4) leaves terms of order \(N^{-u}\), since \(k=4\delta-s+u\). The limit is
\[
              \sum_{\delta:\,0\le4\delta-s\le m}a_{4\delta-s}x^\delta .
\]
Its nonzero roots are the claimed section roots. For \(s>0,\ h\ge1\), put instead \(t=24(8/3)^{4-s}N^{9-s}y\) and divide by \(T_N t^N N^s\). The surviving terms have \((k,\delta)=(0,0)\) and \((4-s,1)\). For \(\delta\ge1\) the exponent relative to \(N^s\) is \(s(1-\delta)-u\). The limit is \(1/(5^s s!)+a_{4-s}y\), proving (2). A sign change at each simple negative limiting root gives a real root for the original polynomial, and the outer degree count forces each of these roots to be simple.

## Why the limiting sections interlace

Deleting one label from a three-set matching gives \(J_l=J_{l-1}+\binom{l-1}{2}zJ_{l-3}\), with \(J_0=J_1=J_2=1\). In this recursion each \(J_l\) has simple negative roots and strictly interlaces every later row up to a shift of three, with the later row having the larger rightmost zero (with constants interpreted by degree). To prove this inductively, at a root \(\xi\) of \(J_l\), every intervening earlier row \(J_{l-2},J_{l-1}\) has positive ratio to \(J_l'(\xi)\) by the directed root order. For \(1\le a\le3\),
\[
 J_{l+a}(\xi)=\xi\sum_{v=1}^a\binom{l+v-1}{2}J_{l+v-3}(\xi).
\]
The term with \(v=3\) vanishes. For \(l\ge3\) the \(v=1\) term supplies a strict sign. In an induction on the larger index every row comparison used here is already known. Alternating these signs and using the positive constant and leading coefficients proves all three distances and simplicity, starting at \(J_3=1+z\).

Take \(f=J_e\). For a positive-coefficient negative-rooted \(g\), its even section at \(-v^2\) is \(\Re g(iv)\), and its odd section there is \(\Im g(iv)/v\). On \(v>0\) its phase is the sum of \(\arctan(v/|\xi|)\) over its zeros. It increases strictly from zero to \((\deg g)\pi/2\). The even roots are the half-integer multiples of \(\pi\) crossed by the phase, the odd roots the positive integer multiples. All are simple and exhaust their degrees. Applying this twice proves that every nonconstant fourth section \(f^{[q]}=\sum_{k\equiv q\ (4)}a_k x^{(k-q)/4}\) has only simple negative zeros.

The second polynomial is \(b=zJ_{e-3}=zJ_e'/\binom e3\) by the matching coefficients. Its corresponding section is \((q f^{[q]}+4x(f^{[q]})')/\binom e3\). At a negative root \(\xi\) of \(f^{[q]}\) the residue of \(b^{[q]}/f^{[q]}\) is \(4\xi/\binom e3<0\), giving same-degree strict interlacing with the \(b\)-section on the right. Its last root is zero when \(q=0\). A constant section contributes no roots. When \(b^{[0]}\) has positive degree, it equals \(x J_{e-3}^{[3]}\); for \(q>0\), \(b^{[q]}=J_{e-3}^{[q-1]}\).

This gives the order of the extra roots in (1). For \(s=0\) the \(N^9\) roots of the upper row alternate with those of the lower row, followed by its \(N^8\) root when \(h>0\). This root corresponds to the zero of \(b^{[0]}\) on the \(N^9\) scale. For \(s=1,2\) both high sets use \(q=4-s\); after their alternation the two intermediate roots occur in upper, lower order, having scales \(N^{9-s},N^{8-s}\). This last pair occurs only when \(h>0\). For \(s=3\), both high sets use \(q=1\) in \(f,b\), and the upper intermediate root of order \(N^6\) follows. Here \(e\ge3\) ensures \(h\ge1\). The lower row's base quotient differs from \(N\) by at most one, which gives the same scaling constants in these limit comparisons.

## A finite number of insertions at every ordinary zero

We record the consequence of the ordinary-row estimates needed for the remaining \(N\) roots. Fix \(K\). At each zero \(t=-x\) of the ordinary \(P_v\), for all sufficiently large \(v\), one can choose a common \(R>0\) such that, writing
\[
 I_l=R^l P_{v+l}(-x)/(v+l)! ,
\]
one has
\[
 |I_l|\le C_K\min(|I_{-3}|,|I_3|)\quad(|l|\le K),\qquad
                (1+x)R^3/v^3\le C_K/v .                               \tag{5}
\]
The constants are uniform over the ordinary roots. The following details verify the extension from the two previous insertions to any *fixed* finite list.

In the extreme ordinary coordinates \(v=4M+s\), \(w=5u/M,\ t=-24M/w^4\), take \(R=w\). For any fixed \(l\), write \(v+l=4(M+h)+s_l\), \(0\le s_l<4\). The previous common-coordinate formula identifies \(I_l\) with \(G_{v+l,M}(u)\) multiplied by \((-M)^{M+h}/((M+h)!w^v)\). Relative to the factor for \(l=0\) its absolute value tends to one. On compact \(u\)-intervals the normalized \(G\)'s converge uniformly to the exponential sections of residues \(s_l\). At any positive zero of the section of residue \(s\), those of the two adjacent residues \(s_{\pm3}\) are nonzero by strict cyclic interlacing. There are no ordinary roots near \(u=0\), since the factored series \(G_{v,M}/u^s\) converges uniformly there to a positive value at zero. [Common coefficient and fixed-rank limits](../../phase-nine/elementary/reachable-edge.md)

For \(U\le u\le\epsilon M\), the same arc sum has common phase and its only row-dependent amplitude is \(\exp\{S(5ye^{z/4})-(h+s_l/4)z\}\). For a finite set of integers \(h,l\) it is uniformly analytic near the same saddles. Hence the cosine approximation there has the same arbitrarily small uniform error upon choosing \(\epsilon\) small, \(U\) large, then \(M\) large. At an ordinary zero the shifted cosines for \(l=\pm3\) stay away from zero since the two residues are adjacent to \(s\bmod4\), and every other one is bounded. The already covered compact \(u\)-range joins these estimates. Moreover \(u\ge c>0,\ w\ge c'/v\) and \(w=O(1)\), so \((1+x)w^3=w^3+24M/w=O(v^2)\). This proves (5) on the whole tail \(x\ge Dv\) for a sufficiently large fixed \(D\). [Common phase and finite analytic amplitudes](../../phase-nine/elementary/positive-density-anchors.md)

For \(x\le Dv\), use the ordinary coefficient contour of radius \(R\) or its deformed fold path. The insertion is \((R/z)^l\). If the upper saddle is \(Re^{iq}\), write \(U_l=((R/z)^l-\cos(lq))/\sin(3q)\). The denominator is positive. Its value at the upper saddle is \(-i\sin(lq)/\sin(3q)\), uniformly bounded for any fixed \(l\) since \(0<q<\pi/4\). For \(l=3,-3\) the ratio is exactly \(1,-1\). On compact radii away from zero the scalar amplitude and its local derivative have uniform bounds. On growing saddles \(z=a+iy\), \(\sin(3q)\asymp y/R\). On the original circle and the closing fold path the integration point has modulus comparable to \(R\), so the global bound on \(U_l\) is \(O_K(R/y)\) and the local derivative is \(O_K(1/y)\). These are the centered-insertion bounds in the ordinary common-contour proof. They hold for positive and negative \(l\); local differentiation of either fixed signed power gives the same bound on such an annulus. In Gaussian units the centered errors tend to zero away from the fold and are \(O_K((Ly^3)^{-1/2})+o(1)\) near it, with \(L\) the fold scale. Taking a fixed Airy rank cutoff sufficiently large gives an arbitrarily small error. At \(I_0=0\) the scalar cosine is then small and its sine bounded away from zero. Both \(I_{3},I_{-3}\), divided by the same positive peak factor times \(\sin(3q)\), are bounded away from zero, and all the other normalized \(I_l\) are bounded. [All-rank centered insertion proof](../../phase-nine/elementary/all-rank-anchors.md)

At the finitely many remaining Airy ranks take the real fold radius \(R=a\) and Airy length \(\delta_A\) of the same proof. At \(z=a+\delta_A w\) the multiplier \(((a/z)^l-1)/(\delta_A/a)\) tends to \(-l w\), locally uniformly. Its global majorant on the central segment is \(O_K(1+|\Im z|/\delta_A)\) and the \(O_K(a/\delta_A)\) factor on the other arcs is absorbed by the scalar exponential loss. The normalized difference \(I_l-I_0\) thus tends, after division by the common positive Airy factor times \(\delta_A/a\), to \(l\) times a common signed nonzero Airy derivative at the limiting simple zero. This proves the ratio bound throughout the fold. Finally the ordinary radius estimate on \(x\le Dv\) is \((1+x)R^3=O(v)\), even stronger than the second bound in (5). [Airy insertion and radius estimates](../../phase-nine/elementary/all-rank-anchors.md) · [Ordinary contour theorem](../../../papers/editions/large-blocks/large-blocks.tex)

## Placing every remaining root

Write \(A=P_n\), \(B=P_{n-3}\), \(C=P_{n-6}\), \(U=M_{n,e}\), \(F=M_{n-3,e-3}\). Ordinary directed interlacing gives \(B(\alpha)/A'(\alpha)>0\) at every \(A\)-root and \(A(\beta)/B'(\beta)<0,\ C(\beta)/B'(\beta)>0\) at every \(B\)-root. The ordinary \(A,B\) roots strictly alternate, with the rightmost root belonging to \(A\). These properties hold throughout the ordinary threshold-four range used here.

At an \(A\)-root \(\alpha=-x\), (5) with \(v=n\) and the factorial ratios for fixed shifts imply
\[
 \left|(1+x)^{k-1}P_{n-3k}(\alpha)/B(\alpha)\right|
          \le C_e n^{-(k-1)}\qquad(1\le k\le m).
\]
Indeed each additional backward shift contributes \(R^3/[(n-3i)(n-3i-1)(n-3i-2)]\), and the final normalized \(I\)-ratio is bounded by (5). Formula (3) gives \(U(\alpha)/B(\alpha)=-(1+x)(a_1+O_e(1/n))<0\) and \(F(\alpha)/B(\alpha)=1+O_e(1/n)>0\).

At a \(B\)-root \(\beta=-x\), use (5) with \(v=n-3\) and denominator \(I_3\). For \(k\ge2\) the \(k\)th term in \(U(\beta)/A(\beta)\) is \(O_e(n^{-k})\): the normalized ratio is \(I_{3-3k}/I_3\), and cancelling the factorials yields \(k\) factors of size \(O(R^3/n^3)\). The \(k=1\) term vanishes. Thus \(U(\beta)/A(\beta)>0\). When \(e\ge6\), the same expansion at a \(B\)-root in the lower row gives \(F(\beta)/C(\beta)=-(1+x)(\binom{e-3}{3}+O_e(1/n))<0\). For \(3\le e<6\), \(F=B\) exactly.

These signs place one upper root in the interval from every \(A\)-root to the next \(B\)-root on its right, using \(0\) as the endpoint after the last \(A\)-root since \(U(0)>0\). For \(e\ge6\) they place one lower root between every \(B\)-root and the next \(A\)-root. If \(F=B\) the same ordering follows with its exact ordinary roots. All these roots are simple by the degree count: the two rows already have the prescribed number of distinct further negative roots at scales strictly beyond \(N^5\), and the ordinary roots in these intervals are \(O(N^5)\) by the ordinary leading-coefficient bound above. If \(s=0,1,2\) the ordinary intervals begin with an upper one and the preceding outer sequence, if present, ends with a lower root. If \(s=3\) the ordinary intervals begin with a lower one and the outer sequence ends with the intermediate upper root. In all cases the last ordinary interval gives the final upper root. This proves (1).

This result covers each fixed tag count, even when arbitrarily many disjoint eligible triples are possible. A uniform estimate with \(e\) growing with \(n\), or an effective bound on the initial rows for each \(e>8\), would be needed for the full elementary tag-by-tag induction.
