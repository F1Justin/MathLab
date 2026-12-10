# Gamma real-rootedness at bounded saddle variance

Let \(R_{n,j}^{(\kappa)}(t)\) count set partitions of \([n]\) by the number of blocks of size at least \(j\), giving a partition with \(b\) blocks weight \((\kappa)_b/\kappa^b\). The endpoint \(\kappa=\infty\) gives ordinary set partitions. Put \(d=\lfloor n/j\rfloor\). For \(0<\kappa<\infty\) define \(r_0>0\) and \(S_0\) by
\[
 n=\frac{\kappa r_0 e^{r_0}}{1+\kappa-e^{r_0}},
 \qquad S_0^2=nr_0+\frac{n^2}{\kappa},
\]
with \(0<r_0<\log(1+\kappa)\). At \(\kappa=\infty\) use \(n=r_0e^{r_0}\) and \(S_0^2=nr_0\).

**Theorem.** Along every sequence \(n\to\infty,\ 2\le j\le n,\ 0<\kappa\le\infty\) for which \(S_0/j\) is bounded, all \(d\) roots of \(R_{n,j}^{(\kappa)}\) are eventually simple and negative. In particular for each \(c_1,c_2>0\) this holds simultaneously at all sufficiently large \(n\) whenever
\[
            j\ge c_1\sqrt{n\log(2n)},\qquad
            \kappa\ge c_2(n/j)^2 .
\]
Both critical ratios can remain bounded. When the degree grows and the local variance has a positive limit, the coefficient limits are bilateral theta functions in the interior and the deformed exponential at the small-index edge.

## An exact common-radius representation

Use \(a_h=[v^h]R_{n,j}^{(\kappa)}(1+v)/n!\), \(m_h=n-hj\), and \(p_h=\kappa+h\). Write \(U_j(z)=\sum_{i\ge0}j!z^i/(j+i)!\) and \(H(z)=1-(e^z-1)/\kappa\). The exact marking identity gives
\[
a_h=\frac{(\kappa)_h}{h!\kappa^h(j!)^h}[z^{m_h}]U_j(z)^h H(z)^{-p_h}.
\]
At a fixed index \(0\le k<d\) set \(m=m_k,\ p=p_k\), and choose \(r\) by \(m=pr e^r/(1+\kappa-e^r)\). At that common radius let \(q=e^r/(1+\kappa)\) and \(B_h\) be negative binomial with shape \(p_h\) and parameter \(q\). Conditionally on \(B_h=b\), let \(N_h\) have Poisson law of mean \(rb\). Let \(T_h\) be independent with probability generating function \(U_j(rw)^h/U_j(r)^h\). Thus if \(P_h=\Pr(N_h+T_h=m_h)\),
\[
 a_h=\frac{(\kappa)_h}{h!\kappa^h(j!)^h}\,
      r^{-m_h}U_j(r)^h H(r)^{-p_h}P_h .
 \tag{1}
\]
For \(\kappa=\infty\) the variable \(B_h\) is Poisson of mean \(e^r\), \(m=re^r\), and \(H(r)^{-p_h}\) becomes \(\exp(e^r-1)\), independent of \(h\). This follows directly by expanding the ordinary partition EGF. [Common-radius representation](../../../phase-ten/ordered/all-shapes-proportional.md)

