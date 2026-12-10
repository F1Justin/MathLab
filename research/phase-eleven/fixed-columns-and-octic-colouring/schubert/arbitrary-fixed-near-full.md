# Strict adjacent interlacing for any fixed number of near-full Schubert columns

**Theorem.** For each positive integer \(D\) there are \(\eta_D>0\) and \(N_D\) with the following property. At rank \(n\ge N_D\), take at most \(D\) Ferrers columns, each of height between \((1-\eta_D)n\) and \(n-1\). Give every nonempty selected-column set an arbitrary finite nonnegative weight, shared by its placements and by both ranks, and give the empty set weight one. For every admissible last-row extension the adjacent \(Z\)-polynomials have simple negative roots and strictly interlace. Their row difference divided by \(t\), namely \([Z_{n+1}(t)-(1+t)Z_n(t)]/t\), strictly interlaces \(Z_n\).

The rank and height constants can depend on \(D\). The height interval allows independently varying deficits proportional to the rank. The proof uses one sign inequality for all selected-column counts and all positive scaled angles. [Original row-extension question](https://www.symmetricfunctions.com/schubertMatroidZ.htm)

## A single Bessel functional for all selection counts

Write \(g(T)=2J_1(T)/T\), \(v=T^2/4\), and \(\mathcal D=T\partial_T\). The [near-full reduction](../../three-columns-and-moment-mesh/schubert/three-near-full-rows.md#full-height-masks-and-their-limits) gives the limiting old value and adjacent difference as convex combinations of
\[
 (F_0,Y_0)=(g,\mathcal Dg),\qquad
 F_k=-v\int_0^1 s^k(1-s)g(T\sqrt s)\,ds,
 \qquad Y_k=kF_k+\mathcal DF_k\quad(k\ge1).
\]

**Proposition.** For every integer \(k\ge1\) and every \(T>0\),
\[
             (\mathcal Dg)(T) F_k(T)- g(T)Y_k(T)>0 .                    \tag{1}
\]
This gives a common linear functional on all nonempty groups. The empty vector lies on the kernel of the functional and is itself nonzero.

## Positive spectral coefficients of the unweighted quotient

Set \(\phi_v(s)=g(2\sqrt{vs})\), \(h_k(s)=s^{k-1}(1-s)\) and give \((0,1)\) the measure \(s\,ds\). The differential expression \(A u=-s^{-1}(s^2 u')'\) obeys \(A\phi_v=v\phi_v\). With the regular condition at zero and Dirichlet condition at one, \(A\) is the radial Dirichlet Laplacian on the four-dimensional ball divided by four, under \(s=r^2\). Its eigenfunctions \(\phi_{a_j}\) give a complete orthogonal basis, where \(2\sqrt{a_j}\) are the successive positive zeros of \(J_1\). Each \(a_j\) is simple in this radial space. [Bessel zeros](https://dlmf.nist.gov/10.21.i)

Let \(m_j=\phi_{a_j}'(1)\ne0\), where the prime denotes the \(s\)-derivative. Differentiating the eigen-equation in \(v\) and applying Green's identity at \(v=a_j\) gives
\[
 \|\phi_{a_j}\|^2=m_j\,\partial_v\phi_v(1)|_{v=a_j}=m_j^2/a_j.
\]
For \(v\ne a_j\), let \(u_v=\phi_v/\phi_v(1)\). The same identity gives \((v-a_j)\langle u_v,\phi_{a_j}\rangle=m_j\). From the [strict moment theorem at every Bessel node](../../../phase-ten/schubert/many-flags.md#strict-moment-inequalities-at-every-bessel-node),
\[
 d_{k,j}=-\frac{a_j}{m_j}\langle h_k,\phi_{a_j}\rangle>0.
\]
Indeed \(d_{k,j}=b_k-b_{k+1}\) in its notation. Thus expanding the scalar product \(\langle h_k,u_v\rangle\) in the radial basis gives
\[
 
 R_k(T):=\frac{F_k(T)}{g(T)}=-v\sum_{j\ge1}\frac{d_{k,j}}{a_j-v}.       \tag{2}
\]
At \(v=0\) the scalar product gives \(\sum_j d_{k,j}/a_j=\langle h_k,1\rangle=1/[(k+1)(k+2)]\), so the series and its derivative converge uniformly on compact subsets away from the poles. In particular \(\mathcal D R_k=-2v\sum_j a_j d_{k,j}/(a_j-v)^2<0\). Before the first pole \(R_k<0\). In every gap between two poles it decreases from \(+\infty\) to \(-\infty\) and has exactly one simple zero. At the pole itself the defining integral gives \(F_k(2\sqrt{a_j})=m_j d_{k,j}\) and \(\mathcal Dg=2m_j\), proving (1) there.

## The factor \(T^k\) preserves strict decrease

Put \(q=T^k R_k\) on any interval without poles. If \(R_k\le0\), then \(\mathcal Dq<0\) by (2). On the positive part of a gap, \(\mathcal Dq<0\) both near the left pole and near the unique zero of \(R_k\). We show that it stays negative between them.

The series for the defining integral has coefficient \((-1)^j/[j!(j-1)!(j+k)(j+k+1)]\) at \(v^j\) for \(j\ge1\), and zero constant term. Consequently
\[
 (\mathcal D+k)(\mathcal D+k+2)(T^k F_k)=-T^{k+2}g.
\]
Set \(r=-\mathcal Dg/g\). The Bessel equation gives \(\mathcal Dr=T^2-2r+r^2\). Dividing the last differential identity by \(g\) gives
\[
 \mathcal D^2 q+(2k+2-2r)\mathcal Dq=T^{k+2}(\sigma q-1),
 \qquad \sigma=\frac{T^2+2kr-k(k+2)}{T^{k+2}} .                        \tag{3}
\]
Its coefficient is monotone because
\[
 \mathcal D\sigma=\frac{k}{T^{k+2}}
       \left[T^2+2\left(r-\frac{k+4}{2}\right)^2+\frac{k^2}{2}-4\right]>0\quad(T>2).
\]
Every positive part of a gap lies above \(2\), since the series gives \(g(T)\ge 1-T^2/8>0\) for \(0\le T\le2\).

If \(\mathcal Dq\) were positive inside such a part, a component of the set where it is positive would have two interior endpoints. By (3) at its left endpoint \(\sigma q\ge1\), and at its right endpoint \(\sigma q\le1\). Both \(q\) and \(\sigma\) increase between these endpoints, with \(q>0\) and \(\sigma>0\) there, a contradiction. Therefore \(\mathcal Dq\le0\). At an interior zero of \(\mathcal Dq\), its local maximum would give \(\mathcal D^2q=0\) and \(\mathcal D^3q\le0\), while differentiating (3) yields \(\mathcal D^3q=T^{k+2}(\mathcal D\sigma)q>0\). We conclude that \(\mathcal Dq<0\). The relation \(\mathcal Dq=T^k(gY_k-(\mathcal Dg)F_k)/g^2\) proves (1) away from the poles as well.

**Corollary.** For a finite nonnegative mixture \(P(T)=c_0g(T)+\sum_{k\ge1} c_k T^k F_k(T)\) with at least one nonzero \(c_k\) for \(k\ge1\), there is exactly one simple positive zero in each gap between successive positive zeros of \(g\). There is exactly one simple positive zero before the first such pole if \(c_0>0\), and none there if \(c_0=0\). No pole is a zero of \(P\).

Indeed divide by \(g\) and use strict decrease and the one-sided divergences on every gap. At the left endpoint zero, the quotient tends to \(c_0\) and all its nonconstant terms are negative sufficiently close to zero. The matching signs at poles prove the final assertion.

## From the limiting vectors to adjacent polynomials

At every positive \(T\), (1) excludes the origin from the convex hull of all the limiting vectors for any finite \(D\). The [angular localization for bounded column count and positive height ratios](../../angular-localization/schubert/mixed-extreme-interlacing.md#comparing-paths-away-from-the-bounded-angular-scale) bounds \(n\sin\theta\) at every possible common root. The [all-mask endpoint comparison](../../endpoint-comparison/schubert/endpoint-and-proportional-interlacing.md) excludes \(n\theta\to0\). These comparisons also hold when the last row adds placements. Parity allows \(x\ge0\), and the even row is nonzero at \(x=0\), where all contributing paths have the same sign and the empty placement contributes.

If the constants in the theorem did not exist, one could take ranks tending to infinity and all height ratios tending to one along a sequence of common roots. Indeed, along a ray of nonempty weights the zero-weight Jacobi rows have simple strict interlacing. At the first failure the adjacent rows still interlace weakly, so they share a root. The leading coefficients stay positive and the endpoint values stay fixed. Angular localization and normalization by the weighted full-placement counts then give a subsequential limit with \(T>0\) and a convex combination equal to the origin, contradicting (1). This establishes the adjacent interlacing. Changing back to the negative \(t\)-axis preserves it. At the old roots the row difference divided by \(t\) takes the alternating values \(Z_{n+1}(t)/t\); the degree bound \(n-1\) follows from the identical leading and constant coefficients one. This gives its strict interlacing with the old row.
