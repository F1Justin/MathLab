# A positive proportion of the genuine sampled Turán inequalities

Fix an integer \(j\ge4\), set \(r=j-1\), and take the ordinary unordered set-partition rows \(A=P_{n,j}, B=P_{n-r,j}, C=P_{n-2r,j}\). There are constants \(\eta_j>0\) and \(n_j\) such that, for every \(n\ge n_j\), the first \(\lfloor\eta_j n\rfloor\) real roots of \(B-d(1-t)C\), in increasing order, are negative and simple for **every** \(d>0\). Each ordered root increases strictly with \(d\) and satisfies
\[
 A(z)C(z)<0.
\]
In particular the threshold-four inequality \(10B^2-AC>0\) for \(p=7\) holds on a positive proportion of all root ranks, with the same onset for the entire positive pencil. The constants here are existential.

## One contour for all three rows

Write \(n-r=jM+b,\ 0\le b<j\), and \(N=jm+s\) for any one of the three row indices. Then \(m=M+h,\ |h|\le1\). Use the common coordinate of the [reachable-edge calculation](reachable-edge.md),
\[
 w=(j+1)u/M,\quad t=-j!M/w^j,\quad D_N=N!(-M)^m/(m!w^N),\quad G_N=P_{N,j}/D_N .
\]
With \(S(z)=\sum_{k=1}^{j-1}z^k/k!\) and \(T(z)=\sum_{k\ge0}j!z^k/(j+k)!\), the unordered EGF yields exactly
\[
 G_N=m!(-M)^{-m}[v^N]\exp\{S(wv)-M v^jT(wv)\}.
\]
Put \(x=u/M,\ J=j+1\). Split the unit circle into the \(j\) arcs centered at the roots \(\zeta^j=-1\). On the arc centered at \(\zeta\) set \(v=\zeta e^{z/j}\), \(z=i\theta,\ -\pi\le\theta\le\pi\). Define
\[
 F(z,y)=e^z T(Jy e^{z/j})-1-z,\quad
 H_{h,s}(z,y)=\exp\{S(Jy e^{z/j})-(h+s/j)z\}.
\]
Then
\[
 G_N=\frac{m!e^M}{jM^m}\sum_{\zeta^j=-1}\zeta^{-s}
       \frac{1}{2\pi}\int_{-\pi}^{\pi}
        e^{MF(i\theta,\zeta x)} H_{h,s}(i\theta,\zeta x)\,d\theta .       \tag{1}
\]
The factors \((-1)^m\) from the normalization and the arc center cancel. The phase \(F\) is identical for \(A,B,C\). Their different row indices occur only in \(H_{h,s}\), the constant prefactor and the roots of unity.

## A uniform estimate on a fixed interval of \(u/M\)

