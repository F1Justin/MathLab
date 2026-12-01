# One short flag preceding any fixed number of near-full flags

**Theorem.** For every fixed integer \(m\ge2\) there are \(N_m\in\mathbb N\) and \(\epsilon_m,\eta_m\in(0,1)\) such that for \(n\ge N_m\),
\[
  1\le H_1\le\epsilon_m n,\qquad (1-\eta_m)n\le H_2\le\cdots\le H_m<n,
  \qquad H_1\le H_2,
\]
the weighted Schubert board \(1^p,2^q,H_1,\ldots,H_m\) has \(n\) simple negative \(Z\)-zeros, for all \(p,q\ge0\) and all independent finite nonnegative weights. In particular \(H_1\) may be bounded or may grow proportionally to the rank.

**Three columns with two free upper heights.** For each \(0<a<1\) there exist \(N(a)\) and \(\epsilon(a)>0\) such that for every \(n\ge N(a)\), all integer heights \(1\le H_1\le\epsilon(a)n\), \(an\le H_2\le H_3<n\), \(H_1\le H_2\), and every short-column family and weighting as above, the three-long-column board has \(n\) simple negative \(Z\)-zeros. Both upper heights can range independently over the entire prescribed macroscopic interval.

We first prove the insertion result used for both assertions. Consider a sequence of ranks with first height \(H=o(n)\) and \(l\ge1\) subsequent selected heights \(K_1\le\cdots\le K_l<n\) satisfying \(K_1\ge an\). Here \(l\) and \(a>0\) are fixed. As in the [general marked-set expansion](many-flags.md), rows \(j<k_1<\cdots<k_l\) are permitted when \(j\le H\) and \(k_i\le K_i\), with \(j>s=\max S\) for the original short mask \(S\). Write \(R=rA_{n-1}\), \(r=\cos\theta\), \(u=\sin\theta\), and \(V_i=A_{n-i}/A_{n-1}\). We may absorb \(H=1,2\) into the short columns of the base family.

## A short first mark at finite frequency

