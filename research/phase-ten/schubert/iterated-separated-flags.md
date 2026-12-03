# Appending arbitrary numbers of sufficiently high Schubert columns

List only columns of height at least 3 in the fixed nondecreasing list \(\mathbf h=(h_1,\ldots,h_d)\); absorb heights 1 and 2 into their short families. Call its free signs strict if the following finite collection of polynomials is positive on the closed interval \(0\le r\le1\). Take each subset of those physical columns, expand its ordered rook choices together with each of the four short-column groups, omit empty groups, and normalize its marked excursion sum by \(-rA_{n-1}(r)\) at Jacobi nodes. Retain coefficients for choices with at least one marked row. Their free polynomials are obtained by replacing every bounded reverse coefficient \(V_i=A_{n-i}/A_{n-1}\) by \(U_{i-1}(r)\). For the short-only groups this includes replacing \((2n+1)/(n-1)\) by 2. The endpoints use these polynomial values after applying the node identity \(A_n=0\).

**Extension theorem.** If \(\mathbf h\) has strict free signs, there is an integer \(L_0(\mathbf h)\) such that every \(L\ge L_0(\mathbf h)\) has both properties below.

1. For every rank \(n>L\), all \(p,q\ge0\) and all independent finite nonnegative column weights, the board \(1^p,2^q,\mathbf h,L\) has \(n\) simple negative \(Z\)-zeros.
2. The enlarged list \((\mathbf h,L)\) has strict free signs.

Consequently one may start from any prescribed single height \(h\), or any of the certified bounded pairs, and append any finite number of columns. At each step every height above the threshold of the already chosen tuple is allowed. After the last choice the conclusion holds simultaneously in every rank greater than the last height. The thresholds may depend on the full earlier tuple. The single-height starting condition is proved in the [fixed-first argument](full-second-boundary.md), and the top Newton differences give it for the [bounded pairs](double-large-height.md). Heights 1 and 2 can also be included among the short columns.

## Fixed marked rows

Fix a nonempty set \(T=\{t_1<\cdots<t_d\}\) of old marked rows, incorporating the original short mask and the selected earlier large columns. Write \(t=t_1,\ k=t_d,\ T_{<a}=\{t_1,\ldots,t_{a-1}\}\). For \(i>k\) the exact first-cut expansion is
\[
 F_{i,T}=A_i-A_t A_{i-t}
             -\sum_{a=2}^d F_{t_a,T_{<a}}A_{i-t_a}.
\]
It follows by successively adding marks. With a fixed order between equal-height columns, deleting the last selected physical column deletes its largest marked row. Thus a fixed old choice has exactly the continuations \(k<i\le L\). At a positive zero of \(A_n\), set \(b_{n,T}=-F_{n,T}/(rA_{n-1})\). The total contribution from adding the new mark at every allowed row is
\[
  (L-k)b_{n,T}+\sum_{i=k+1}^{L}F_{i,T}V_i/r.                    \tag{1}
\]
Each \(b_{n,T}\) converges coefficientwise in \(r^2\) to the polynomial \(b_T^*\) given by the free substitution. Indeed apply the displayed fixed-cut expansion at \(i=n\), cancel its zero \(A_n\), and use the bounded reverse recurrence at the fixed indices \(t_a\). Parity makes the division by \(r\) exact. The free analogue of (1) simply uses \(b_T^*, U_{i-1}\). The case \(T=\varnothing\) with the new column selected is the empty single-height group, whose finite and free signs have already been proved for every \(L\).

Suppose \(L\to\infty\). When \(u=\sqrt{1-r^2}\) stays bounded below, the sum in (1) is \(O_{\mathbf h}(\sqrt L)\) along the sequence, with the constant also depending on the lower bound for \(u\). Indeed each \(F_{i,T}\) is a fixed finite combination of shifted \(A_{i-v}\) with polynomial coefficients of fixed parity. Through the first half of a finite row use the forward envelopes and after the midpoint use \(A_{i-v}V_i=A_{n-i}V_{n-i+v}\). The reflected half occurs only when \(n<2L\). Division by \(r\) near zero costs one derivative of an odd factor, giving \(O_{\mathbf h}((1+\min(i,n-i))^{-1/2})\). Away from zero the ordinary \(-3/2\) exponent is summable. In the free model use the forward bound everywhere, including its derivative at zero. These are the [fixed-shift estimates](full-second-boundary.md). After division by \(L\) and summation over the finitely many choices \(T\) belonging to an old group, the limit is its strictly positive free polynomial at the limiting \(r\). Only its grouped sign is needed.

