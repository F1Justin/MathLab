# Exact saturation of the marked Jacobi prefixes

Write \(r=\cos\theta>0,\ u=\sin\theta>0,\ z=e^{i\theta}\). For the original masks \(S=\{1\},\{2\},\{1,2\}\), the nonconstant correction to a free single-column prefix converges, at every fixed angle, to
\[
 \lim_{D\to\infty} C^*_{S,D}
   =0,\quad \frac32,\quad \frac12,
 \qquad
 C^*_{S,D}=\sum_{\max S<j\le D}D_{j,S}\frac{\sin(j\theta)}{ru}.
 \tag{1}
\]
In particular the physical height-two short group tends to \(3/2\). On \(0<r\le1/2\) all three physical groups satisfy
\[
 |C^*_{G,D}-C^*_{G,\infty}|<56/\sqrt D \qquad(D\ge1).
 \tag{2}
\]
At a genuine central positive node, the same nonconstant finite-rank corrections obey
\[
 |C_{G,D,n}-C^*_{G,D}|<
 \begin{cases}
 1610\sqrt D/n,&n\ge257,\quad D\le n/2,\\
 300\sqrt D/n,&n\ge257,\quad D\le n/64 .
 \end{cases} \tag{3}
\]
Thus the exact constants in (1) govern actual positive central nodes uniformly throughout \(D\to\infty,\ D\le n/2\), including the edge \(r\downarrow0\).

For (1), the excursion generating function \(A(w)=2/(1-rw+\sqrt{1-2rw+w^2})\) has \(A(z)=2/(1-rz)=2i/(uz)\). The absolute convergence follows from the Jacobi energy bound \(|A_j|=O_\theta(j^{-3/2})\). The three marked generating functions \(G_S=p_SA-q_S\) have \((p_S,q_S)=(1-rw,1),(1-bw^2,1+rw),(1-rw-yw^2,1)\), with \(b=1-5u^2/4,\ y=-u^2/4\). Substitution gives the three imaginary parts \(0,3ru/2,ru/2\), respectively. Division by \(ru\) proves (1). [Generating functions of the raw masks](../../phase-nine/schubert/two-flag-theorem.md)

For uniformity at \(r=0\), write \(F_j=\sum_v t_v A_{j-v}\) separately on each raw domain \(s<j\). All shifts have \(v\le s\le2\). The contribution of a shift is the difference of two prefixes with upper limits \(D-v,\ s-v\), built from
\[
 t_v\cos(v\theta) S_d^*
 +\frac{t_v\sin(v\theta)}{ru}\,T_d,\qquad
 S_d^*=\sum_{i=1}^d A_i\frac{\sin(i\theta)}{ru},
 \quad T_d=\sum_{i=1}^d A_i\cos(i\theta).
\]
The empty-prefix bound gives \(|S_d^*-2/u^2|<12/\sqrt d\); \(T_\infty=\Re(A(z)-1)=1\) and the tail of \(|A_i|<2.16i^{-3/2}\) gives \(|T_d-1|<4.32/\sqrt d\). Summed over all shifts in a physical group, \(\sum |t_v|\le2.75\). Also \(\sum|t_v\sin(v\theta)/(ru)|\le1.5\). Only \(v=1,2\) contribute to the latter: the first coefficient is \(-r\) and the second is \(-b\) or \(-y\), with \(2|b|,2|y|\le1/2\) here. For the combined group its two leading terms of shift zero count separately. For \(D\ge4\) we have \(D-v\ge D/2\), and \(\sqrt2(12\cdot2.75+4.32\cdot1.5)<56\). Through \(D=3\) use the existing \([-7,10]\) bounds, retaining only structurally present terms. [Central empty prefix and mask bounds](finite-central-cutoff.md)

For (3), let \(d_j=\gamma_j-1\) be the increase of the orthonormal Jacobi amplitude, and set the partial sums to zero before the raw mask is admitted. In summation by parts of \(\sum_jd_j(C_j^*-C_{j-1}^*)\), subtract the same constant \(C_\infty^*\) throughout. The boundary at \(j=1\) vanishes since \(d_1=0\). The contribution is bounded by
\[
 56\left(\frac{d_D}{\sqrt D}
             +\sum_{j<D}\frac{d_{j+1}-d_j}{\sqrt j}\right)
 <168\sqrt D\,\max_{j<D}(d_{j+1}-d_j).
\]
At \(D=1\) the change is zero. Through \(n/2\) adjacent increases cost at most \(9/n\) and the residual sums cost \(96\sqrt D/n\). Through \(n/64\) the amplitude is below \(1.025\); its logarithmic derivative is at most \(3/[2(n-D+1)]\), so adjacent increases are below \(1.57/n\). The residual costs at most \(1.025(2.4)(1.006)(14)\sqrt D/n\). These estimates imply (3). [True-node orthonormal recurrence](../../phase-nine/schubert/central-all-ranks.md) · [Grouped first moment](finite-central-cutoff.md)

In a decorated two-column group with \(K\ge34,\ n\ge64K\), let \(L_{G,H,K,n}\) denote the exact difference of the physical constant drift from its free value, summed over all admissible row pairs. The whole central comparison consequently satisfies
\[
   |Q_{G,H,K,n}-Q^*_{G,H,K}-L_{G,H,K,n}|
     <(600\sqrt H+430)\,K/n.
\]
Indeed the two single contributions cost \(300(K\sqrt H+H\sqrt K)/n\), including the height-two exceptional row. For each shift, the residual of the triple is at most \(1.025(2.4)(1.006)(33\sqrt K+29)/n<17K/n\). The free suffix costs at most \(242\) times the amplitude increase. Adding \(242(1.57)+2.75(17)<430\) proves the claim. The drift is retained explicitly because a nonzero per-pair change has order \(HK/n\). [Two-column decomposition and lattice suffixes](short-proportion-512.md)