Take \(n\theta\to c\), a positive Bessel node, and extract limiting ratios \(K_i/n\to h_i\). Write \(D_l(c;h_1,\ldots,h_l)\) for the edge coefficient of the subsequent \(l\) flags with a single decorated initial mask, normalized by \(u^l\). This is the inclusion–exclusion integral with first segment \(g'\), displayed for two flags in the [double-cut limit](../../phase-nine/schubert/one-small-double.md). Let \(Q_{0}, Q_G\) denote the mixed node quotients with the additional first height \(H\). Then
\[
 \frac{u^l Q_0}{H(H+1)/2}\longrightarrow D_l(c;h_1,\ldots,h_l),\qquad
 \frac{u^l Q_G}{\sum_{S\in G}m_S(H-\max S)_+}
                  \longrightarrow D_l(c;h_1,\ldots,h_l) .                \tag{1}
\]
Only present groups are included in the second limit. The original-mask multiplicities are \(m_1=1,m_2=2,m_{12}=1\). The combined second group sums the \(\{1\},\{2\}\) terms separately.

To check (1), fix \(j\) and expand only the subsequent \(l\) conditions by inclusion–exclusion. If the first actual subsequent cut is \(k\), the leading constrained segment is exactly
\[
                    F_{k,S}-F_{j,S}A_{k-j}.                             \tag{2}
\]
If there are no actual subsequent cuts, use \(k=n\). For the empty original mask the normalized no-cut value per \(j\) converges uniformly to 1 after division by \(j\). In fact \(A_j=1+o(1), V_j/j=1+o(1)\) whenever \(j\le H\), by the free reverse recurrence on \(Hu\to0,H/n\to0\). For \(k<n\) the quotient of (2) by \(ju\) converges uniformly to \(g'(k\theta)\). Telescope the \(j\) consecutive forward differences and use the modulus of continuity of \(g'\) at distances at most \(H\theta=o(1)\), together with \(|1-A_j|/(ju)=O(Hu+u)\). For a nonempty mask, \(F_{j,S}/u=o(1)\) uniformly and \(F_{k,S}/u=m_Sg'(k\theta)+o(1)\). Its normalized no-cut value tends uniformly to \(m_S\). At the other end \(uV_{k_l}/r=-g(c-k_l\theta)/g'(c)+o(1)\) at the last actual cut, with ordinary \(g\) on all intermediate segments. These are precisely the terms and signs of the subsequent decorated coefficient. For each \(j\), imposing \(k_1>j\) discards \(O_l(Hn^{l-1})\) possible marked tuples out of a grid of order \(n^l\). All rescaled integrands are uniformly bounded and the limiting flag boundaries have zero volume. The Riemann sums converge uniformly in \(j\), with the weights in (1), even when \(H\) is fixed.

## The other frequencies for arbitrary macroscopic subsequent flags

For every sequence as above with \(nu\to\infty\), the empty and all present decorated mixed quotients are eventually positive. Let \(N_j\) be the number of permissible completions of the first row \(j\). We have \(N_1\asymp_{a,l}n^l\) and \(N_j=N_1+O_l(Hn^{l-1})\) throughout, since changing the first row only discards completions whose smallest subsequent row is at most \(H\).

First let \(H=h\) be fixed and \(u\) bounded below. The term with no actual subsequent cuts equals \(N_1\) times the corresponding single-height quotient plus \(O_h(n^{l-1})\). With \(t\ge1\) actual subsequent cuts, the remaining \(l-t\) rows have \(O_l(n^{l-t})\) completions. The absolute sum of products over the actual cuts at each fixed \(j\) is \(O_{h,l}(\sqrt n)\) in the center \(r\le1/2\), and \(O_{h,l}(1)\) for \(r\ge1/2\). Indeed (2) is a fixed linear combination of at most three bounded shifts of the forward polynomials, with the same \((1+k)^{-3/2}\) envelope and \((1+k)^{-1/2}\) derivative envelope. If the first segment is the longest, reflect these fixed shifts before normalizing: the reverse state is bounded and its derivative is \(O_{h,l}(1+\sum i)\), summing the other lengths \(i\). Otherwise reflect a later longest segment. Parity removes the denominator \(r\) by differentiating the odd factor in the center. Summing the independent remaining lengths gives the asserted bounds exactly as in the [longest-segment estimate](many-flags.md). The extra terms are \(o(N_1)\). The normalized leading term tends to the strictly positive free single-height quotient for every present group by the [fixed-height lemma](full-second-boundary.md).

Take next \(H\to\infty\). For the empty mask and \(Hu\) bounded below by a positive constant, expand at *all* the marked rows. Its one-actual-cut sum is a positive combination of the strictly positive single prefixes \(S_j=\sum_{i\le j}A_iV_i/r\) by left-compression and Abel summation. The mass on \(S_H\) is at least \(\binom{\lfloor an\rfloor-H-1}{l}\): any completion of the selected row \(H\) by \(l\) rows strictly above \(H+1\) and at most \(an\) ceases to satisfy the first-height constraint when \(H\) is moved to \(H+1\). Cases containing both of these rows cancel in the mass difference. Also \(\liminf u^2 S_H>0\). For \(Hu\to\infty\) this follows from the orthonormal prefix estimate at \(H=o(n)\), and at \(Hu\to X>0\) the free prefix limit is \(G(X)>0\). All terms with two or more actual cuts cost \(O_l(n^{l-1}u^{-3})\) on \(r\ge1/2\), and \(O_l(n^{l-1}\sqrt n)\) in the center. These bounds follow by summing the corresponding \(t\)-cut estimates in [the macroscopic proof](many-flags.md) with completion counts \(O_l(n^{l+1-t})\). They are \(o(n^l/u^2)\).

For a nonempty mask with \(H\to\infty\), in the center the leading constant drifts after grouping have size \(\gg_{a,l}Hn^l\). The missing first rows for the different original masks cost \(O_l(n^l)\), and the grouped drift multipliers have a fixed positive lower bound. A single actual cut in the first position has absolute correction \(O_l(n^l\sqrt H)\). In a later position it has \(O_l(Hn^{l-1})\) completions and its absolute summed single-cut correction is \(O(\sqrt n)\) after reflection. Higher terms have cost \(O_l(n^{l-1}\sqrt n)\). These are all negligible. For \(r\ge1/2\) with \(Hu\to\infty\), the corresponding bound for all nonconstant terms together is \(O_l(n^l/u)=o(Hn^l)\), from the same longest-segment estimate.

It remains to control a short angular scale on \(r\ge1/2\). For a nonempty mask we need only \(Hu=O(1)\), with \(u\to0\) (bounded \(H\) at nonvanishing \(u\) was handled above). The base summands with no actual subsequent cuts are individually bounded below by a positive constant for large ranks. The raw reverse state has \(u|V_j|\le1+o(1)\) up to \(H=o(n)\). The three forward bounds for \(|F_{j,S}|/u\) are \(3/7+o(1),6/7+o(1),3/7+o(1)\), while the respective drifts tend to \(1,2,1\). For the empty mask now only \(Hu\to0\) remains. Its base term per first row is \(j(1+o(1))\), uniformly by the same short recurrence as in (1).

For \(t\ge1\) actual subsequent cuts use (2) before estimating. For each fixed first row \(j\), the absolute sum over the \(t\) cuts is \(O_l(ju^{-t})\) for the empty mask at \(Hu\to0\), and \(O_l(u^{-t})\) for the nonempty masks. To prove this, if a later segment of the \(t+1\) lengths is longest, its node-normalized reverse factor costs \(O_l(1/u)\). The other ordinary factors have half-line sum \(O(1/u)\). For an empty leading factor (2) the absolute sum is \(O(j)\), since
\[
 \sum_{k>j}|A_k-A_jA_{k-j}|\le
      j\sum_k|A_k-A_{k-1}|+|1-A_j|\sum_k|A_k|
         =O(j+j^2u)=O(j).
\]
Here the single difference has sum \(O(1)\) by \(A_k-A_{k-1}=D_{k,1}+(r-1)A_{k-1}\). For a nonempty leading factor the absolute sum is \(O(1)\), using \(\sum|F_{k,S}|=O(1)\) and \(|F_{j,S}|=O(u)\). If the leading segment is itself longest, put \(v=n-k\); the empty factor divided by \(A_{n-1}\) is \(V_v-A_jV_{v+j}\), of magnitude \(O_l(j+j^2u)=O_l(j)\). Indeed throughout \(v+j\le[1-1/(2(t+1))]n\) for large ranks the reverse increments are \(O_l(1)\). A longest leading mask instead has ratio \(O_l(1)\) by the reverse two-shift state, and its correction \(F_{j,S}V_{v+j}\) has the same bound. Summing all remaining ordinary lengths proves the claim. [Forward sums and reverse increments](../../phase-nine/schubert/one-small-double.md)

With the completion count \(O_l(n^{l-t})\), each such error relative to the corresponding positive base total is \(O_{a,l}((nu)^{-t})\). Thus the high-frequency conclusion holds in every case, including arbitrary finite positive limits of \(Hu\).

## Near-full specializations and one-dimensional formulas

Suppose first that all \(K_i/n\to1\). The coefficient on the right of (1) is then \([z^l]\mathcal D(z,c)/g'(c)>0\) at every Bessel node by the [complete marking moment theorem](many-flags.md). For subcollections omitting the first height, the existing near-full result gives the group signs. Subcollections retaining only the first height use the all-height single theorem. If the claimed simultaneous constants failed, take \(N_m=j,\ \epsilon_m=\eta_m=1/j\) and pass to a failing sequence and a fixed selected subcollection. A bounded frequency is covered by (1), and a divergent frequency by the preceding estimates. The usual endpoint, parity and node signs exhaust the degree, proving the first theorem.

For three long columns with both subsequent heights at least \(an\), extract \(K_1/n\to h_1, K_2/n\to h_2\) with \(a\le h_1\le h_2\le1\). Equation (1) gives \(E_1(ch_1,ch_2)>0\) by the [all-node, all-cutoff double theorem](double-large-height.md). For just one subsequent column it gives the strict decorated prefix \(L(ch_i)>0\). When the first flag is omitted the double whole-board theorem applies directly since \(K_2\ge an\to\infty\). The same compactness proof gives the three-flag assertion.

Finally, when an arbitrary first cutoff has a positive edge limit \(X\) and the subsequent \(m-1\) cutoffs have full limit \(c\), each remaining test has a one-dimensional expression. Use \(f=g\) for an empty original mask or \(f=g'\) after division by the original-mask multiplicity. The complete \(m\)-mark kernel is \(C_m(c;f)=[z^m]e^{cz}\sum_{h\ge0}(-z)^h(f*g^{*h})(c)\). Subtract tuples in which all marked points exceed \(X\). Writing \(T=c-X\), the normalized constrained coefficient (before division by \(g'(c)\)) is exactly
\[
 C_m(c;f)-\frac{T^m}{m!} f(c)
   -\sum_{h=1}^{m}\frac{(-1)^hT^{m-h}}{(m-h)!}
                  \int_X^c f(s)\,g^{*h}(c-s)\,ds .                    \tag{3}
\]
Indeed \(m-h\) unforced marks range freely over \((X,c)\) after summing their interleavings, and with \(h\) actual cuts the first is at \(s\), with remaining segment convolution \(g^{*h}(c-s)\). The explicit identity \(g^{*h}(t)=2^h h J_h(t)/t\) leaves only ordinary one-dimensional suffix integrals for every fixed \(m\).

**Many-column edge theorem.** Fix a positive Bessel node \(c\) and \(\delta>0\). For every sufficiently large integer \(m\), the two coefficients in (3), after node normalization, are strictly positive throughout
\[
                 (4+\delta)\,\frac{\log m}{m}\le X/c\le1 .
\]
For the empty mask \(4\) can be replaced by \(3\). These bounds are uniform over any bounded set of Bessel nodes, which is finite. The constants describe sufficient ranges.

To prove this, let \(\alpha=c^2/4\) and use the moments \(b_m\) of \(\phi(s)=g(c\sqrt s)\) in the [full case](many-flags.md). Since \(\phi(1)=0,\phi'(1)\ne0\), Taylor's formula integrated with the weight \(s^m(1-s)\) gives
\[
 b_m-b_{m+1}
 =\frac{2\alpha}{(m+1)(m+2)(m+3)}\big(1+O_c(m^{-1})\big).
\]
Indeed the linear term uses \(\int_0^1s^m(1-s)^2ds\), and the Taylor remainder is bounded by a constant times \(\int_0^1s^m(1-s)^3ds\). The complete empty coefficient divided by \(g'(c)\) is \(c^{m+1}(b_m-b_{m+1})/(2m!)\); the decorated one is one quarter of the next empty coefficient. Relative to \(c^m/m!\) their orders are therefore \(m^{-3}\) and \(m^{-4}\), respectively, with strictly positive leading constants at this fixed node.

The entire series for the omitted suffix is
\[
 e^{Tz} f(c)-z\int_X^c f(s)e^{(s-X)z}\mathcal G(z,c-s)\,ds ,
 \qquad T=c-X .
\]
Insert the full marking formula \(\mathcal G(z,r)=1-\frac14\int_0^r(r-v)e^{zv}g(\sqrt{rv})dv\), valid also at nonnodes \(r\). Since \(|f|,|g|\le1\), the absolute value of its coefficient of \(z^m\) is at most
\[
 \frac{T^m}{m!}
 +\frac1{(m-1)!}\int_0^T u^{m-1}du
 +\frac1{4(m-1)!}\int_0^T w^m(T-w)dw
 =\frac{T^m}{m!}\left(2+\frac{mT^2}{4(m+1)(m+2)}\right).
\]
For the double integral use \(u=s-X\) and \(w=u+v\), so \(0\le u\le w\le T\). Finally \((T/c)^m\le e^{-mX/c}\). The omitted coefficient divided by \(|g'(c)|\) is asymptotically smaller than the pertinent positive complete coefficient on the stated ranges.

## Every first cutoff at a fixed node when the column count grows

**Theorem.** For every positive Bessel node \(c\) there exists an integer \(M(c)\) such that, for every \(m\ge M(c)\) and every \(0<X\le c\), the two coefficients in (3), divided by \(g'(c)\), are strictly positive. The other \(m-1\) cutoffs have full limit \(c\). No lower restriction on \(X\), even one depending on \(m\), is required.

For a smooth leading segment \(h\) use the full coefficient \(C_k(T;h)\) above and set
\[
 B_h(d;T)=\int_0^{T-d}h(v)g(\sqrt{(T-v)(T-v-d)})dv,\quad
 A_h(d;T)=h'(T-d)+\tfrac14\partial_d[d B_h(d;T)].
\]
For \(k\ge1\),
\[
                k! C_k(T;h)=\int_0^T(T-d)^k A_h(d;T)\,dd.             \tag{4}
\]
Indeed, in the suffix series preceding this theorem take \(X=0,c=T,f=h\) and insert the full \(\mathcal G\) moment formula. Multiplication by \(k!\) gives \(T^kh(T)-k\int_0^T u^{k-1}h(u)du\) plus \(\tfrac14\int_0^T(T-u) B_h(T-u;T)\,d(u^k)\). Integrating by parts gives (4). The square root in these kernels has a smooth continuation in its squared argument via the entire Bessel series.

The full marking formula gives at every \(T>0\)
\[
 A_g(d;T)=-\tfrac14d\,g(\sqrt{T(T-d)}).
\]
At the actual node \(c\), \(4 C_k(c;g')=C_{k+1}(c;g)\) gives
\[
 A_{g'}(d;c)=-\tfrac1{16}\int_0^d v\,g(\sqrt{c(c-v)})dv,\qquad
 A_{g'}(d;c)/g'(c)=d^3/96+O_c(d^4).                                  \tag{5}
\]
The displayed densities yield every required moment by direct integration. A continuous density is uniquely determined by its moments of orders \(k\ge1\), since its product with \(T-d\) then has all polynomial moments. These formulas thus identify the same functions as (4).

Write \(Q_m(f,X)\) for the difference in (3) before node normalization and put \(T=c-X\). It equals \(C_m(c;f)-C_m(T;f(X+\cdot))\). Differentiating before expanding the marking series gives
\[
        \partial_X Q_m(f,X)=C_{m-1}(T;f(X+\cdot)-f(X)g).               \tag{6}
\]
For detail the suffix series is \(e^{Tz}[f(c)-z\int_X^c f(s)e^{-(c-s)z}\mathcal G(z,c-s)ds]\). Its derivative is minus \(z\) times itself plus \(z f(X)\mathcal G(z,T)\). This proves (6).

First take \(f=g\), and let \(h_X(v)=g(X+v)-g(X)g(v)\). At \(d=0\), the definition (4) and \(g*g=-4g'\) give the exact identity
\[
                   A_{h_X}(0;c-X)/g'(c)=S(X)/4,
 \qquad S(X)=-\int_0^X g(s)g(c-s)ds/g'(c).
\]
Thus its second \(X\)-derivative at \((X,d)=(0,0)\) is \(1/4\). The density vanishes identically in \(d\) at \(X=0\) since \(h_0=0\); its first \(X\)-derivative there is \(A_{g'}(d;c)\), by linearity and \(g'(0)=0\). By smoothness and (5), there exist \(b>0\) and \(0<\eta<d_0/8<c/16\) such that
\[
 A_{h_X}(d;c-X)/g'(c)\ge bX d^3+X^2/16
       \quad(0\le X\le\eta,\ 0\le d\le d_0).
\]
Here Taylor's formula in \(X\) uses the second derivative bound \(1/8\) on a sufficiently small rectangle. For \(d_0\le d\le c-X\) its absolute value is bounded by \(C_c X\), again by smoothness and \(h_0=0\). In (4) at order \(m-1\) the positive part on \([d_0/4,d_0/2]\) therefore exceeds a constant times \(X(T-d_0/2)^{m-1}\); the entire possible loss is at most a constant times \(X(T-d_0)^{m-1}\). The ratio \((T-d_0)/(T-d_0/2)\) is uniformly below one for \(c-\eta\le T\le c\). This proves \(\partial_X Q_m(g,X)/g'(c)>0\) throughout \(0<X\le\eta\) when \(m\) is large. At \(X=0\) the coefficient is zero, giving the desired sign.

For \(f=g'\), define \(K(s,d)=g(\sqrt{(c-s)(c-s-d)})\). The shift in (4) gives
\[
 A_{f(X+\cdot)}(d;T)= A_f(d;c)
                  -\tfrac14\int_0^X f(s)\partial_d[d K(s,d)]ds .
\]
Inserting this identity in the full-minus-suffix difference, then integrating the last term by parts in \(d\), yields
\[
 \begin{aligned}
 m! Q_m(f,X)={}&\int_0^c[(c-d)^m-(T-d)_+^m]A_f(d;c)\,dd\\
 &+\tfrac m4\int_0^T(T-d)^{m-1}d\int_0^X f(s)K(s,d)\,ds\,dd .
 \end{aligned}                                                        \tag{7}
\]
After decreasing \(d_0,\eta\) if needed, \(f(s)\le0\) for \(0\le s\le\eta\) and \(K(s,d)/g'(c)\le0\) for \(s\le\eta,d\le d_0\): the argument lies just to the left of the simple zero \(c\). Both terms in (7) divided by \(g'(c)\) are nonnegative on this interval by (5). On \([d_0/4,d_0/2]\) the first term contributes at least a positive constant times \(mX(c-\eta-d_0/2)^{m-1}\), using the mean-value bound on the difference of powers. The total absolute cost for \(d\ge d_0\) in both terms is at most a constant times \(mX(c-d_0)^{m-1}\), because \((c-d)^m-(T-d)_+^m\le mX(c-d)^{m-1}\) and the undisplayed factors are bounded on their compact domains. Since \(\eta<d_0/8\), the positive contribution dominates uniformly for \(0<X\le\eta\).

On \(\eta\le X\le c\), the preceding exponential suffix bound proves both signs for all sufficiently large \(m\). This completes the all-cutoff statement at the fixed node. The exceptional column counts for a given node have not been localized explicitly. Positivity for every pair \((m,c)\) at intermediate cutoffs, and uniform control as \(m,c\) grow together, remain open.