It remains to handle \(r\to1\). Each bounded \(F_{t_a,T_{<a}}\), \(a\ge2\), vanishes at \(r=1\), since \(A_i(1)=1\) and a first mark removes that constant value. Thus these polynomial coefficients are \(O_{\mathbf h}(u^2)\). We have \(A_t=1+O_{\mathbf h}(u^2)\) and \(V_t/r\to t\), including in the free model. Consequently \(b_{n,T}=t+o(1)\). If \(Lu\to\infty\), the first two terms of the fixed-cut expansion satisfy
\[
 \sum_{k<i\le L}|(A_i-A_t A_{i-t})V_i|=O_{\mathbf h}(1/u).
\]
This is the [telescoping first-mark bound](../../phase-nine/schubert/one-small-double.md). Each remaining shifted sum \(\sum_{k<i\le L}|A_{i-t_a}V_i|\) is \(O_{\mathbf h}(u^{-2})\) by its forward and reflected bounds. Multiplication by its \(O_{\mathbf h}(u^2)\) coefficient leaves \(O_{\mathbf h}(1)\). The same estimates hold for \(V_i=U_{i-1}\), using just the forward half. Thus (1) divided by \(L\) tends to \(t>0\) for each old row choice.

If \(Lu\) stays bounded, pass to \(L\theta\to Y\), with \(\theta=\arccos r\). Uniformly for \(k<i\le L\), the fixed difference of length \(t\) gives
\[
     F_{i,T}/(tu)=g'(i\theta)+o(1),\qquad g(s)=2J_1(s)/s.
\]
Here one takes the \(t\) consecutive forward differences in \(A_i-A_{i-t}\); the factor \(1-A_t\) and every later mark contribute \(O_{\mathbf h}(u)\) after division. The [single-insertion derivation](one-short-many-full.md) supplies the uniform difference limit. At bounded total frequency take a positive Bessel zero \(c=\lim n\theta\); then \(uV_i/r=q_c(i\theta)+o(1)\), \(q_c(s)=-g(c-s)/g'(c)\). The limit of (1) divided by \(tL\) is \(Y^{-1}\int_0^Y[1+g'(s)q_c(s)]\,ds>1/8\), with value 1 when \(Y=0\). At unbounded total frequency the condition \(Lu=O(1)\) gives \(L=o(n)\), so the same reverse limit uses \(\sin(i\theta)\); the integrand is at least \(5/8\). The free model has exactly this sine factor in the limit. At its endpoint \(r=1\) the contribution is exactly \((L-k)t\). [Bessel prefix estimate](../../phase-nine/schubert/large-rank-theorem.md)

There are only finitely many old subsets, masks and fixed row choices. In (1) they give strict positivity for all sufficiently large \(L\), simultaneously in the finite-node and free problems, by the preceding subsequence limits. Groups omitting \(L\) already have strict free signs; coefficientwise convergence on \([0,1]\) gives their strict finite signs for all sufficiently large ranks. Enlarging \(L_0\) enforces these signs whenever \(n>L\). The alternating-node argument and parity yield the full finite root count. The strict free signs of the enlarged list supply exactly the hypothesis for the next extension.

## An effective extension bound for the free polynomials

Given the rational polynomials for a fixed old list with strict free signs, one can compute an integer \(L_{\mathrm{free}}\) that certifies the free signs for every \(L\ge L_{\mathrm{free}}\) in one step. The argument uses two ordinary Chebyshev sums and a variance estimate. It applies to any number of fixed earlier columns.

