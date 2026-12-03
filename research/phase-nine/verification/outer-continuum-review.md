# Independent review of the Schubert spectral cut and continuous certificate

I checked the [central proof](../schubert/central-all-ranks.md), the [rank-51,200 reduction](../schubert/outer-finite-band.md), and the [continuous verifier](../schubert/check_outer_continuum.py) against the original three node quotients. This was a mathematical and source-code review. The execution evidence comes from the separately scheduled Kanako run.

## Coverage up to the outer sixteen nodes

Normalizing \(P_k^{(1,1)}/(k+1)\) by \(d_k=\sqrt{(k+1)(k+2)(2k+3)}\) gives the symmetric Jacobi recurrence with off-diagonal coefficient \(\sqrt{k(k+2)/((2k+1)(2k+3))}\). The reverse solution with \(X_0=0,X_1=1\) has parity \(l-1\) at step \(l\), and \(V_l=(d_{n-1}/d_{n-l})X_l\). The ratio depends only on the index, so differentiating in the spectral coordinate does not differentiate it. Both errors in the reflected summand have parity \(l-1\). Division of their products with \(A_l\) by \(r\) is controlled by differentiating the odd factor from zero. For \(n\ge257,\ H\ge129\), the reflected upper bound \(46+2.5+6.1\) is below the central drift \(0.49(H-2)>62\). The two orientations meet at \(H=n/2\).

The two interior intervals meet at \(r=4/5\). The high-frequency estimate applies at \(r=19/20\) and at \(\nu=n\sin\theta=50\). The tight reflected single-group constant reads \(4.66(2.82)+1.6+5+12/50=19.9812<20\). In the remaining region \(\theta<(1000/19)/n\); the same-index comparison gives \(c_i<53\). Since \(c_i>i\pi\), at most sixteen positive nodes remain, and the first has its independent extreme-node proof. At \(n=51200\) the margin in the Bessel transfer is at least \(1/8-120000/(19\cdot51200)=1/608\). The auxiliary ratio \(c_i^{3/2}/n\) is below \(0.008\). For even rank the two reflected lists account for the full degree. For odd rank parity adds the origin, which is simple once the other \(n-1\) roots have been located.

## The three masks and their offsets

Use \(m=j-2\), ordinary \(A_m\), and \(B_m=P_m^{(2,2)}(r)/P_m^{(2,2)}(1)\). From
\[
 -4D_{j,1}/u^2=(m+1)B_m,\quad
 A_m=((m+4)B_m-mrB_{m-1})/4
\]
one obtains
\[
 \begin{aligned}
 -4(D_{j,1}+D_{j,2})/u^2
   &=((7j-10)B_{j-2}+5(j-2)rB_{j-3})/4,\\
 -4D_{j,12}/u^2
   &=(j-2)(3B_{j-2}+rB_{j-3})/4 .
 \end{aligned}
\]
Here \(D_{j,1}+D_{j,2}=2D_{j,1}+rD_{j-1,1}-yA_m\). The combined group has multiplicity three, producing the denominator 12 in the source. At \(j=2\) only \(D_{2,1}\) survives in the combined mask, and the normalized group-2 expression is one third of group 1. Group 12 vanishes there. A formally continued \(B_{-1}\) is multiplied by zero. At \(j=1\) every mask is absent.

Writing \(d=1/n\) and \(h=H/n\), the actual drifts divided by their multiplicity and by \(n\) are
\[
 h-d,\qquad h(1+\alpha b)/3-d(1+2\alpha b)/3,\qquad
 (h-2d)(1-\alpha u^2/4).
\]
These are the three slopes and the three offsets in the verifier. In particular the second offset contains \(2\alpha b\).

## Enclosures on the reciprocal-rank strips

The Dirichlet–Mehler substitution uses \(\cos(\theta v)-\cos\theta=\theta^2(1-v^2)P(\theta,v)/2\), giving the normalized factor \((\theta/\sin\theta)^{2s}\) for sphere index \(s=1,2\). At a Jacobi zero, \(R=-D_{n,1}=(n-1)u^2B_{n-2}/4\). Hence every sphere-2 angular prefactor and the factor \(u^2\) cancel, leaving the sphere-1 factor \((\theta/\sin\theta)^2\) and the signed denominator \((1-d) F_2((1+d/2)\ell,\theta)\). This denominator may have either sign; the source checks each ball for exclusion of zero before division. At \(d=0\), \(\ell=c_i\), the surviving angular factor is 1, and \(F_2(c_i,0)=8J_2(c_i)/c_i^2=-8J_0(c_i)/c_i^2\ne0\). Use of the hull between \(1\) and \((1-\theta^2/6)^{-2}\) includes this limiting endpoint.

The rational coefficient recurrence follows from \(S(S^p)'=pS^pS'\). On the disk \(|\theta|\le2\), the two sinc factors are zero-free and bounded by \(\sinh(2)/2\). For \(p=1/2,3/2\) their product to this power has modulus below 8. Cauchy's even-tail bound applies also to every real-frequency derivative because \(|v|\le1\). For the Bessel derivative expansion the exponent orders \(k\) and derivative order \(q\) have the same parity; the code's sign is exactly \(\Re i^{q+k}\). The real ninth frequency derivative has modulus at most one. A floating midpoint selects a quarter-integer Taylor center; the subsequent expansion and its remainder use the exact chosen center and the entire argument ball.

For each panel \([a,b']\) and each actual lattice cell \(((j-1)/n,j/n]\) meeting its interior, \(x=j/n\) lies in \([a,b'+d_+]\). When \(j=1\) one has \(a\le d\le d_+\), so the explicit hull with zero covers the missing first term. The quadrature uses a certified lower bound on the whole panel slope. Its piecewise-affine primitive bounds the exact primitive even across lattice jumps. For every eligible height, \(H/n\ge129d\ge129d_-\) and \(H/n>1/8\); checking the larger interval beginning at \(\max(129d_-,1/8)\) therefore covers every actual prefix. On each intersecting panel both endpoints of the clipped interval are tested, with the full outward-rounded offset subtracted. The dyadic bisections split closed strips into closed children with their endpoints intact.

Thus a successful run whose leaf records cover indices 2 through 16 establishes all the remaining finite prefixes. A run stopped with an unresolved leaf certifies only its completed index/strip coverage.
