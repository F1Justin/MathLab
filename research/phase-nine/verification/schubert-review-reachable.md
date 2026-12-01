# Independent review of the sampled Turán edge

I checked the three neighboring row normalizations against the recurrence which conditions on the block containing label one. In [check_reachable_scale.py](check_reachable_scale.py), \(P_n=\sum_{k=1}^n\binom{n-1}{k-1}t^{[k\ge j]}P_{n-k}\) generates the rows independently of the displayed coefficient extraction. For \(j=4,5,9\), every residue class, and each of two rational scaling arguments, all 108 scaled-row values and 36 exact anchor and prefactor comparisons agree. The [result](reachable-scale-result.json) records this run.

The ratio for \(C\) and \(B\) has a simple exact form. With \(N=n-(j-1)=jM+b,\ r=j-1,\ (N)_{\underline r}=N!/(N-r)!\), it is
\[
 \frac{D_{N-r}}{D_N}=
 \begin{cases}
 -1,&b<j-1,\\+1,&b=j-1
 \end{cases}
 \frac{(j+1)^r}{M^r(N)_{\underline r}}\,u^r .
\]
When the two quotients of the row indices by \(j\) differ, the factor \((-M)^{-1}M!/(M-1)!\) is exactly \(-1\). Otherwise it is \(1\). This gives both the sign and the constant of \(e_M\) in the proof. At \(1\le b\le j-2\) the two outside row prefactors have equal sign; at \(b=0,j-1\) they have opposite signs. Schubr's actual Lemma 2.4 uses precisely \(G_s(u)=\sum_{l\ge0}(-1)^lu^{jl+s}/(jl+s)!\) and gives the stated cyclic order. The phase-nine normalization derives this common limit from the unordered coefficient EGF. [Schubr, §2.5, Lemma 2.4](https://research.luminaryoddities.org/interlacing-windows-ordered-set-partitions-large-blocks/v/1/files/Ordered_Set_Partitions_Interlacing_Windows.pdf)

For \(b=j-1\), multiplying the exact anchor by \(u M^{j-3}/D_N\) and setting \(u=M^{-(j-3)/j}v\) leaves \(v^j/(j-1)!-dL((j+1)/j)^{j-1}\), \(L=j!/(j+1)^j\). Local uniform convergence after factoring \(u^{j-1}\) is available from the positive Taylor-coefficient bound. The two-sided estimate for \(u^j\) confines *every* candidate in the small positive interval to a compact positive \(v\)-range; uniqueness of the positive simple root of the limiting polynomial and Rouché then give exactly one real escaping anchor. Its coefficient in \(t\) is \(-[j/(j+1)]^{j-1}/[d(j-1)!]\), at scale \(M^{2j-2}\). As an independent consistency check, at this residue the degrees of \(B,C\) both equal \(M\), and their top-coefficient ratio is
\[
 \frac{[t^M]B}{[t^M]C}
  =(jM+j-1)_{\underline{j-1}}\,[z^{j-1}]e^{S(z)}T(z)^M
  \sim \frac{[j/(j+1)]^{j-1}}{(j-1)!}\,M^{2j-2}.
\]
This is the same balance between the top term of \(B\) and \(dtC\). In all other residues \(e_M<0\) and both scaled rows remain positive for \(u\) near zero after removing their known powers; no extra leftmost root can occur. The monotone map \(u\mapsto -L M^{j+1}/u^j\) orders the positive \(u\)-roots from the far left, so exclusion near zero is essential to the fixed-rank-from-the-left statement. I found no sign or power discrepancy. The argument covers a fixed number of extreme anchors as \(n\) grows.

I also reviewed [the extension uniform in every \(d>0\)](../elementary/moving-anchors.md). On each candidate interval the next section \(G_c\) moves monotonically from a simple extremum to a simple zero. Its second derivative has the opposite sign to \(G_c\) throughout, since \(G_c''\) is a signed \(G_a\) with no zero in the interval. At the wraps \(G''_1=-G_{j-1}\) and \(G''_0=-G_{j-2}\). The derivative numerator of \(uG'_c/G_c\) at a nonzero left endpoint is \(uG_cG_c''<0\), while at the pole it is \(-u(G'_c)^2<0\). Compact convergence of the row derivatives therefore extends strict monotonicity to the moving finite-row intervals, all the way to the corresponding endpoints. At the leftmost exceptional endpoint \(x=u^j\) gives \(Q_M=-xL_M(x)\) with \(L_M(0)\) uniformly positive. On the complementary intervals the sign of \(Q_M\) rules out extra negative roots. This certifies the monotonicity in \(d\) simultaneously even as a root approaches an endpoint for vanishing or diverging \(d\). The crossover and the \(1/d\) factor in the escaping-root asymptotic follow from (1) with the same exact factorial ratio checked above.