At \((z,y)=(0,0)\), \(F_z=0,\ F_{zz}=1,\ F_y=1\). For complex \(y\) in a sufficiently small disk there is a unique analytic saddle \(z_*(y)\) near zero. Its phase \(\Psi(y)=F(z_*(y),y)\) satisfies \(\Psi(0)=0,\ \Psi'(0)=1\), and has real Taylor coefficients.

For the finitely many analytic amplitudes \(H\) in (1), uniformly on a smaller closed disk,
\[
 \frac1{2\pi}\int_{-\pi}^{\pi}e^{MF(i\theta,y)}H(i\theta,y)\,d\theta
 =\frac{e^{M\Psi(y)}}{\sqrt{2\pi M}}\!
  \left(\frac{H(z_*(y),y)}{\sqrt{F_{zz}(z_*(y),y)}}+
         O_j(M^{-1/2})\right).                                          \tag{2}
\]
The square root continues the value \(1\). To see uniformity, translate the segment to \(z_*(y)+i[-\pi,\pi]\). The two endpoint connectors have \(\Re(F-\Psi)<-1\) on a small disk, by continuity from \(F(\pm i\pi,0)=-2\mp i\pi\). On the translated segment, for small \(|\theta|\), the real part of \(F-\Psi\) is at most \(-c\theta^2\) by Taylor expansion and \(\Re F_{zz}>1/2\). Outside a fixed neighborhood of zero it is bounded above by a negative constant, since at \(y=0\) it equals \(\cos\theta-1\). Expansion about zero leaves an \(O(M|\theta|^3+|\theta|)e^{-c'M\theta^2}\) error in the local integrand relative to \(e^{M\Re\Psi}\), after slightly shrinking the neighborhood. Its integral is \(O(M^{-1})\). The complex Gaussian gives (2).

The same argument applies after differentiating (1) in \(u\). The new amplitude is \(\zeta(F_yH+M^{-1}H_y)\), with the same uniform bounds. Its leading value after division by the square root is \(\zeta(1+O_j(|y|+M^{-1}))\). The corresponding undifferentiated amplitude is \(1+O_j(|y|)\).

Let \(\alpha=\pi/j,\ \zeta_+=e^{i\alpha}\), and put
\[
  \varphi(u)=M\Im\Psi(\zeta_+u/M),\qquad
  E(u)=\exp\{M\Re\Psi(\zeta_+u/M)\},\qquad
  k_m=\frac{m!e^M}{M^m\sqrt{2\pi M}}>0 .
\]
The other \(j-2\) centers have a fixed gap in real part from \(\zeta_+,\overline{\zeta_+}\). Since \(\Psi(y)=y+O_j(|y|^2)\), their exponentials relative to \(E(u)\) are bounded by \(e^{-c_j u}\) on \(0\le u\le\epsilon M\), for all small fixed \(\epsilon>0\). Pairing the conjugate centers gives, for \(p=0,1\),
\[
 \frac{G_N^{(p)}(u)}{k_m E(u)}
 =\frac2j \cos\!\big(\varphi(u)+(p-s)\alpha\big)
   +O_j(\epsilon+M^{-1/2}+e^{-c_j U}),
 \qquad U\le u\le\epsilon M.                                          \tag{3}
\]
Here \(\varphi'(u)=\sin\alpha+O_j(\epsilon)\), and the bounds are uniform for the three rows. Formula (3) also controls signs where one row vanishes.

## Signs, negative branches and their number

Write \(a=(b-1)\bmod j,\ c=(b+1)\bmod j\) and \(\sigma=1\) for \(b<j-1\), \(\sigma=-1\) otherwise. The [fixed-rank pencil proof](moving-anchors.md) gives an exact positive constant \(K_M\) for which the anchor equation is
\[
 Q_M(u)=\frac{\sigma u G_B(u)}{H_0(u)G_C(u)}=-dK_M,\qquad
 H_0(u)=1+u^j/(LM^{j+1}),\quad L=j!/(j+1)^j.                          \tag{4}
\]
Take \(\epsilon\) small, \(U\) large, and then \(M\) large. The errors in (3) can be made smaller than any prescribed constant depending only on \(j\). Every zero of a row in the new range lies in a small fixed phase neighborhood of a zero of its indicated cosine. Each complete neighborhood contains exactly one simple zero. The scalar test gives opposite signs at its endpoints, and the derivative test has a fixed nonzero sign inside since \(\sin\alpha>0\). The neighborhoods for the three residues can be chosen disjoint. Thus their cyclic order persists over the whole range.

For the derivative of (4), the same estimate gives
\[
 \frac{\sigma(G'_BG_C-G_BG'_C)}{k_{m_B}k_{m_C}E^2}
 =-\frac4{j^2}\sin^2\alpha+
 O_j(\epsilon+M^{-1/2}+e^{-c_jU}).
\]
Indeed with \(v=\varphi-c\alpha\) the trigonometric expression is \(\cos(v+2\alpha)\cos v-\cos^2(v+\alpha)=-\sin^2\alpha\), including the residue wrap. The numerator of \(Q'_M\), with denominator \((H_0G_C)^2\), is
\[
 \sigma(H_0-uH'_0)G_BG_C+
 uH_0\,\sigma(G'_BG_C-G_BG'_C).
\]
Here \(H_0=1+O_j(M^{-1})\) and \(uH'_0=O_j(M^{-1})\) throughout the range. By increasing \(U\) the second term strictly dominates the first. Thus \(Q_M\) decreases between consecutive poles there.

Choose a fixed joining cutoff beyond \(U\), within a gap of the limiting three-row zero pattern. The fixed-rank proof counts every root from \(u=0\) through this overlap, including the extra branch for \(b=j-1\). A gap bounded away from all three families exists arbitrarily far out. The limiting sections are \(j^{-1}\sum_{\zeta^j=-1}\zeta^{-s}e^{\zeta u}\), so their phase neighborhoods are the same separated ones, up to exponentially small errors, as \(M\to\infty\) on a fixed interval. The finitely many residues can be treated separately.

On each negative branch the left endpoint is a zero of \(G_B\) (or \(0\) in the exceptional initial branch), the right endpoint is a simple zero of \(G_C\), and \(Q_M\) runs from zero to minus infinity. There is no \(G_A\) zero in the branch or at its positive endpoints, by the same cyclic order. The fixed-rank proof gives \(D_AD_CG_AG_C<0\) at the left endpoint of an ordinary branch in the overlap. Passing to the next negative branch changes both \(G_A\) and \(G_C\) signs once, preserving that sign. On the initial exceptional branch use the positive cofactors at zero and \(D_AD_C<0\). Consequently \(AC<0\) on the whole open branch, even for anchors approaching an endpoint. Every negative branch contains exactly one simple solution for every \(d>0\), and its \(u,t\) both increase with \(d\). The intervening positive branches contain no solution of (4).

Every full phase period of length \(\pi\) contributes one branch, apart from the two incomplete ends of the range. Since \(\varphi'\ge\frac12\sin\alpha\), there are at least \(\epsilon M\sin\alpha/(2\pi)-O_j(1)\) complete branches before the upper cutoff. As \(n=jM+O_j(1)\), any sufficiently small positive \(\eta_j<\epsilon\sin\alpha/(2\pi j)\) gives the claimed absolute ranks. The adjoining ranks and the finite rows in the threshold-four induction remain to be controlled.
