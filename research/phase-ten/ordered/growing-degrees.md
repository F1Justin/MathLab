# Gamma rows of growing degree at sublinear cutoffs

**Theorem.** Along every sequence of integers \(2\le j\le n\), \(n\to\infty\), and real \(\kappa>0\) such that
\[
   \frac{j}{\sqrt{n\log(2n)}}\longrightarrow\infty,\qquad
   \frac{n}{j\sqrt\kappa}\longrightarrow0,                         \tag{1}
\]
all the zeros of \(R_{n,j}^{(\kappa)}\) are eventually simple and negative. For the ordinary row \(\kappa=\infty\), only the first condition is needed. The degree \(\lfloor n/j\rfloor\) may grow. For example \(j=\lceil n^{2/3}\rceil\) and \(\kappa/n^{2/3}\to\infty\) belong to the theorem.

The earlier ordinary result reaches \(j\ge n^\alpha\) for every fixed \(\alpha>0\). The additional parameter range here concerns finite, varying Gamma shapes. [Ordinary power-cutoff theorem](../../priority-frontier/partitions/all_power_thresholds.md)

In fact the minimum adjacent coefficient ratio in (1) of the [common-radius proof](all-shapes-proportional.md) still tends to infinity. We retain that proof's notation \(a_h,m_h,p_h,r,\mu,\sigma,B_h,N_h,T_h,P_h\). Here \(h\) can range up to \(d=\lfloor n/j\rfloor\). All estimates below are uniform in the choice \(1\le k<d\), with \(m=m_k\ge j,\ p=\kappa+k\).

Equation (1) implies \(\kappa\to\infty,\ d/\kappa\to0\), and \(j\to\infty\). From the defining equation \(m=p r e^r/(1+\kappa-e^r)\) we obtain \(r\to\infty\), \(r\le\log(2m)\), and \(r<\log(1+\kappa)\) uniformly. Put
\[
 S=r\sigma=\sqrt{mr+m^2/p}.
\]
Then \(S/j\to0\) by (1) and
\[
 \frac{rS}{m}\le\frac{r^{3/2}}{\sqrt{m}}+\frac r{\sqrt p}
 \longrightarrow0.                                                  \tag{2}
\]
For the latter use \(m\ge j\to\infty\) and the two bounds on \(r\). Although \(h\) grows, the surplus coefficients of the marked blocks still satisfy
\[
 1\le U_j(2r)^h\le (1-2r/(j+1))^{-h}
                 \le\exp(O(n\log(2n)/j^2))=1+o(1).
\]
Thus \(\Pr(T_k=0)=1-o(1)\) and \(\Pr(T_h> j/2)\le O(2^{-j/2})\) for either neighboring \(h\). The center proof using \(|b-\mu|\le\sqrt m/r\) gives \(P_k\ge c/S\), with an absolute \(c>0\), since \(m\to\infty,\ p\to\infty\), and \(\sqrt m/r\to\infty\).

We establish \(P_{k\pm1}=o(1/S)\) with uniform constants. The negative binomial modes for \(B_{k\pm1}\) differ from \(\mu\) by at most \(2\mu/p+1=o(j/r)\). Indeed \(m/(pj)\le n/(\kappa j)\to0\) and \(r/j\to0\). For any \(b\) at distance bigger than \(j/(4r)\) from \(\mu\), monotonicity toward the mode over at least \(cj/r\) terms gives \(b_h(b)\le C r/j\) for \(h=k\pm1\). At distance bigger than \(m/(4r)\) the stronger bound \(b_h(b)\le C r/m\) holds.

Take any integer \(\ell\ge0\) with \(|\ell-m|\ge j/2\). If \(\ell\ge m/2\), split the Poisson mixture at \(|rb-m|=j/4\). The inner part contributes at most \(2\exp(-c j^2/m)\), since the conditional mean lies in \([3m/4,5m/4]\) and is at distance at least \(j/4\) from \(\ell\). This uniform Poisson tail estimate follows from exponential Markov with tilts \(\pm j/(16m)\), using \(j\le m\). On the outer part use \(b_h(b)\le C r/j\). The unimodal continuous Poisson kernel \(b\mapsto e^{-rb}(rb)^\ell/\ell!\) has integral \(1/r\) and maximum \(O(1/\sqrt{\ell+1})\) by Stirling. Its lattice sum is therefore \(O(1/r)\), since \(\ell\ge m/2\) and \(r\le\log(2m)\). This gives
\[
 \Pr(N_h=\ell)\le C/j+2e^{-c j^2/m}=o(1/S).
\]
In the exponential term \(j^2/m\ge j^2/n\gg\log(2n)\) and \(S=O(n)\).

If \(0\le\ell<m/2\), split at \(|rb-m|=m/4\). The inner contribution is at most \(2e^{-c m}\) by the same Poisson estimate. On the outer part \(b_h(b)\le C r/m\) and the lattice sum of the kernel is at most \(2+1/r\), including \(\ell=0\). This gives \(O(r/m)+2e^{-cm}=o(1/S)\) by (2), since \(S=O(m)\). For \(T_h\le j/2\) each target \(\ell=m_h-T_h\) either satisfies one of the two bounds or is negative, in which case the mass is zero. The tail \(O(2^{-j/2})\) is \(o(1/S)\) since \(S=O(n)\) and \(j\gg\sqrt{n\log(2n)}\). This proves the uniform neighbor bound.

Formula (6) of the common-radius proof now gives the asserted divergence over all interior indices, as its prefactor is bounded below by an absolute positive number. Domination at the real separators \(-\sqrt{a_{k-1}/a_{k+1}}\) gives the complete row. At the ordinary endpoint, if divergence failed along a sequence, choose for each finite row a \(\kappa\ge n^2\) for which its coefficient ratios differ from their ordinary values by at most 1. This finite sequence satisfies (1) and contradicts the result just proved. When \(d\le1\) the assertion follows directly from positivity.
