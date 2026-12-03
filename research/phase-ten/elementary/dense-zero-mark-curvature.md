# Dense-label Newton curvature at zero ordinary mark

At threshold four let \(e\) labels be eligible and \(b\) ineligible. Give every block of size at least four ordinary mark \(t=0\), every eligible triple weight \(w=1+y\), and every other block weight one. Write \(Q_{e,b}(w)\) for the resulting polynomial in triple weight and \(q=e/3\). At \(b=0\), for every \(e\ge6\) and every \(w\ge0\),
\[
       (q-1)Q_{e,0}'(w)^2-qQ_{e,0}(w)Q_{e,0}''(w)>0.                 \tag{1}
\]
For each fixed \(b\) there exist \(c_b>0\), \(e_b\) such that the same strict inequality holds for \(Q_{e,b}\), \(e\ge e_b\) and every \(0\le w\le c_b e\). In particular this covers all physical activities \(0\le\eta\le1\), for which \(w=1-\eta\). For each such fixed row, strictness continues on some interval of negative ordinary marks adjacent to zero, simultaneously for \(0\le\eta\le1\), by continuity on this compact activity interval. This last interval may depend on the row.

The expression in (1) is the [actual tag-transfer curvature](label-activity.md) divided by a positive constant. The [full-label negative-activity samples](dense-negative-activity-samples.md) show that the same strict sign can fail at true samples for \(w<0\). The proof of (1) uses only univariate counting recurrences and a weighted covariance.

## The involution recurrence

Let \(I_N=N![x^N]\exp(x+x^2/2)\), the number of involutions, and \(r_N=I_N/I_{N-1}\). Then \(r_1=1\), \(r_N=1+(N-1)/r_{N-1}\). For \(k\ge0\) put \(u_k=(1+\sqrt{1+4k})/2\). One has
\[
                    u_{N-1}\le r_N\le u_N\qquad(N\ge1).              \tag{2}
\]
For the lower bound at the next index use \(1+N/u_N=u_N\). For the upper bound write \(x=u_{N-1}\). Then \(1+N/x=x+1/x\), and \((x+1/x)^2-(x+1/x)=N+1-1/x+1/x^2\le N+1\). This proves (2) by induction.

Put \(h_N=I_N/N!\) and \(V_N=\Gamma(1+N/3)h_N\). In each residue class modulo three the sequence \(V_N\) is strictly log-concave:
\[
                     V_N^2>V_{N-3}V_{N+3}\qquad(N\ge3).               \tag{3}
\]
The three-step involution recurrence gives \(I_N/I_{N-3}=N r_{N-2}+N-2\). Thus (3) is the assertion that
\[
       A_N=\frac{N r_{N-2}+N-2}{(N-1)(N-2)}
\]
strictly decreases from \(N\) to \(N+3\). Take \(x=u_{N-3}\), so \(x^2-x=N-3\). By (2), \(r_{N-2}\ge x\) and \(r_{N+1}\le u_{N+1}\le x+4/(2x-1)\), the last inequality by concavity of the square root. After cross multiplication it suffices that
\[
 (3N^2+9N-6)x+3(N+1)(N-2)>
                  \frac{4(N-1)(N-2)(N+3)}{2x-1}.
\]
For \(N\ge5\), the part \((3N^2+9N-6)\,2(N-3)\) of the multiplied left side alone exceeds the right numerator by \(2N^3-38N+12>0\), since \(x(2x-1)=2(N-3)+x\). At \(N=4\) the deficit of that part is 12 and the additional term \((3N^2+9N-6)x\) covers it. At \(N=3\) the actual values are \(A_3=2\), \(A_6=19/20\). This proves (3).

These bounds also give quantitative slack:
\[
                  \frac{V_{N-3}V_{N+3}}{V_N^2}
                         \le 1-\frac1N+O(N^{-3/2}).                  \tag{4}
\]
Indeed \(r_{N+1}/r_{N-2}\le1+4/[x(2x-1)]=1+2/N+O(N^{-3/2})\). The ratio of the positive numerators of \(A_{N+3}\) and \(A_N\) is at most the larger of \((N+3)r_{N+1}/(N r_{N-2})\) and \((N+1)/(N-2)\), hence at most \(1+5/N+O(N^{-3/2})\). The remaining factor is \(1-6/N+O(N^{-2})\).

## The triple count and its variance

