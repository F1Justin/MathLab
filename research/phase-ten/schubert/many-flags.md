# High-frequency positivity for any fixed number of long columns

**Near-full flags, all fixed column counts.** For every fixed integer \(m\ge1\) there exist \(N_m\in\mathbb N\) and \(0<\eta_m<1\) such that for every \(n\ge N_m\), every \((1-\eta_m)n\le H_1\le\cdots\le H_m<n\), all \(p,q\ge0\) and all choices of finite nonnegative column weights, the board \(1^p,2^q,H_1,\dots,H_m\) has exactly \(n\) simple negative \(Z\)-zeros. The heights are independent within this interval. The constants may depend on \(m\). The proof below establishes positivity of every complete Bessel coefficient, with the true node condition used as a two-ended boundary condition for a scalar recurrence.

**Theorem.** Fix an integer \(m\ge1\) and \(a>0\). For any sequence of ranks with \(an\le H_1\le\cdots\le H_m<n\), all grouped mixed coefficients of the weighted board \(1^p,2^q,H_1,\dots,H_m\) have strictly positive quotients at every sequence of positive Jacobi nodes with \(n\sin\theta\to\infty\), eventually. The statement is uniform in the flag heights in this range and allows arbitrary finite nonnegative column weights. It concerns signs at the indicated nodes. The bounded-frequency limit for the whole board is analyzed below for three near-full flags.

Write \(u=\sin\theta\), \(r=\cos\theta\), \(R=rA_{n-1}(r)\), \(A_j=P_j^{(1,1)}(r)/(j+1)\), \(A_n(r)=0\). For a nonempty short mask \(S\) write \(F_{j,S}=D_{j,S}\) from the [two-flag identity](../../phase-nine/schubert/two-flag-theorem.md); for the empty mask \(F_{j,\varnothing}=A_j\). The last selected short row is \(s=\max S\) or zero. For a specified set of \(m\) long columns, its allowed increasing marked rows \(s<j_1<\cdots<j_m<n\) satisfy \(j_i\le H_i\). This is the ordered rook condition. For a marked row set \(J\), inclusion–exclusion for excursions avoiding zero at the marks gives
\[
 M(J)=\sum_{I\subseteq J}(-1)^{|I|} F_{i_1,S} A_{i_2-i_1}\cdots A_{n-i_{|I|}},
\]
where \(i_1<\cdots<i_{|I|}\) enumerate \(I\), and the empty term is \(F_{n,S}\). Indeed requiring zero at specified cuts factors an excursion into its intervening segments. The mixed quotient is the sum of \(-M(J)/R\). For two flags this recovers the four-term formula exactly. The same argument applies to all subcollections of a fixed family.

An actual-cut set of size \(t\) can be completed to an admissible \(m\)-set in at most \(n^{m-t}\) ways. Among its \(t+1\) segments at least one has length \(\ell\ge n/(t+1)\). Normalize that factor by \(A_{n-1}\) and use reverse indices \(n-\ell\le(1-1/(t+1))n\); the extra shifts in a leading short mask are at most two. For \(r\ge1/2\), an ordinary large factor is \(O_m(1/u)\) after division. A large leading nonempty mask is \(O_m(1)\) by the reverse-state identities. Summing each of the remaining \(t\) factors independently costs \(O(1/u)\) for \(A\), or \(O(1)\) for a nonempty mask. The choices of these \(t\) lengths determine the remaining large length and hence the actual cuts, so this bound counts all terms. Before multiplication by the completion count the absolute costs are \(O_m(u^{-(t+1)})\) for an empty short mask and \(O_m(u^{-t})\) for any nonempty mask. These estimates follow from the [single- and double-cut summability bounds](../../phase-nine/schubert/one-small-double.md).

At \(r\le1/2\) the large reverse factor before division by \(r\) is bounded and its derivative is \(O_m(1+\sum i)\), summing the other segment lengths \(i\). Each of those factors is \(O((1+i)^{-3/2})\) and its derivative is \(O((1+i)^{-1/2})\). The product has odd parity. Integrate a derivative of its odd factor from zero to bound the divided product. On summing the remaining \(t\) lengths this costs \(O_m(\sqrt n)\) for every fixed \(t\ge1\), since at most one of the summable factors incurs a factor \(O(1+i)\).