For a nonempty fixed \(T\) as above, write \(F_{i,T}=\sum_{v=0}^{k}p_v(r)A_{i-v}(r)\), with \(p_0=1\) and \(p_{t_a}=-F_{t_a,T_{<a}}\). Set \(\|p\|_1=\sum_j|[r^j]p|\). Each \(p_v\) has parity \(v\). To bound the edge, use \(Z=r+i u V\) with the semicircle variable \(V\), so \(A_i=\mathbb E Z^i\). For independent copies \(Z,Z'\),
\[
  \operatorname{Var}(Z^t)=\tfrac12\mathbb E|Z^t-(Z')^t|^2
  \le t^2u^2/4,\qquad
  |A_i-A_t A_{i-t}|\le tu/2 .
\]
The second inequality follows from Cauchy–Schwarz for the centered powers and \(\operatorname{Var}(Z^{i-t})\le1\). Both hold uniformly in \(i\ge t\). All \(p_{t_a}\), \(a\ge2\), vanish at both \(r=1\) and \(r=-1\) by parity. Put \(B_T=\sum_{a=2}^d\|p_{t_a}/(1-r^2)\|_1\). Then \(|F_{i,T}|\le tu/2+B_Tu^2\) for all \(i>k\).

Choose a common rational \(0<u_*\le1/4\) so small that \(B_Tu_*\le t/8\) and \(b_T^*(r)\ge7t/8\) whenever \(u\le u_*\), for every old choice. This is effective: write \(b_T^*(r)=\sum d_j r^{2j}\), use \(b_T^*(1)=t\) and \(|b_T^*(r)-t|\le u^2\sum j|d_j|\). Since \(|U_{i-1}|\le1/u\) and \(r\ge7/8\) on this edge, every individual new contribution is at least \(7t/8-5t/7>0\); at the endpoint it equals \(t\).

For \(u\ge u_*\), use \(T_j(\cos\theta)=\cos(j\theta)\) and denote
\[
 S_M=\sum_{m=1}^M A_m U_{m-1}/r,\qquad C_M=\sum_{m=0}^M A_m T_m .
\]
The [convex sine-coefficient formula](../../phase-nine/schubert/large-rank-theorem.md) gives \(0\le u^2 S_M\le 2b_1-b_2\le b_0<4\), with the \(b_j\) from that formula and \(S_0=0\). Also \(|C_M|\le4/u\): it is the real part of \(\mathbb E[(1-w^{M+1})/(1-w)]\), \(w=1-T+Te^{2i\theta}\) with \(T\sim\mathrm{Beta}(3/2,3/2)\) and \(\mathbb E(T^{-1})=4\). Sine addition gives the exact identity \(U_{m+v-1}=T_v U_{m-1}+U_{v-1}T_m\), using \(U_{-1}=0\).

Thus each shift in the sum in (1) is a difference of two \(S\)-prefixes times \(p_vT_v\), and two \(C\)-prefixes times \(p_vU_{v-1}/r\). The latter multiplier is a polynomial: the numerator has odd parity. Uniformly in \(L\) and \(u\ge u_*\), the absolute sum after summing in \(i\) for one old \(T\) is bounded by
\[
 M_T=\frac8{u_*^2}\sum_{v=0}^k\|p_v\|_1+
           \frac8{u_*}\sum_{v=0}^k\|p_v U_{v-1}/r\|_1.
\]
Fix a present old group \(\mathcal G\) all of whose choices are nonempty and find a rational lower bound \(\delta_{\mathcal G}>0\) on its free polynomial over \([0,1]\), for instance by Bernstein subdivision. Formula (1) gives the new group a lower bound
\[
  L\delta_{\mathcal G}-
     \sum_{T\in\mathcal G}\bigl((\max T)\|b_T^*\|_1+M_T\bigr)
\]
throughout \(u\ge u_*\). Include each old choice with its original multiplicity. Taking an integer strictly above all the corresponding ratios and at least the final old height gives \(L_{\mathrm{free}}\). The case of an empty old choice is the known free single-height group. In particular a prespecified first height \(H\) has an effective cutoff on \(K\) for its four free double quotients; only finitely many smaller \(K\)'s require direct polynomial tests. The finite-rank extension theorem above additionally uses the Jacobi nodes.

## A uniform double-column starting margin

There are absolute constants \(K_f,\gamma>0\) such that, for all \(K\ge K_f\), all \(3\le H\le K\), all \(0\le r\le1\), and every present group selecting both long columns, its free quotient satisfies \(Q^*_{H,K,G}(r)\ge\gamma K\). Consequently for each \(K\ge K_f\) there is a single \(L_0(K)\) such that all \(1\le H\le K\), all \(L\ge L_0(K)\), and all \(n>L\) give real-rooted three-column boards as above. Every such fixed triple is again an admissible starting tuple.

Suppose \(K\to\infty\) along a sequence with a fixed present group. If \(H\) stays bounded, take it fixed. The proof of (1) in the free model gives a strictly positive subsequential lower limit for \(Q^*/K\) in every regime. At \(u\) bounded below it is the strictly positive old single-height group. At \(r\to1\) each old tuple contributes at least a positive absolute fraction of its first marked row in the limit.

Now take \(H\to\infty\). The free model has \(V_i=U_{i-1}\) at every index, so all the sublinear-cut estimates in the [two-cut proof](../../phase-nine/schubert/double-proportional.md) apply directly: each bounded reverse state is the exact rotation and all finite-transfer errors vanish. If \(Hu\to\infty\), they give \(u^2 Q^*_{\varnothing}/K\to2\). For each decorated group its positive constant drift times \(HK-H(H+1)/2\) dominates the errors \(o(HK)\); its drift is bounded below uniformly on \([0,1]\). This also covers \(r=0\) by the odd-factor derivative estimates there.

If \(Hu\) stays bounded, then \(r\to1\). Each decorated pair of original multiplicity \(m\) contributes at least \(m(1/64-o(1))\). Thus the decorated quotient divided by \(K\) tends to infinity. Pass now to \(Hu\to X,\ Ku\to Y\) in the extended real line for the empty group. At \(X=0\) each pair \(j<k\) contributes at least \((5/8-o(1))j\), including the limiting value \(j\) at \(r=1\). The sum of \(j(K-j)\) over \(j\le H\) is bounded below by an absolute positive multiple of \(KH^2\) for \(K\ge H\ge3\). If \(0<X<\infty=Y\), then \(u^2 Q^*_{\varnothing}/K\to\int_0^Xg(s)\sin(s)\,ds>0\). Finally at \(0<X\le Y<\infty\) the ordinary Riemann sum gives \(u^3 Q^*_{\varnothing}\to E(X,Y)>0\) by the same free-triangle theorem, so \(Q^*_{\varnothing}/K\to\infty\). All asserted limits use the free sine factor independent of the finite-rank Bessel node. These cases rule out any sequence with nonpositive lower limit of \(Q^*/K\), proving the margin. For \(H=1,2\) the extra column belongs to the short family. Taking the maximum of the finitely many extension thresholds at the chosen \(K\) proves the three-column statement.