Selecting \(k\) disjoint eligible triples gives
\[
 Q_{e,b}(w)=e!\sum_{k=0}^{\lfloor e/3\rfloor}
        \frac{w^k}{6^k k!}\,h^{(b)}_{e-3k},\qquad
 h_N^{(b)}=[x^N]e^{x+x^2/2}H_b(x),
\]
where
\[
 H_b(x)=b![z^b]\exp\left[z(1+x+x^2/2)+z^2(1+x)/2+z^3/6\right].
\]
The factor \(H_b\) allows each unmarked block meeting the ineligible labels to use up to three labels in total. It is a positive-coefficient polynomial of degree \(2b\) with positive constant term. For \(b=0\) it equals one.

For \(w>0\), let \(p_k\) be the individual summands in \(Q\) normalized to sum one, and let \(K\) have this law. The desired inequality is \(q\mathbb E[K(K-1)]<(q-1)(\mathbb EK)^2\). Set \(r_k^*=(q-k)p_k\), omitting a zero terminal weight if \(e\equiv0\bmod3\). At \(N=e-3k\ge3\),
\[
        \frac{(k+1)p_{k+1}}{r_k^*}=\frac w2 d_N,\qquad
        d_N=\frac{h^{(b)}_{N-3}}{N h^{(b)}_N}.
\]
Set \(d_1=d_2=0\) at an endpoint with positive remaining weight. Under the law proportional to \(r_k^*\), strict negative covariance between \(k\) and \(d_{e-3k}\) gives
\[
  \frac{\mathbb E[K(K-1)]}{\mathbb EK}
       < \frac{\mathbb E[K(q-K)]}{q-\mathbb EK}.
\]
Expansion gives (1). In particular a strictly decreasing sequence \(d_{e-3k}\) suffices. At \(b=0\), (3) gives precisely this property since \(V_N/V_{N-3}=1/(3d_N)\). The support has at least two points when \(e\ge6\). At \(w=0\) substitution of the constant, linear and quadratic terms gives the same strict inequality from \(d_e>d_{e-3}\). This proves the full-label assertion at every size and nonnegative triple weight.

## Any fixed number of ineligible labels

Let \(L=2b\). Multiplication by the fixed polynomial \(H_b\) preserves the strict three-step inequality at sufficiently large indices. To see this write \(h_N^{(b)}=h_{N-L}T_N\), where \(T_N\) is the leading coefficient of \(H_b\) plus a positive linear combination of the finite products of \(h_{N-L+i+1}/h_{N-L+i}\) of lengths \(1,\ldots,L\). From (2) one has \(h_{n+1}/h_n=O(n^{-1/2})\), and the ratio of this quantity at \(n+3\) and \(n\) is \(1+O(1/n)\). Thus \(T_{N+3}/T_N=1+O_b(N^{-3/2})\), since the constant term in this expression for \(T_N\) is fixed and positive. The ratio of the three-step Gamma normalization factors at indices \(N\) and \(N-L\) is \((1+3/N)/(1+3/(N-L))\le1\). Combining with (4), the normalized sequence \(\Gamma(1+N/3)h_N^{(b)}\) is strictly log-concave in steps of three for all sufficiently large \(N\).

Moreover \(d_N\asymp_b\sqrt N\) there by (2) and the factorization using \(T_N\). In each residue class choose a fixed \(N_0\) so large that \(d_{N_0}\) strictly exceeds all smaller \(d_N\) of that class with positive remaining weight, and \(d_N\) increases throughout its tail starting at \(N_0\). For \(e\) in this class let \(k_0=(e-N_0)/3\). Every pair \(i<k\) with \(i\le k_0\) contributes nonnegatively to the negative covariance numerator
\[
       \sum_{i<k} (k-i)r_i^*r_k^*(d_{e-3i}-d_{e-3k}) .
\]
For \(i=k_0<k\) the coefficient difference is bounded below by a positive constant depending only on \(b,N_0\). Negative contributions can come only from the bounded group \(k>i>k_0\). In that group the degree residuals \(N\) range over a fixed finite set. The exact summand ratios give \(r_{k+1}^*/r_k^*\le C_b w/e\) whenever both are present, including the first ratio after \(k_0\). Therefore, for \(w\le c_b e\), the total remaining weight \(S=\sum_{k>k_0}r_k^*\) is at most \(2C_b c_b r_{k_0}^*\) upon decreasing \(c_b\). All possible negative contributions have total absolute value at most \(C'_b S^2\), whereas the pairs from \(k_0\) contribute at least \(\delta_b r_{k_0}^* S\). Choose \(c_b\) fixed and small enough to absorb the former. This gives strict covariance and proves the assertion for \(w>0\) at every sufficiently large \(e\). At zero use the strict large-index inequality for \(d_e,d_{e-3}\) as before. Three residue classes require only the minimum of three positive constants.