Bounded degrees are covered by the proportional-cutoff theorem, so take \(d\to\infty\). Put \(\mu=m/r\), \(\sigma^2=\mu+\mu^2/p\), \(S=r\sigma\), \(s=S/j\). The ordinary convention is \(1/p=0\). Then \(S^2=mr+m^2/p\) and \(S\le S_0\) because \(r\le r_0,\ m\le n,\ p\ge\kappa\). Boundedness of \(S_0/j\) gives \(\kappa\ge c d^2\) for some \(c>0\) at finite shape. Here \(j\to\infty\), since \(r_0\to\infty\) and \(j\ge c'\sqrt{nr_0}\). Uniformly over \(k<d\), \(m\ge j,\ r\to\infty,\ r\le\log(2m)\), and
\[
 \frac{S}{\mu}\le \frac{r^{3/2}}{\sqrt m}+\frac r{\sqrt p}\longrightarrow0 .
 \tag{2}
\]
The limit \(r\to\infty\) follows from the defining equation since \(p/\kappa=1+o(1)\) and its right side is bounded on fixed \(r\)-intervals. The term \(r/\sqrt p\) tends to zero by \(r<\log(1+\kappa)\), and is absent at the ordinary endpoint. The marked surplus summands are uniformly tight, since
\[
 U_j(2r)^h\le\exp(O(hr/j))\le\exp(O(nr_0/j^2))=O(1).
 \tag{3}
\]
These observations also show that the bounds on \(j,\kappa\) in the theorem imply bounded \(S_0/j\).

## Local probabilities at neighbouring indices

For every fixed integer \(i\) with \(h=k+i\) an admissible index, write \(\mu_h=\mathbb E B_h\), \(\sigma_h^2=\operatorname{Var}(B_h)\). Then \(\sigma_h/\sigma\to1\), and
\[
 r\mu_h=m(1+i/p),\qquad \frac{m}{pj}=o(1).
\]
If \(s\to s_*>0\) along a sequence, then
\[
 S P_{k+i}\ \longrightarrow\ (2\pi)^{-1/2}e^{-i^2/(2s_*^2)} .
 \tag{4}
\]
If \(s\to0\), the center \(S P_k\) tends to \((2\pi)^{-1/2}\) and \(S P_{k+i}\to0\) for each fixed \(i\ne0\).

Stirling's formula at bounded standardized distance gives
\[
 \Pr(B_h=b)=\sigma_h^{-1}
       \left(\frac{e^{-(b-\mu_h)^2/(2\sigma_h^2)}}{\sqrt{2\pi}}+o(1)\right).
\]
For the negative binomial, the second derivative of the logarithmic Stirling exponent is \(-p_h/[b(p_h+b)]\). Its variation on a bounded standardized window is relative \(O(\sigma_h/\mu_h)=o(1)\). This and the square-root Stirling prefactor give the displayed formula, with the usual Poisson calculation at infinite shape. A mode is \(o(\sigma_h)\) from the mean because their difference is at most \(1+\mu_h/p_h\) in the negative binomial case. Thus the maximum mass is \(O(1/\sigma_h)\). Along distances from the mean exceeding \(L\sigma_h\) the bound improves to \(O(1/(L\sigma_h))\) for \(L\ge2\) by summing monotone masses on the interval towards the mode.

For the Poisson mixture at an integer \(\ell\asymp m\), the kernel \(e^{-u}u^\ell/\ell!\), as a function of \(u\ge0\), integrates to one. Its grid sum at \(u=rb\), multiplied by \(r\), is \(1+O(r/\sqrt\ell)\) by unimodality. The portion outside \(|rb-\ell|\le r^{1/4}\sqrt m\) contributes \(o(1)\) to this scaled sum, by the gamma mean and variance \(\ell+1\) and the same unimodal grid estimate on the two tails. The shrinking standardized width of the retained window is at most \(O(r^{-1/4})\), since \(S\ge\sqrt{mr}\). Consequently the mixture mass, multiplied by \(S\), tends to the standard normal density at the limit of \((\ell-r\mu_h)/S\), and to zero if this argument leaves every compact interval. The mass is uniformly \(O(S^{-1})\).

If \(0\le\ell<m/2\), split the mixture at \(|rb-m|\le m/4\). In this range the conditional Poisson mass is \(O(e^{-c m})\) by an exponential tail bound. Outside the range the negative binomial or Poisson mass of \(B_h\) is \(O(1/\mu)\), by monotonicity and the distance from the mode. Its product with the Poisson kernel sums to \(O(1/\mu)\), since the latter's unscaled grid sum is at most \(2+1/r\), also at \(\ell=0\). This is \(o(1/S)\) by (2). Together these bounds are uniform for \(0\le\ell\le C m\) at each fixed \(C\). Finally the tight variable \(T_h\) in (3) can be truncated at an arbitrarily large fixed bound, using this uniform bound to control the omitted mass after scaling. Its bounded shifts leave all standardized limits unchanged. The standardized argument at \(m_h=m-ij\) gives (4) and the assertions at \(s=0\).

## Strict signs through the interior

The common-radius factors in (1) give
\[
 \frac{a_k^2}{a_{k-1}a_{k+1}}
  =\frac{(k+1)(p-1)}{kp}\,\frac{P_k^2}{P_{k-1}P_{k+1}},
       \qquad 1\le k<d ,
 \tag{5}
\]
again taking \((p-1)/p=1\) at the ordinary endpoint. By (4), along an index sequence with \(s\to s_*>0\) the probability quotient tends to \(e^{1/s_*^2}\). It diverges if \(s\to0\). Compactness of \(s\) shows that (5) is eventually bounded below by one fixed \(\gamma>1\) simultaneously at all interior indices. Define the increasing separator magnitudes \(x_k=\sqrt{a_{k-1}/a_{k+1}}\).

If \(k\to\infty\) and \(s\to s_*>0\), then \(d-k\to\infty\), since \(m=O(j)\) would give \(s\to0\). The rising-factorial and factorial terms in (1) are geometric to relative \(1+o(1)\) over any fixed index displacement. In combination with (4) and the definition of \(x_k\), this gives
\[
      \frac{a_{k+i}x_k^i}{a_k}\longrightarrow e^{-i^2/(2s_*^2)}
            \qquad(i\in\mathbb Z).
\]
The two terms at distance one, relative to the central term, are each at most \(\gamma^{-1/2}\). By the successive ratio bound (5) the corresponding term at distance \(|i|\) is at most \(\gamma^{-i^2/2}\). Writing \(P(v)=\sum_h a_hv^h\), we conclude that
\[
 \frac{P(-x_ku)}{(-1)^ka_k x_k^k u^k}
      \longrightarrow \sum_{i\in\mathbb Z}(-1)^i e^{-i^2/(2s_*^2)}u^i
 \tag{6}
\]
on every compact annulus in \(u\). At \(u=1\) the limit is strictly positive, by Poisson summation applied to the Gaussian with alternating signs. If \(s\to0\), (5) diverges at the central index and the same tail bound lets the central term alone determine the sign. It follows that along every sequence with \(k\to\infty\), \(P(-x_k)\) eventually has sign \((-1)^k\).

## The first separators and the full count

Pass to a subsequence with \(S_0/j\to s_0\). If \(s_0=0\), (5) diverges uniformly, including at bounded indices, and all separators have the required signs. Otherwise put \(q_0=e^{-1/s_0^2}\). At \(k=0\), (1) and (4) give
\[
   \frac{P((a_0/a_1)z)}{a_0}\longrightarrow
       F_{q_0}(z)=\sum_{h\ge0}\frac{q_0^{h(h-1)/2}}{h!}z^h
 \tag{7}
\]
locally uniformly, since (5) bounds the normalized coefficient tails by \(\gamma^{-h(h-1)/2}\).

The deformed exponential \(F_{q_0}\) has simple negative zeros whose \(h\)-th magnitude is asymptotic to \(h q_0^{1-h}\). For all sufficiently large fixed \(k\), the limiting normalized separator \(\sqrt{k(k+1)}q_0^{1/2-k}\) lies strictly between its \(k\)-th and \((k+1)\)-st zeros in order of magnitude. Choose such a starting integer \(K\). By (7), at every fixed \(k\ge K\) the finite separator has sign \((-1)^k\) eventually. In fact all separators from \(K\) through \(d-1\) have the correct sign simultaneously because a violating sequence of indices would either stay bounded or tend to infinity, and the latter case is covered by (6). The convergence in (7) also gives exactly one simple real zero in each of \(K\) disjoint small disks about the first \(K\) model zeros. The disks lie strictly before the normalized \(K\)-th separator in magnitude. Sign changes from there to \(-\infty\) account for all remaining roots. When \(s_0=0\), the initial sign at zero supplies the first interval instead. Returning to \(t=1+v\), positivity of the partition coefficients and of the constant term places every real root strictly below zero. [Wang and Zhang, deformed exponential zeros](https://arxiv.org/abs/1709.04357)

This argument also identifies the local mesh. For \(k\to\infty\) and \(s\to s_*>0\), the zero between \(-x_{k+1}\) and \(-x_k\), in the translated mark \(v\), has magnitude asymptotic to \(x_k e^{1/(2s_*^2)}\). The Jacobi product for (6) gives its simple zero at this normalized point. The fixed-displacement coefficient limits give \(x_{k+1}/x_k\to e^{1/s_*^2}\). The first finitely many roots at \(s_0>0\) follow the separately normalized law (7).

## The simultaneous critical scales

For example, if \(j/\sqrt{n\log n}\to c\in(0,\infty)\), \(\kappa/(n/j)^2\to\lambda\in(0,\infty]\), and \(k/d\to\alpha<1\), then
\[
         \frac{S_k^2}{j^2}\longrightarrow
         \frac{1-\alpha}{c^2}+\frac{(1-\alpha)^2}{\lambda}.
\]
Indeed \(\kappa\) is at least of order \(n/\log n\), and \(e^{r_k}=(1+\kappa)m_k/(m_k+p_k r_k)\) gives \(r_k/\log n\to1\) using \(m_k\asymp n\) and \(r_k\le\log(2m_k)\). The ordinary saddle gives the same limit with \(1/\lambda=0\). Thus the two critical scales both contribute a nonzero variance term when \(c,\lambda\) are finite. The earlier concentration proof gives a diverging coefficient quotient when both scale ratios diverge. [Previous zero-variance regime](../../../phase-ten/ordered/growing-degrees.md)
