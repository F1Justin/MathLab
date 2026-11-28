# A common annulus of simple negative zeros at every Schubert rank

There exists an absolute \(a>1\) such that for **every** positive Schubert shape, at every rank \(n\ge1\), every zero \(t\) of its \(Z\)-polynomial with
\[
                          a^{-1}\le |t|\le a
\]
is simple, real and strictly negative. Uniformly in the shape this annulus contains a positive proportion of all zeros as \(n\to\infty\). Its radius constant is existential. The proof also applies to every probability distribution on positive-height masks \(J\subseteq[n-1]\) in the [unrestricted bulk theorem](unrestricted_bulk_density.md). The same-shape matroid statement uses [Alexandersson's Motzkin–rook formula](https://www.symmetricfunctions.com/schubertMatroidZ.htm).

Let \(F_n(x)\) be the average of the transformed path polynomials, \(x=(1+t)/(1-t)\). Define the real polynomial
\[
 {\cal P}_n(s)=\zeta^n F_n((\zeta+\zeta^{-1})/2),\qquad s=\zeta^2 .
\]
All transformed path polynomials have parity \(n\), so \({\cal P}_n(s)=s^n{\cal P}_n(1/s)\). Each first-return polynomial \(\widehat f_b(s)\) and each permitted-endpoint return sum \(g_l(s)\) in the companion proof likewise has real coefficients and equals its degree-\(b\), respectively degree-\(l\), reversal. This follows from reversing the argument in its definition or multiplying reciprocal first-return factors.

For real \(-1\le s\le0\) all \(\widehat f_b(s)\) are nonnegative. Indeed \(\widehat f_1=(1+s)/2\), and for \(b\ge2\) the polynomial is \((1-s)^2\mathbb E(1-U+Us)^{b-2}/16\), \(U\sim{\rm Beta}(3/2,3/2)\). The variable \(1-U+Us\) is symmetric about \((1+s)/2\ge0\); its integer moments are nonnegative by the even central-moment expansion. When \(s>-1\) all those factors are strictly positive. In particular the companion endpoint sum \(\Phi_n(s)\), an average of products of two sums beginning with 1, satisfies \(\Phi_n(s)\ge1\) on \([-1,0]\).

The family \(\Phi_n\) is uniformly equicontinuous on compact subsets of \(\{|s|\le1,\ s\ne1\}\). This follows directly by cutting its endpoint sums at \(H\) with uniform \(O(H^{-1/2})\) error by (3) of the companion proof; the remaining functions are convex combinations of finitely many polynomials. In particular there is a fixed relative neighborhood \(U_0\) of the segment \([-1,0]\) in the closed disk such that \(\Re\Phi_n>1/2\) on \(U_0\) for every mask distribution at every rank. Choose a smaller closed neighborhood \(U_1\subset U_0\) separated from the edge of \(U_0\), invariant under conjugation and staying away from 1.

There is an elementary replacement for the norm-controlled inversion theorem on exactly the neighborhood needed here. At every real \(s\in[-1,0]\) the first-return coefficients are nonnegative, and by the symbol at \(v=1\) their sum is \((3+s)/4\le3/4\). Uniform \(O((1+b)^{-3/2})\) decay from the beta integral makes their absolute sum continuous on the closed disk away from 1. Thus on a fixed neighborhood of the whole segment it is at most some \(\rho<1\), and \(p_b=|\widehat f_b|\le C(1+b)^{-3/2}\) there. For \(r\) successive gaps of total length \(l\), one gap has length at least \(l/r\). Choosing its position, bounding its coefficient by \(Cr^{3/2}(1+l)^{-3/2}\), and summing all others freely gives
\[
                (p^{*r})_l\le C r^{5/2}\rho^{r-1}(1+l)^{-3/2}.
\]
Summing over \(r\) bounds every allowed-return entry by \(C'(1+l)^{-3/2}\) uniformly over all masks, since forbidding a return only removes terms in this absolute majorant. Hence all the local endpoint compactness and the midpoint tails used below also follow without any matrix inversion theorem.

## Two coefficient limits

Set \(c_l=[v^l]\sqrt{1-v}\), so \(c_0=1,\ c_l<0\) for \(l\ge1\), and \(l^{3/2}c_l\to-1/(2\sqrt\pi)\). The exact symbol (1) in the companion paper gives for \(l\ge2\)
\[
                 \widehat f_l(s)=-\tfrac12\sum_{d=0}^l c_{l-d}c_d\,s^d .
\]
Let \(n\to\infty\), \(l=n-L\) for fixed \(L\), and put \(c(s)=\sqrt{1-s}/(4\sqrt\pi)\) with the branch positive at zero. This convolution has the following limits.

* If \(s_n\to s_0\in U_1,\ |s_n|\le1,\ |s_n|^n\to0\), then \(n^{3/2}\widehat f_{n-L}(s_n)\to c(s_0)\).
* If \(s=\sigma_n e^{v/n}\), \(|\sigma_n|=1,\ \sigma_n\to s_0\in U_1,\ \sigma_n^n\to\eta\), then
\[
 n^{3/2}\widehat f_{n-L}(\sigma_n e^{v/n})
       \longrightarrow c(s_0)+\eta e^v s_0^{-L}\overline{c(s_0)}
\]
locally uniformly for complex \(v\).

Indeed the terms with fixed \(d\) give \(c(s_0)\) after summation. The terms with \(l-d\) fixed vanish in the first case; in the second they give the displayed conjugate term. Between \(d>H\) and \(l-d>H\), the larger index is at least \(l/2\) and the absolute sum after normalization is \(O(H^{-1/2})\), also uniformly on \(|v|\le R\) since \(|s|^d\le e^R\). This proves both limits.

Multiply the exact midpoint factorization (4) of the companion paper by \(\zeta^n\). Its summand now reads \(g_i^L(s)g_j^R(s)\widehat f_{n-i-j}(s)\), followed by the joint placement average. The same uniform midpoint tail \(O(H^{-1/2}+n^{-1})\) after normalization applies on \(U_1\), by the pointwise decay there. In the second coefficient limit this remains true locally uniformly in \(v\), including on the side \(|s|>1\); reciprocating each polynomial first replaces \(s\) by \(1/s\) and contributes a total factor of modulus at most \(e^R\). Even when \(|s|\le1\) and \(s=\sigma_n e^{v/n}\) lies just outside \(U_1\), the corresponding bounds hold on the surrounding compact subset of \(U_0\).

By compactness pass to a subsequence with \(\Phi_n\to\Phi\) as in the companion paper, including convergence of every fixed finite joint endpoint distribution. In the first case the result is
\[
                n^{3/2}{\cal P}_n(s_n)\longrightarrow c(s_0)\Phi(s_0)\ne0 .
\]
In the second case the result is locally uniform in the \(v\)-plane and equals
\[
 n^{3/2}{\cal P}_n(\sigma_n e^{v/n})
           \longrightarrow B+\eta e^v\overline B,\qquad B=c(s_0)\Phi(s_0)\ne0 .
                                                                    \tag{1}
\]
For the second term, multiplying an endpoint entry at \(s_0\) by \(s_0^{-i}\) gives its conjugate by reciprocity, and the joint weights are real. These limits follow by holding \(H\) fixed and then taking \(H\to\infty\).

## Excluding all competing complex roots

Suppose a sequence of roots \(s_n\in U_1,\ |s_n|\le1\) is nonunit or nonsimple as \(n\to\infty\). The first coefficient limit rules out a subsequence with \(|s_n|^n\to0\). On a remaining subsequence \(s_n=\sigma_n e^{v_n/n}\) with \(v_n=n\log|s_n|\) bounded and real, and \(\sigma_n^n\to\eta\) on the unit circle. Choose a convergent subsequence \(v_n\to v_*\). By (1), \(B+\eta e^{v_*}\overline B=0\); taking moduli gives \(v_*=0\). Thus \(\eta=-B/\overline B\) and the limiting function is \(B(1-e^v)\), with precisely one zero in \(|v|<1\), simple. Rouché gives exactly one finite-row root in that disk for all large \(n\), counted with multiplicity. Because \({\cal P}_n\) is real and reciprocal and \(|\sigma_n|=1\), its zeros in this coordinate are invariant under \(v\mapsto-\bar v\). The unique zero is fixed; since \(v_n\) is real it equals zero. This contradicts either proposed failure. All zeros in \(U_1\) inside the closed disk are consequently simple and of modulus one, for all sufficiently large \(n\), uniformly in the distributions.

For a nonzero \(t\) near the unit circle choose a square root with \(\Re\sqrt t\ge0\), and put \(\zeta=(1-\sqrt t)/(1+\sqrt t)\). Then \(|\zeta|\le1,\ t=((1-\zeta)/(1+\zeta))^2\), and \(x=(\zeta+\zeta^{-1})/2\) when the expression is finite. For \(|t|=1\) this \(\zeta\) is purely imaginary and \(s=\zeta^2\in[-1,0]\). Both choices at \(t=-1\) give \(s=-1\). By compactness a closed annulus about \(|t|=1\) of positive thickness maps into \(U_1\) under every such branch choice. At \(t=1\) the cleared polynomial \({\cal P}_n(0)>0\) (equivalently the original path polynomial is positive at 1). At any other root in that annulus the results above give \(|\zeta|=1\), so \(t\) is strictly negative and the local change of variables preserves multiplicity: here \(\zeta\ne0,\pm1\), and the square root is locally holomorphic at \(t\ne0\). This proves the large-rank conclusion.

At each fixed positive rank the original polynomial is nonzero on the whole unit circle except for a simple zero at \(-1\) when \(n\) is odd. Indeed on \((-1,0]\) in the \(s\)-variable every path weight in the return expansion is nonnegative and the unrestricted single first-return piece contributes \(\widehat f_n(s)>0\). At \(s=-1\), equivalently \(x=0,t=-1\), an even rank has at least one wholly positive Dyck excursion, and all surviving paths have the same sign \((-1)^{n/2}\). At odd \(n\ge3\) the coefficient of \(x\) in \(F_n(x)\) counts the paths with exactly one horizontal step, multiplied by \((-1/4)^{(n-1)/2}\); there is a wholly positive excursion with that horizontal step, satisfying any mask. All other paths vanish at least cubically. Rank one is immediate. For a sequence of distributions at fixed rank, pass to a limit in their finite probability simplex. Uniform polynomial convergence, this unit-circle assertion and Rouché near the possible simple root at \(-1\) forbid any sequence of nonreal or nonsimple roots approaching the unit circle. The finitely many ranks below the large-rank conclusion can therefore be incorporated by decreasing \(a>1\). Finally the angular counting theorem of the companion gives a positive linear count in any smaller closed negative interval about \(-1\) inside the annulus.

## Local spacing, including the root at the center

On a smaller fixed negative interval about \(-1\), each consecutive pair of roots has angular gap \((\pi+o(1))/n\) in the coordinate \(\phi=2\arctan\sqrt{-t}\), uniformly over all distributions. Every point of a still smaller interval is within \((\pi/2+o(1))/n\) in angle of a simple root. These statements in particular give a positive proportion of roots inside the annulus directly.

Indeed take an arbitrary center \(\sigma_n=e^{2\mathrm i\phi_n}\) on a compact circular arc inside \(U_1\) about \(-1\). After taking subsequences, (1) holds with \(B\ne0,\ |\eta|=1\). Its limiting zeros form an imaginary arithmetic progression of step \(2\pi\mathrm i\), with some zero within distance \(\pi\) of the origin. Rouché on arbitrarily small fixed disks about these zeros gives one nearby finite-rank zero each. The disks are invariant under \(v\mapsto-\bar v\), so each finite-rank zero is simple and imaginary in \(v\). If the center is already a root, the limiting function is \(B(1-e^v)\); discs at zero and at \(2\pi\mathrm i\) then each contain exactly one zero, and uniform convergence on a compact intervening strip excludes any others between them. As \(\phi=\phi_n+\Im v/(2n)\) on the circle, these are exactly the stated distance and spacing. By the subsequence argument the little-oh errors are uniform. In the original variable the spacing in \(|t|\) is \((\pi+o(1))\sqrt{|t|}(1+|t|)/n\).

At the exact center \(\sigma_n=-1\), both \(c(-1)\) and \(\Phi(-1)\) are positive real, and \(\eta=(-1)^n\) along a fixed parity. For every fixed integer \(l\), there is a simple negative root with
\[
 t=-1-\frac{(2l+\mathbf1_{\{n\ {\rm even}\}})\pi+o(1)}{n}.
\]
These are all roots at bounded distance in the coordinate \(n(t+1)\) in the local-limit sense: any convergent scaled-root subsequence lands on the indicated lattice for its parity, and each lattice point attracts a unique simple root. For odd \(n\) the root with \(l=0\) equals \(-1\) exactly.