For a nonempty short mask, the term with no actual cuts is its constant node drift times the number of admissible marked sets. That number is at least \(\binom{\lfloor an\rfloor-2}{m}\). Removing initial rows 1 and 2 changes the count by \(O_m(n^{m-1})\). Consequently the three grouped drifts have leading multipliers \(1,1+\alpha b,1+\alpha y\), bounded below by a positive absolute constant at large rank. The sum of all terms with \(t\ge1\) is \(o(n^m)\): away from the center the relative bound at each \(t\) is \(O_m((nu)^{-t})\); in the center it is \(O_m(n^{1/2-t})\).

For the empty short mask the term with no actual cuts vanishes. Put \(S_D=\sum_{j=1}^D A_j A_{n-j}/R\) and let \(w_j\) be the number of allowable \(m\)-sets containing \(j\). The one-actual-cut contribution is exactly
\[
 \sum_{j=1}^{n-1} w_j(S_j-S_{j-1})=\sum_{j=1}^{n-1}(w_j-w_{j+1})S_j,
 \qquad w_n=0.
\]
The sequence \(w_j\) decreases weakly. Replacing a selected \(j+1\) by an absent \(j\) preserves the upper flag constraints, while sets containing both contribute equally. For \(j<H_1\) the reverse replacement also preserves the constraints, so \(w_1=\cdots=w_{H_1}\). In particular the Abel measure is supported on \(j\ge H_1\), and its mass is at least \(\binom{H_1-1}{m-1}\). The [arbitrary-cut lower bound](../../phase-nine/schubert/one-small-double.md) implies \(\liminf\min_{H_1\le j<n}u^2S_j>0\) along our sequence: choosing a minimizing index gives \(ju\ge anu\to\infty\). The leading term is thus bounded below by a positive constant times \(n^{m-1}/u^2\) along that sequence. For \(t\ge2\) the bounds above, with the completion count, are \(o(n^{m-1}/u^2)\). This proves the theorem.

## Arbitrary numbers of complete cuts at the Bessel edge

