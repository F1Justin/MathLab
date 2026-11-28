# Strict outward motion of the extreme Schubert zeros under every row extension

Let a positive partition of rank \(n\) be extended by one positive part, and use the [Schubert Motzkin–rook formula](https://www.symmetricfunctions.com/schubertMatroidZ.htm). For every sufficiently large \(n\), uniformly over both the original partition and every admissible new part, the nearest zero to zero of the new \(Z\)-polynomial lies strictly between the nearest zero of the old polynomial and zero. These two roots are simple and negative. No other zero of the new row has as small a modulus as the old extreme root. By reciprocity the largest root in modulus also moves strictly outwards. In particular the sign of Alexandersson's \(Q_{n+1}=(Z_{n+1}-(1+t)Z_n)/t\) at the nearest old root is strictly positive.

For boards with \(h=o(n)\) occupied rows, every fixed number of the extreme root ranks of the two \(Z\)'s strictly interlace at both ends. The corresponding extreme roots of \(Q_{n+1}\) are also simple negative and interlace the old \(Z_n\). The limiting displacement formula below gives the direction even when roots of both \(Z\)'s approach the same scaled point. The proof uses the [extreme-zero and Bessel theorem](uniform_extreme_zeros.md) with the same notation.

## Root motion when the first gamma coefficient is large

In the variable \(u=t/(1+t)^2\) write \(\Delta\Gamma=\Gamma_{n+1}-\Gamma_n\), and \(\Delta\gamma_k=[u^k]\Delta\Gamma\). Its coefficient counts precisely the rook-decorated noncrossing \(k\)-arc matchings in the new board for which the vertex \(n+1\) is used. In fact a matching leaving that vertex unused cannot cover the new row time \(n\); all other available cells are the old ones. Thus \(\Delta\gamma_0=0\), \(\Delta\gamma_1\ge n>0\). Replacing all arcs by their outer endpoints keeps vertex \(n+1\) used and preserves the eligibility of all marked times. As in the companion proof this gives
\[
        0\le\Delta\gamma_k\le\Delta\gamma_1 C_k
                      \binom{n-1}{2k-2},\qquad k\ge1 .
\]
If \(\gamma_{n,1}/n^2\to\infty\), then the old extreme gamma root \(u_o\sim-1/\gamma_{n,1}\) satisfies \(\Delta\Gamma(u_o)=u_o\Delta\gamma_1(1+o(1))<0\). Applying the companion disk count also to the new row (whose first coefficient is at least that of the old row), precisely its nearest, simple negative root \(u_e\) can lie this close. The sign at zero is positive, so \(u_o<u_e<0\). On \([u_o,0]\) the coefficient bounds give \(\Gamma'_{n+1}(u)=\gamma_{n+1,1}(1+o(1))\) uniformly, by summing the differentiated majorant. Consequently
\[
         u_e-u_o\sim\frac{\Delta\gamma_1}{\gamma_{n,1}\gamma_{n+1,1}}.
\]
The analytic inverse \(t=u+O(u^2)\) preserves this equivalent and the order of the two small real roots. Its derivative tends to one uniformly on the interval in question.

## Comparing the two rows at a common scale

When \(h=o(n)\), the old board has an empty last row for all sufficiently large \(n\). The new board then only adds an empty row. An empty placement with endpoint \(n+1\) has \(C_k\binom{n}{2k-1}\) choices. For a nonempty placement with first marked row time \(s\), the number with that endpoint lies between \(s C_k\binom{n-h}{2k-2}\) and \(s C_k\binom{n-1}{2k-2}\): for the lower bound choose one endpoint in \([1,s]\), the last at \(n+1\), and all the rest in \([h+1,n]\). Every pairing covers the required times. These estimates and the companion coefficient majorant give locally uniform convergence. Specifically, if \(S/n\to\lambda<\infty\), without a common scalar normalization one has
\[
     \Gamma_n(v/n^2)\to P=F+2\lambda vF',\qquad
     n\Delta\Gamma(v/n^2)\to G=2vF'+\lambda(4v^2F''+2vF').
\]
The factor \((2k)(2k-1)\) arises from fixing both extreme endpoints. If \(\lambda=\infty\), divide both expressions by \(S/n\), and take \(P=2vF'\), \(G=4v^2F''+2vF'\). These convergences include derivatives on smaller disks.

At each negative zero \(y\) of \(P\) the sign is controlled quantitatively. For \(0<\lambda<\infty\), put \(T(v)=vF'(v)/F(v)=\sum_\ell v/(v+a_\ell)\) using the positive Bessel zero parameters of the companion proof. Then \(T(y)=-1/(2\lambda)\), \(P'(y)=2\lambda F(y)T'(y)\), and \(G(v)=2vP'(v)-2\lambda vF'(v)\). Direct substitution gives
\[
  \frac{G(y)}{2yP'(y)}=1-\frac{1}{4\lambda |y|T'(y)},\qquad
  |y|T'(y)=\frac1{2\lambda}+\sum_\ell\frac{y^2}{(y+a_\ell)^2}.
\]
The ratio is strictly between \(1/2\) and one. It equals one for \(\lambda=0\), and also for \(\lambda=\infty\) at its nonzero roots, by direct differentiation. Thus \(G(y)/P'(y)<0\) throughout.

Use the common scale \(v=n^2u\) in both rows. Near each such \(y\), the old and new roots \(v_o,v_e\) are unique, simple and real by the companion proof, because both full rows have the same local limit \(P\) under the stated common normalization. Evaluation at \(v_o\), followed by the real mean value theorem with the locally uniformly convergent derivatives of the new row, gives
\[
             n(v_e-v_o)\longrightarrow -G(y)/P'(y)>0 .
\]
Equivalently \(n^3(t_e-t_o)\) tends to the same positive constant in the original variable. If \(\lambda=\infty\), the exceptional nearest root tending to zero on the \(v\)-scale is treated by the high-\(\gamma_1\) argument: the exact first-coefficient formula gives \(\gamma_{n,1}\ge(n-h)S\). Distinct neighboring limit roots have a positive spacing on the \(v\)-scale. This proves the strict alternating order through every fixed number of extreme ranks, including both ends by reciprocity.

For the difference polynomial use \(Q_{n+1}(t)=(1+t)^{n-1}(\Delta\Gamma(u)/u)\). At the same scale its nonzero scalar normalizations converge to \(G(v)/v\). That entire function is a positive multiple of \(F'+a v F''\) with \(a=2\lambda/(1+\lambda)\in[0,2]\) (with \(a=2\) at infinity). The Bessel function derivative \(F'={}_0F_1(;3;v)/2\) has only simple negative zeros, as follows from the Bessel product of order two. The same logarithmic derivative argument as for \(F\) shows that \(G/v\) also has only simple negative zeros. The signs at consecutive negative zeros of \(P\) alternate by the displayed ratio. For \(\lambda=\infty\) the value \(G(v)/v\) at zero is \(2F'(0)>0\). On the negative interval between the first two finite consecutive negative old roots, and on each successive such interval, sign reversal gives at least one root of \(G/v\); exact uniqueness and the absence of an earlier root follow as below.

For finite \(\lambda>0\), denote the positive root magnitudes of \(F,F'\) by \(a_i,d_i\), respectively, with \(d_0=0\). They satisfy \(d_{i-1}<a_i<d_i\). The \(i\)-th root \(y_i\) of \(P\), ordered from zero, has \(d_{i-1}<|y_i|<a_i\). Indeed \(T\) decreases from zero to minus infinity as \(|v|\) increases from \(d_{i-1}\) to \(a_i\) on the negative axis. Likewise \(G/v\), a positive multiple of \(F'+a vF''\) with \(a>0\), has exactly one root with modulus in \((d_{i-1},d_i)\), by the logarithmic derivative argument applied to \(F'\). At \(y_i\), \(G(y_i)/y_i\) has the sign of \(P'(y_i)\), namely \((-1)^{i-1}\). At \(-d_i\), \(G(-d_i)/(-d_i)=4\lambda(-d_i)F''(-d_i)\) has the opposite sign since \(F''(-d_i)\) also has sign \((-1)^{i-1}\). The unique \(G/v\)-root in this interval lies after \(|y_i|\) and before the next old root. At \(\lambda=0\) the statement is the interlacing of \(F,F'\). At \(\lambda=\infty\) the old roots are zero and the roots of \(F'\), giving the same ordering directly from \(F'+2vF''\). The locally uniform limits and separation transfer this ordering to the finite extreme ranks.

Finally, along any sequence of unit-weight boards either a subsequence has \(h=o(n)\), or \(h\ge\epsilon n\) on a subsequence, in which case the first column alone gives \(\gamma_{n,1}\gg_\epsilon n^3\). A counterexample sequence has neither possible subsequence. This proves the uniform claim over all positive partitions and their extensions. At the nearest old root \(t_o\), \(Z_{n+1}(t_o)<0\), since exactly one new root lies closer to zero; therefore \(Q_{n+1}(t_o)>0\).
