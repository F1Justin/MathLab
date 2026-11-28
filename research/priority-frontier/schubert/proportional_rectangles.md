# Real zeros for proportional Schubert rectangles

For every \(\epsilon>0\) there exists \(N_\epsilon\) such that, for every \(n\ge N_\epsilon\), **every** height \(1\le h<n\) and width \(w\ge\epsilon h\), the rectangular Schubert board has \(n\) simple, strictly negative \(Z\)-zeros. If \(h\to\infty\), the normalized Jacobi polynomial \(A_{n-1}=P_{n-1}^{(1,1)}/n\) eventually strictly interlaces its transformed polynomial. The theorem uses unit rook weights. Neither the width-to-height ratio nor the length \(n-h-1\) of the unconstrained tail needs to be large. The [wide-board theorem](wide_ferrers_prefix.md) allows arbitrary upper boundaries when the width-to-height ratio exceeds a sufficiently large absolute constant. The [fixed-rectangle theorem](rook_jacobi.md#rectangles-of-arbitrary-height-and-width) is used when both dimensions stay bounded.

Use the [Motzkin–rook model](https://www.symmetricfunctions.com/schubertMatroidZ.htm) and the notation of the wide-board theorem. It suffices to check signs at all nodes \(x=\cos\phi\) of \(A_{n-1}\), with \(0\le\phi\le\pi/2\) by parity. Write \(u=\sin\phi,\ y=-u^2/4,\ N=n-2,\ k=n-h-1\) and \(F_*=F_{n,[h]}\). At these nodes
\[
  |A_N|\asymp u D_n,\quad D_m=(1+mu)^{-3/2},\quad
  |F_*|\gg |A_N|\min(1,(k+1)^2u^2),\quad F_*/A_N<0.             \tag{1}
\]
All these estimates, including uniformity in \(k,\phi\), follow from the companion theorem. For bounded \(h\), pass to a fixed height: widths tending to infinity are covered by the wide-board theorem, and bounded widths by the fixed-rectangle theorem. We can therefore assume \(h\to\infty\). First take \(k\to\infty\), before treating bounded \(k\) in the final section. By the wide-board theorem we can take \(w/h\) in a compact subset of \((0,\infty)\) and \(q=h/(h+w)\to q_*\in(0,1)\), with \(q\le q_0<1\).

For a particular set of \(s\) rows, the fraction \(p_s\) of all placements avoiding all of them is
\[
 p_s=\frac{\binom{h+w-s}{h-s}}{\binom{h+w}{h}}
     =\frac{(h)_s^\downarrow}{(h+w)_s^\downarrow}\le q^s .
\]
Indeed for \(d\) available rows there are \(\sum_j\binom dj\binom wj=\binom{d+w}d\) placements. In particular \(p_s\to q_*^s\) at each fixed \(s\). Denote by \(L_R\) the exact return sum for the set of returns \(R\subseteq[h]\) through the end of the rectangle. The transformed polynomial divided by the number of placements equals \(\sum_Rp_{|R|}L_R\).

## Approaching the angular endpoints

Assume \(u\to0\). We claim that for each fixed \(s\) the sum of \(L_R/F_*\) over \(|R|=s\) tends to one, and that this sum with absolute values is bounded by
\[
          C(s+1)^4(1+C u)^s .                                    \tag{2}
\]
The constants are absolute; increasing the polynomial power or \(C\) has no effect below. Consequently dominated convergence gives the positive limit \(\sum_Rp_{|R|}L_R/F_*\to1/(1-q_*)\).

Here are details of the refinement of the [return decomposition](wide_ferrers_prefix.md#absolute-return-sums) needed when \(q_*\) is arbitrarily close to one. Among \(s\) gaps choose \(r\) nonunit, in \(\binom sr\) ways. If \(s\ge N/8\), the trivial bound \((1+Cu)^s/|F_*|\ll(s+1)^3(1+Cu)^s\) suffices. Otherwise \(s<N/8\). For each choice with \(r\ge1\) and last return before \(h\), its absolute sum divided by \(|F_*|\) is at most
\[
     C^{r+1}u^{r+1}\min(k+1,1/u)/\min(1,(k+1)^2u^2).
\]
Indeed the \(r\) nonunit first-return factors contribute \(O(u^2D_b)\) at each length \(b\), the unit factors cost at most one, and summation over the fixed total including the suffix uses \((D^{*(r+1)})_{n-s+r}\le(C/u)^r D_{n-s+r}\). Here \(D_{n-s+r}\ll D_n\). The suffix contributes \(O(u^2\min(k+1,1/u)D_m)\) at length \(m\). The displayed bound is at most \(C^{r+1}u^{r-1}\) times \(u\) if \((k+1)u\ge1\), or \(1/(k+1)\) if \((k+1)u<1\). It tends to zero for fixed \(r\) since \(k\to\infty\).

For last return exactly at \(h\) and \(r\ge2\), the gaps have fixed sum, with \(r-1\) free lengths. Their bound divided by \(|F_*|\) is \(C^{r+1}u^r/\min(1,(k+1)^2u^2)\), which is at most \(C^{r+1}u^{r-2}\) and tends to zero for each fixed \(r\). If \(r=1\), the single nonunit length is prescribed. For \((k+1)u\ge1/16\) the normalized bound is \(O(u)\). Otherwise the nonunit factor is \(y A_{N-k-s}\), and \(|A_{N-k-s}/A_N|\ll k+s+1\) since \(k+s\le N/2\). Its normalized bound is \(O((k+s+1)/(k+1)^2)\), which tends to zero for fixed \(s\). The factors with \(r\ge1\) now satisfy (2) after summing: \(\binom sr\le s\binom{s-1}{r-1}\) for \(r\ge1\), and \(\binom sr\le s^2\binom{s-2}{r-2}\) for \(r\ge2\).

The all-unit choice ends at \(s\). Its relative modulus is \(O(s+1)\): for \(s<h,\ (k+1)u\ge1/16\) use \(O(uD_{n-s})\) for the suffix, and for \((k+1)u<1/16\) use the backward bound \(|A_{N-s-i}/A_N|\ll i+s+1\) at \(i\le k\). If \(s=h<N/8\), use \(|A_{n-h}/A_N|\ll h+1\) as in the companion theorem. For fixed \(s\), eventually \(s<h\). When \((k+1)u\to0\), we have \(k=o(N)\), \(A_i=1+o(1)\) and \(A_{N-i-s}/A_N=(1+o(1))(i+s+1)\) uniformly for \(i\le k\), by the rotation estimate of the companion proof. Thus \(F_{n-s,[h-s]}/F_*\to1\), since \(k\to\infty\). When \((k+1)u\) is bounded below, use
\[
 |A_{m-1}-A_m|\ll uD_m\qquad(m\ge1,\ \phi\le\pi/2).
\]
For \(mu\le2\) this follows from the integral representation. For \(mu>2\), the increasing Jacobi energy gives \(|(\partial_\phi A_m)|\le C(m+1/u)D_m\) after differentiating \(Y=u^{3/2}A_m\). The derivative identity \(A_{m-1}-xA_m=-(u/m)\partial_\phi A_m\) proves the estimate. For fixed \(s\), summing the difference of the two suffix convolutions therefore costs \(O_s(u^3(D*D)_N)=O_s(u^2D_n)\), which is \(o(|F_*|)\). The initial unit steps have weight \(x^s\to1\). This finishes (2) and the endpoint limit.

## Interior angles

Pass to \(\phi\to\phi_*>0\), and put \(\omega=e^{\mathrm i\phi_*}\). Define a polynomial in the boundary weight \(z\),
\[
 E_{n,h}(z)=\sum_{R\subseteq[h]}z^{|R|}L_R
     =\sum_{l=0}^h G_l(z)F_{n-l,[h-l]},\qquad F_{n-h,[0]}=A_{n-h}.
\]
With \(f\) the generating function of one first return and \(G_l\) summing complete returns,
\[
 f(v)=\frac{1+xv-\sqrt{1-2xv+v^2}}2,\qquad
 \sum_{l\ge0}G_l(z)v^l=(1-zf(v))^{-1}.                           \tag{3}
\]
The first-return symbol is Schur: \(|f(v)|\le1\) for \(|v|<1\). Indeed let \(T=xI+\mathrm i u(S+S^*)/2\), \(P=I-e_0 e_0^*\), and \(b=PT(e_0+vb)\), which has a unique solution by contraction. Then \(T(e_0+vb)=(f(v)/v)e_0+b\), by first return. Squared norms give \(|f(v)/v|\le1\).

For \(\phi\) in a compact subinterval of \((0,\pi)\) and \(|z|\le q_1<1\),
\[
 |G_l(z)|\le C_{q_1}(l+1)^{-3/2},                                 \tag{4}
\]
where the constant also depends on the angular subinterval. To prove (4), on the unit circle (3) has just two possible square-root singularities, separated because \(\sin\phi\) is bounded below. The Schur bound keeps \(|1-zf|\ge1-q_1\). Writing \(\delta\) for circular distance to the nearer singularity, the first and second angular derivatives of \((1-zf)^{-1}\) are bounded respectively by \(C\delta^{-1/2}\) and \(C\delta^{-3/2}\) from (3). Integrate the Fourier coefficient by parts once. On arcs within \(1/l\) of either singularity the derivative integral costs \(O(l^{-1/2})\); on the other arcs a further integration by parts gives the same bound, including boundary terms. This proves (4).

For fixed \(l\) we have
\[
 \frac{F_{n-l,[h-l]}}{A_N}\longrightarrow -\tfrac12\cos(l\phi_*) .
\]
In the suffix sum \(y\sum_{i=0}^k A_i A_{N-l-i}/A_N\), each fixed ratio \(A_{N-l-i}/A_N\to\sin((l+i+1)\phi_*)/\sin\phi_*\) by the backward rotation recurrence. Contributions for \(i>M,\ i\le N/2\) cost \(O_l(M^{-1/2})\) by (1) and Jacobi decay. For \(i>N/2\), use \(|A_i/A_N|=O(1)\) and sum \(|A_{N-l-i}|\), costing \(O_l(h^{-1/2})\). Here \(k,h\to\infty\). The generating function \(\sum A_i v^i=1/(1-f(v))\) at \(v=\omega\) equals \(2\mathrm i/(\omega\sin\phi_*)\). Taking the imaginary part of the resulting geometric phase gives the displayed limit.

Uniformly near the fixed real \(q_*\), the normalized \(E_{n,h}(z)/A_N\) now tends to
\[
 -\frac14\left\{\frac1{1-zf_*(\omega)}+
                   \frac1{1-zf_*(\bar\omega)}\right\},             \tag{5}
\]
where \(f_*\) uses \(x=\cos\phi_*\). Indeed \(|F_{n-l,[h-l]}|\ll D_{n-l}\) throughout, including the last term \(l=h\). For \(M<l\le n/2\), (4) costs \(O(M^{-1/2})\) after dividing by \(|A_N|\); for \(l>n/2\) it costs \(O((n-h)^{-1/2})\) by summing \(D_{n-l}\). The same argument bounds the normalized polynomials on a fixed complex disk about \(q_*\), hence bounds their derivatives on a smaller disk by Cauchy's formula. At real \(q_*\), (5) is strictly negative because \(\Re(1-q_*f_*(\omega))^{-1}>0\).

It remains to extract the actual rectangular weights from this auxiliary parameter. With \(a=h/w\),
\[
 \sum_Rp_{|R|}L_R=
 \frac{[v^h](1+v)^{h+w}E_{n,h}(v/(1+v))}{\binom{h+w}{h}} .        \tag{6}
\]
Extract the coefficient on \(v=a e^{\mathrm i\theta}\). The normalization \(\binom{h+w}{h}a^h/(1+a)^{h+w}\asymp h^{-1/2}\) follows by Stirling uniformly for our compact aspect ratios. On \(|\theta|\le\eta\) with small fixed \(\eta\), the normalized \(E/A_N\) differs from its value at \(q=a/(1+a)\) by \(O(|\theta|)\), by the derivative bound above. The absolute kernel is bounded by \(\exp(-c h\theta^2)\) there. The resulting normalized integral error is \(O(h^{-1/2})\).

For \(|\theta|\ge\eta\), use \(|G_l(z)|\le\max(1,|z|)^l\). This follows from the return-weighted zero-to-zero matrix element of \((T(P+z e_0e_0^*))^l\). In the suffix bound \(D_{n-l}/|A_N|\ll(n/(n-h))^{3/2}\ll(h+1)^{3/2}\). Therefore \(|E_{n,h}(z)/A_N|\ll(h+1)^{5/2}\max(1,|z|)^h\). After multiplication by the normalized circle kernel, its exponential factor is bounded by
\[
 \left|\frac{1+v}{1+a}\right|^w
 \left(\frac{\max(|1+v|,a)}{1+a}\right)^h\le e^{-c_\eta h}.
\]
At \(v=-1\) the cleared expression is a polynomial and the bound holds by continuity. The other arcs are exponentially negligible, as is the corresponding constant-\(E(q)\) tail. Equation (6) therefore has the same normalized signed limit (5) at the real \(z=q_*\). Both angular regimes give the sign of \(A_n=-b_n A_N\). The fixed endpoint values \(1,(-1)^n\) at \(x=1,-1\), together with these \(n-1\) signs, give \(n\) distinct roots in \((-1,1)\) and hence \(n\) simple negative \(Z\)-roots. This proves the assertion when the tail also tends to infinity.

## A bounded or empty tail

Take a fixed \(k=n-h-1\ge0\), again \(h\to\infty\). At nodes with \(u\to0\) bound (2) is unchanged, since its proof used \(k\to\infty\) only to dismiss fixed nonunit terms in the limit. For fixed \(s\), the actual limit is
\[
 \frac{\sum_{|R|=s}L_R}{F_*}\ \longrightarrow\
 \frac{(k+s+1)(k+s+2)}{(k+1)(k+2)}>0 .                           \tag{7}
\]
To see this put \(C_0=(k+1)(k+2)/2\). For any fixed \(j\), \(A_j\to1\), \(A_{N-j}/A_N\to j+1\). Thus \(F_*\sim yA_N C_0\). Measure the contributions in units of \(yA_N\). The all-unit initial returns supply \(C_0+s(k+1)\). A single nonunit gap ending before \(h\), in a specified one of the \(s\) positions, supplies \(-(k+1)+o(1)\). Indeed, putting \(e=s-1\), its contribution equals
\[
 x^e y^2\sum_{i=0}^k A_i
       \sum_{b=2}^{h-e-1} A_{b-2}A_{N-e-b-i}.
\]
Extending the inner sum to the full convolution of index \(m=N-e-i-2\) adds at most \(k\) terms, each \(O_{k,s}(|A_N|)\). The first-return identity gives \(y\sum_{j=0}^{m}A_j A_{m-j}=A_{m+2}-xA_{m+1}\sim -A_N\). The single nonunit gap ending exactly at \(h\) supplies \(k+s+1+o(1)\) for each of the \(s\) choices of its position. Its long Jacobi factor is \(A_{N-k-s}\). Two nonunit gaps ending at \(h\), in fixed positions, supply \(-1+o(1)\): their convolution index is \(h-(s-2)-4\), giving the same full-convolution identity times \(x^{s-2}yA_{n-h}\). All other nonunit terms are \(o(|F_*|)\) by the powers of \(u\) in (2)'s proof. Summing the four contributions gives \(C_0+s(k+s+1)-\binom s2=(k+s+1)(k+s+2)/2\), proving (7). Dominated convergence with (2) gives a strictly positive actual ratio to \(F_*\).

For \(u\) bounded away from zero let \(A(v)=\sum_j A_jv^j=1/(1-f(v))\), \(P_k(v)=\sum_{j=0}^k A_jv^j\). There is an exact fixed-tail resolvent formula
\[
 E_{n,h}(z)=[v^n]\frac{A(v)-P_k(v)}{z+(1-z)A(v)} .                \tag{8}
\]
Indeed set \(D_z=P+z e_0e_0^*\), and sum the exact matrix element \(\langle e_0,(T D_z)^h T^{k+1}e_0\rangle\) over \(h\) with variable \(v\). The resolvent identity gives
\(\langle e_0|(1-vT D_z)^{-1}=\langle e_0|(1-vT)^{-1}/[1+(1-z)(A(v)-1)]\). The remaining matrix element is \(v^{-k-1}(A-P_k)\), proving (8).

At each of the two separated square-root points \(\xi=e^{\pm\mathrm i\phi}\), the leading singular coefficient in (8) equals that of \(A\) times
\[
     C_{k,z}(\xi)=\frac{z+(1-z)P_k(\xi)}
                          {(z+(1-z)A(\xi))^2}.
\]
This follows by differentiating its rational expression in \(A\). On a compact bulk arc and \(|z|\le q_1<1\) the denominators are nonzero by (3). The two conjugate square-root contributions give the coefficient up to \(o(n^{-3/2})\), uniformly on these compact sets. Explicitly subtract the two local leading multiples of \((1-v/\xi)^{1/2}\); the remaining boundary function has an integrable second angular derivative because its nonanalytic part is \(O((1-v/\xi)^{3/2})\) with a convergent Puiseux expansion. Two integrations by parts give \(O(n^{-2})\) uniformly. The binomial coefficient of each subtracted term is \(\xi^{-n}(-1/(2\sqrt\pi)+o(1))n^{-3/2}\).

At real \(z=q\) the two coefficient contributions are conjugate. At a node, the one from \(\xi=e^{\mathrm i\phi}\), normalized by \(A_n\), tends to \((1+\mathrm i\cot\phi_*)/2\). Indeed the real part of the doubled normalized contribution tends to one by the coefficient of \(A_n\), while its product with \(\xi\) has vanishing real part in the limit by \(A_{n-1}=0\); division by \(|A_n|\asymp n^{-3/2}\) is safe. Thus \(E_{n,h}(q)/A_n\to\Re[A(\omega)C_{k,q_*}(\omega)]/2\). The same expansion uniformly bounds \(E_{n,h}(z)/A_n\) on a complex neighborhood of \(q_*\); its derivative is bounded on a smaller one. The coefficient averaging (6), including its far arcs, therefore applies without change.

Finally \(P_k(\omega)/A(\omega)=1-D\), where \(D=\mathbb E[(1-V+V\omega^2)^{k+1}/V]/4\) and \(V\sim{\rm Beta}(3/2,3/2)\). This follows by summing \(\omega^j A_j=\mathbb E(1-V+V\omega^2)^j\); since \(\mathbb E(1/V)=4\), \(|D|\le1\). Set \(C=A(\omega)/(q_*+(1-q_*)A(\omega))\). The twice-normalized signed limit becomes
\[
 \Re\big[C-(1-q_*)C^2 D\big]
 \ \ge |C|^2\{\Re(1/C)-(1-q_*)\}
 = |C|^2 q_*\,\sin^2(\phi_*)/2>0 .
\]
Here \(1/A(\omega)=(1-\omega^2)/4\). This proves the common-interlacer signs also for any fixed tail length, including zero. Every counterexample sequence would have one of the subsequences just excluded, which yields the uniform onset.

## Thin rectangles and a uniform law across every width

Uniformly over **all** rectangular Schubert boards, \(n-o(n)\) of their zeros are simple and strictly negative. More precisely for any fixed \(0\le a<b\le\pi\), the count of such roots with \(a<2\arctan\sqrt{-t}<b\) is \(n(b-a)/\pi+o(n)\). Thus the transformed zeros have the limiting arcsine distribution, without any restriction on either dimension. If \(w/h\to0\), each individual bulk zero is simple and its angle differs from the corresponding actual Jacobi zero by \(O_K(w/(hn))\), locally in every compact angular interval \(K\subset(0,\pi)\). Here “corresponding” means the unique root in its Jacobi neighborhood of angular radius \(c_K/n\); the endpoint ranks need not be included in that correspondence.

For \(\phi\) in a compact bulk arc the first-return symbol in fact satisfies \(\sup_{|v|\le1}|f(v)|\le1-c_K\). At the two branch points \(v=e^{\pm\mathrm i\phi}\) the formula \(f(v)=(1+xv)/2\) gives strictness. Elsewhere on the unit circle, \(I-v PTP\) is invertible on the positive heights: the spectrum of \(PTP\) there is the vertical line segment \(x+\mathrm i u[-1,1]\) and the only possible intersections with the unit circle are its endpoints. Use the Schur proof above at the boundary value \(v\). The contraction \(T\) strictly decreases the norm of each individual nonzero vector, since equality would require \(S+S^*\) to have an eigenvector with eigenvalue \(2\) or \(-2\); the endpoint recurrences have no nonzero square-summable solution. Thus \(|f(v)|<1\). Continuity and compactness give the uniform margin.

As a result (4) holds on a fixed disk \(|z-1|\le c'_K\). There one also has \(|\partial_\phi G_l(z)|\ll_K(1+l)^{-1/2}\): the angular Fourier function's \(\phi\)-derivative has singularity \(O(\delta^{-1/2})\) and first angular derivative \(O(\delta^{-3/2})\) by (3). Splitting at distance \(1/l\) and integrating by parts once on its complement proves the estimate. Differentiation of the real Fourier coefficient is justified by translation of each local square-root singularity, whose derivative is locally integrable. The same bounds follow by directly differentiating its binomial expansion at each branch point.

On the compact arc, Jacobi decay and the Jacobi energy estimate give \(|A_m|\ll D_m,\ |\partial_\phi A_m|\ll (m+1)D_m\). Thus every suffix factor in the return formula for \(E_{n,h}\) is \(O(D_{n-l})\) with angular derivative \(O((n-l+1)D_{n-l})\), by its prefix convolution, also for \(l=h\). Summing those bounds against the just-established estimates on \(G_l\) gives \(|E|\ll D_n\), \(|\partial_\phi E|\ll(n+1)D_n\) for every \(h,n\). Cauchy's formula in \(z\) and \(E(1)=A_n\) consequently give on a smaller disk
\[
 |E_{n,h}(z)-A_n|+n^{-1}|\partial_\phi(E_{n,h}(z)-A_n)|
       \ll_K |z-1|n^{-3/2}.
\]
When \(w/h\to0\), the whole extraction circle in (6) has \(|v|=h/w\), hence \(|v/(1+v)-1|\le1/(h/w-1)\). The absolute integral of the circle kernel after normalization is \(O(1)\), even for bounded \(w\). Indeed its modulus relative to the positive saddle on the circle is \(\le e^{-c hw\theta^2/(h+w)}\) on \([-\pi,\pi]\), while the normalized central binomial coefficient is \(\asymp[hw/(h+w)]^{-1/2}\) by Stirling for \(h,w\ge1\). The displayed estimate therefore holds for the actual placement-normalized polynomial, with \(|z-1|\) on the right replaced by \(w/h\).

By the [interior Darboux asymptotics](https://dlmf.nist.gov/18.15#i), the angular Jacobi derivative has constant sign and magnitude \(\gg_K n^{-1/2}\) within a sufficiently small fixed multiple of \(1/n\) of each of its bulk zeros; outside these neighborhoods \(|A_n|\gg_K n^{-3/2}\). One may apply the same Darboux formula to the Jacobi derivative using its shifted parameters. The perturbation bound gives a unique simple root per neighborhood for every sufficiently small \(w/h\), within \(O_K(w/(hn))\) of its center, and excludes any intervening roots there. For \(w/h\) bounded below and \(h\to\infty\), the common-interlacer theorem already gives the same limiting count by the Jacobi zero density. For bounded \(h\) the [bounded-rook-number theorem](bounded_rook_density.md) gives it. Taking intervals compactly inside \((0,\pi)\), and then using the degree to bound the mass of the two discarded endpoint neighborhoods, proves the claimed uniform count by subsequences.