Let \(g(x)=2J_1(x)/x\), and let \(c>0\) be a zero of \(J_1\). Suppose \(n\theta\to c\), all \(H_i/n\to1\), and the number of columns is fixed. For an empty short mask, the complete \(m\)-flag quotient scaled by \(u^{m+1}\) tends to \([z^m]\mathcal G(z,c)/g'(c)\). For the nonempty groups after division by their edge multiplicities \(1,3,1\), the quotient scaled by \(u^m\) tends to \([z^m]\mathcal D(z,c)/g'(c)\), where
\[
 \mathcal G(z,c)=e^{cz}\sum_{h\ge0}(-z)^h g^{*(h+1)}(c),\qquad
 \mathcal D(z,c)=e^{cz}\sum_{h\ge0}(-z)^h (g'*g^{*h})(c).
\]
Here convolution is on the nonnegative half-line, \(g^{*0}\) is its identity, and \(z\) can be read formally. To derive the formulas, take the ordinary \(m\)-dimensional Riemann sum of the inclusion–exclusion integrands. The [finite-frequency limit](../../phase-nine/schubert/one-small-double.md) supplies the ordinary segment functions \(g\), the first masked segment \(g'\) with its multiplicity, and the node denominator \(-g'(c)\) after removal of one factor of \(u\). Almost-full flags yield the complete simplex since the omitted boundary has vanishing volume. In a term with \(h\) actual cuts, the other \(m-h\) marked points are free. Summing over their possible interleavings and integrating gives \(c^{m-h}/(m-h)!\); integrating the actual cut segments is their stated convolution.

The Laplace transform of \(g\) is \(2(\sqrt{1+p^2}-p)\). Its square is \(4-4p\widehat g(p)\), whence \(g*g=-4g'\). At the node \(g(c)=0\) this gives the exact coefficient-shift identity
\[
                         \mathcal G(z,c)=4z\mathcal D(z,c).
\]
More explicitly \(g^{*k}(c)=2^k k J_k(c)/c\). This follows by Laplace transformation from \(\mathcal L[kJ_k(t)/t](p)=(\sqrt{1+p^2}-p)^k\): differentiating the right side with respect to \(p\) yields minus the transform of \(kJ_k\), and both sides tend to zero at infinity. Thus every number of complete cuts gives finite rational functions of \(d=c^2\) by the Bessel recurrence at a zero of \(J_1\).

**Three-long-column theorem.** There are absolute \(\eta>0\) and \(N\) such that for every \(n\ge N\), all integers \((1-\eta)n\le H_1\le H_2\le H_3<n\), all \(p,q\ge0\), and all finite nonnegative weights, the board \(1^p,2^q,H_1,H_2,H_3\) has \(n\) simple negative \(Z\)-zeros. The same near-full proportional assertion holds for two long columns.

Indeed write \(D_m=[z^m]\mathcal D/g'(c)\), so the empty \(m\)-flag limit is \(4D_{m-1}\). Successive applications of \(J_{k+1}=2k J_k/c-J_{k-1}\) with \(J_1(c)=0\) give
\[
 D_0=1,\quad D_1=c(1-12/d),\quad D_2=\frac{c^2(d-16)(d-24)}{2d^2},\qquad
 D_3=\frac{c^3}{6d^3}(d^3-84d^2+2592d-23040).
\]
For example the normalized convolution coefficients \((g'*g^{*h})(c)/g'(c)\), for \(h=0,1,2,3\), are \(1,12/c,-8+192/d,-240/c+3840/c^3\). The first Bessel zero lies in \((383/100,4)\): the alternating series for \(g(383/100)\) through index seven exceeds \(1/4000\), while the upper partial sum through index four at 4 is negative. The first root exceeds \(\pi\) and successive roots have spacing greater than \(\pi\) by the inherited Sturm estimate, so these signs locate the first root. All other positive roots exceed \(2\pi\). Thus every node has \(d>73/5\), with the first below 16 and the rest above 24. The cubic in \(D_3\) has derivative \(3(d-28)^2+240\), and its value at \(73/5\) is \(1237/125\). All displayed coefficients are strictly positive.

If no such \(\eta,N\) existed, choosing \(\eta=1/l\), \(N=l\) would give a sequence with all three height ratios tending to one and at least one negative or zero mixed node quotient. Pass to a fixed long-column subset and short group. For \(nu\to\infty\) the high-frequency theorem just proved supplies its sign. With bounded \(nu\), take the same-index Bessel limit; the explicit coefficients above handle every subset of up to three columns. The single-column theorem and the endpoint, parity and node count finish the proof. The following argument covers every subsequent coefficient as well.

## A moment formula for the complete marking series

For every real \(c>0\), as an identity in \(z\),
\[
 \mathcal G(z,c)=1-\frac14\int_0^c (c-t)e^{zt}g(\sqrt{ct})\,dt.         \tag{1}
\]
Here is a derivation using ordinary integrals. The one-sided Laplace transform in \(c\) of \(e^{-cz}\mathcal G\) is \(\widehat g/(1+z\widehat g)=1/(p+z+\widehat g/4)\), since \(1/\widehat g=p+\widehat g/4\). Invert it by expanding the factor \(e^{-s\widehat g/4}\) in \(\int_0^\infty e^{-s(p+z)}e^{-s\widehat g/4}ds\). In the original variable this gives
\[
 e^{-cz}+\int_0^c e^{-s z}\sum_{k\ge1}\frac{(-s/4)^k}{k!}g^{*k}(c-s)\,ds.
\]
For large real \(p\) all transforms and exchanges are justified by \(|g^{*k}(t)|\le t^{k-1}/(k-1)!\); after integration the absolute majorant is a convergent geometric series. With \(t=c-s\), the previously derived Bessel convolution formula makes the inner series
\[
 -\frac{s}{2t}\sum_{k\ge0}\frac{(-s/2)^k}{k!}J_{k+1}(t)
 =-\frac{s}{2\sqrt{ct}}J_1(\sqrt{ct})=-\frac{s}{4}g(\sqrt{ct}).
\]
The middle identity is the Taylor series of \(J_1(\sqrt{v})/\sqrt{v}\) about \(v=t^2\), evaluated at \(v=t^2+ts\): its \(k\)-th derivative is \((-1/2)^k v^{-(k+1)/2}J_{k+1}(\sqrt v)\). The value at \(t=0\) follows by continuity. Multiplication by \(e^{cz}\) proves (1).

## Strict moment inequalities at every Bessel node

Fix \(J_1(c)=0\). Put \(\alpha=c^2/4\), \(\phi(s)=g(c\sqrt s)\), \(M_j=\int_0^1s^j\phi(s)ds\), and \(b_j=-\alpha M_j/\phi'(1)\). The denominator is nonzero, since \(\phi'(1)=c g'(c)/2\). The Bessel equation becomes \((s^2\phi')'=-\alpha s\phi\). Using \(\phi(1)=0\) and regularity at zero, integration by parts twice gives
\[
 b_1=1,\qquad b_j=1-t_j b_{j-1},\quad t_j=j(j-1)/\alpha\quad(j\ge2).
\]
In addition \(b_j\) is bounded, since \(|M_j|\le1/(j+1)\). This condition at large index uses the actual Bessel node; the forward recurrence alone does not imply it.

**Moment theorem.** \(b_j>b_{j+1}>0\) for every \(j\ge1\).

Let \(p_j=(1+t_{j+1})^{-1}\), \(p_0=1\), \(q_j=p_{j-1}-p_j>0\), and \(e_j=b_j-p_j\). Then \(e_1=q_1\) and \(e_j=q_j-t_j e_{j-1}\). Set \(T_j=j!(j-1)!/\alpha^{j-1}\), \(E_j=e_j/T_j\), \(Q_j=q_j/T_j\), with \(E_0=0\). We have
\[
 E_j=Q_j-E_{j-1},\qquad E_j\longrightarrow0.
\]
The second assertion follows from boundedness of \(b_j,p_j\) and the growth of \(T_j\). The positive sequence \(Q_j\) is unimodal with at most a two-point plateau. Indeed, for \(j\ge2\),
\[
 \frac{Q_j}{Q_{j-1}}=\frac{j(1+t_{j-1})}{(j-1)t_j(1+t_{j+1})}.
\]
This ratio exceeds one precisely when
\[
 \alpha^2-\alpha(j-1)-j(j+1)(j-1)^2>0.
\]
The latter expression decreases strictly with the integer \(j\) and is eventually negative. On the strictly increasing side, \(E_j=Q_j-Q_{j-1}+Q_{j-2}-\cdots\) is positive by grouping adjacent terms. For each remaining index, use the boundary at infinity to write \(E_j=Q_{j+1}-Q_{j+2}+Q_{j+3}-\cdots\). This tail starts on the strictly decreasing side and is strictly positive. In case of a two-point plateau, its first index is already covered by the increasing side and its second by the decreasing tail. The tails converge absolutely by factorial decay. Therefore \(e_j>0\) for every \(j\). Since \(b_j-b_{j+1}=(1+t_{j+1})e_j\) and \(b_{j+1}>p_{j+1}>0\), the theorem follows.

Reading (1) at order \(m\ge1\) gives exactly
\[
 \frac{[z^m]\mathcal G(z,c)}{g'(c)}
 =\frac{c^{m+1}}{2m!}(b_m-b_{m+1})>0.
\]
The identity \(\mathcal G=4z\mathcal D\) at the node gives strict positivity of every decorated coefficient too. Apply the three-column compactness argument to the finitely many subsets of any fixed \(m\) flags. The full-height bound at bounded frequency is now available for every subset size, and the macroscopic high-frequency theorem applies on the complementary sequences. This proves the near-full theorem at the beginning of the note. Explicit \(N_m,\eta_m\), and bounds uniform in a growing number of flags, remain open.
