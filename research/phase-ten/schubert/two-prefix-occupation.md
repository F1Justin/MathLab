# Positive runs, two flag cutoffs, and reversal of the gamma likelihood ratio

For a length-\(n\) Motzkin excursion with \(p\ge1\) up steps let \(H\) be the number of positive interior vertices and \(C\) their number of runs. Conditional on \(p,H=h\),
\[
        C-1\ \sim\ \operatorname{Hypergeom}(n-p-1,\ n-h-1,\ p-1),       \tag{1}
\]
where the arguments are the population size, success count and number drawn. The formulas below give the joint occupancy of any two nested prefixes and the gamma polynomial for arbitrarily many ordered columns of either height. For the two heights \(1,2\) an exact switch shows that the full-height likelihood order can reverse in every rank \(n\ge4\).

## A distribution for the whole positive set

Condition also on \(C=c\). For ordered positive-run lengths \(\ell_i\ge1,\ \sum_{i=1}^c\ell_i=h\), their joint mass is proportional to
\[
           [u^{p-c}]\prod_{i=1}^c M_{\ell_i-1}(u),\qquad
           M_m(u)=\sum_k\binom m{2k}\operatorname{Cat}_k u^k .
                                                                     \tag{2}
\]
Independently, the lengths of the \(c+1\) zero gaps between and outside the runs, after subtracting one mandatory zero from each internal gap, are a uniform weak composition of \(n-h-c\). These choices determine the whole subset of positive vertices.

Indeed a run of \(\ell_i\) positive vertices starts with one up and ends with one down. Lowering its middle path by one gives an ordinary excursion of length \(\ell_i-1\). The other steps travel along level zero. There are \(\binom{n-h}{c}\) possible zero-gap compositions. With \(M(z)=\sum_m M_m(u)z^m=1+zM+uz^2M^2\), the sum of (2) over the positive-run compositions is
\[
 [u^{p-c}z^{h-c}]M(z)^c
   =\frac{c}{h}[u^{p-c}v^{h-c}](1+v+uv^2)^h
   =\frac{c(h-1)!}{p!(p-c)!(h+c-2p)!},
 \]
where an inadmissible factorial means zero. Thus the dependence on \(c\), after fixing \(p,h\), is proportional to \(\binom{n-h-1}{c-1}\binom{h-p}{p-c}\). Vandermonde gives (1). Summing over \(c\) before normalization recovers the second-largest-subset statistic for \(H\). [Full-height occupation law](full-columns-total-positivity.md)

There is a finite sampling description for (2). Choose a uniformly random word of length \(h\) having \(p\) letters \(-1\), \(h+c-2p\) letters zero, and \(p-c\) letters \(+1\), conditional on first reaching \(-c\) at the last letter. Its successive hitting times of \(-1,\ldots,-c\) give the ends of the \(c\) positive runs in the concatenated run coordinate. Each intervening word drops its last \(-1\) to become an ordinary Motzkin excursion. This proves the sampling assertion by bijection, including horizontal-free configurations.

## Two arbitrary prefixes in one algebraic series

Let \(0\le a\le b\le n\). Write \(U\) for the number of positive arrivals at times \(1,\ldots,a\) and \(V\) for those at times \(a+1,\ldots,b\). Time \(n\) can be included because the final height is zero. For indeterminates \(q_1,q_2\), the polynomial summing \(u^p q_1^U q_2^V\) over all excursions of these lengths is \([z_1^a z_2^{b-a}z_3^{n-b}]\mathcal F\). Define \(\lambda_1=q_1z_1,\lambda_2=q_2z_2,\lambda_3=z_3\), \(A(\lambda)=M(\lambda)\), \(D_i=1-z_i(1-q_i)(A(\lambda_i)-1)/\lambda_i\). With brackets denoting divided differences in their displayed nodes, one has
\[
\mathcal F=\frac1{D_1}
\left\{[\lambda_1,\lambda_2,\lambda_3](z^2 A(z))
+\frac{z_2(1-q_2)}{D_2}
       [\lambda_1,\lambda_2]A(z)\,
       [\lambda_2,\lambda_3](zA(z))\right\}.                           \tag{3}
\]
All apparent equal-node poles are removable. The series \((A(\lambda)-1)/\lambda\) also has a well-defined constant term when a mark vanishes. Extracting \([u^p]\) and dividing by \(\binom n{2p}\operatorname{Cat}_p\) gives the conditional joint law. The cumulative pair \((U,U+V)\) has joint generating function obtained by setting \(q_1=xy,\ q_2=y\).

To verify (3), index an infinite matrix \(T\) by nonnegative heights. Set its diagonal and subdiagonal to one and its superdiagonal to \(u\). All products are interpreted as formal power series, with finite path sums in every fixed total degree. Let \(e_0\) denote the ground-level vector and \(P=e_0e_0^T\). A step with weight \(q\) on positive arrivals has matrix \(T(qI+(1-q)P)\). Write \(S_i=(I-\lambda_i T)^{-1}\). Then \(e_0^TS_i e_0=A(\lambda_i)\) and \(e_0^T S_i T e_0=(A(\lambda_i)-1)/\lambda_i\). For either marked segment its resolvent is
\[
 R_i=S_i+\frac{z_i(1-q_i)}{D_i}S_i T e_0 e_0^T S_i.
 \]
This follows by direct multiplication. In particular \(e_0^T R_1=e_0^TS_1/D_1\). The three-segment sum is \(e_0^T R_1 R_2 S_3 e_0\). The unmarked product \(S_1S_2S_3\) gives the first divided difference of order two in (3), because its coefficient at \(\lambda_1^i\lambda_2^k\lambda_3^\ell\) is \(M_{i+k+\ell}\). The two factors \(e_0^T S_1 S_2 T e_0\) and \(e_0^TS_2S_3e_0\) give the two divided differences of order one.

For \(m\) specified columns of height \(a\) followed by \(l\) of height \(b\), given \(U,V\) the number of placements is
\[
                 \sum_{k=m}^{m+l}\binom Uk\binom V{m+l-k}.              \tag{4}
\]
The ordered rows of the first \(m\) rooks must lie in the first prefix. Thus a selected row set has at least \(m\) entries there, and its division between columns is then unique. Formula (4) is the corresponding sum of coefficients in the joint polynomial at \(q_1=1+y,\ q_2=1+z\). Summing these expected counts against the two elementary symmetric weight polynomials yields the board gamma coefficients for independent weights within both groups.

## Exact reversal for heights one and two

Give one height-one column weight \(a\ge0\), and one height-two column weight \(b\ge0\). Write \(M_{n,p}=\binom n{2p}\operatorname{Cat}_p\). For \(1\le p\le\lfloor n/2\rfloor\),
\[
 \frac{\gamma_p(a,b)}{M_{n,p}}=1+a X_p+bY_p+ab Z_p,\qquad
 X_p=\frac{2p}{n},\quad Y_p=\frac{p(6n-5p-5)}{n(n-1)},\quad
 Z_p=\frac{p(2n-p-3)}{n(n-1)}.                                       \tag{5}
\]
To see this, the \(2p\) nonhorizontal positions are a uniform subset and their skeleton is an independent uniform Dyck excursion. A nonhorizontal first step is up. Conditional on the first two being nonhorizontal, their type is \(UU\) with probability \(1-\operatorname{Cat}_{p-1}/\operatorname{Cat}_p=3(p-1)/(2(2p-1))\). The first time is positive with probability \(X_p\), the second with probability \(p(4n-5p-3)/(n(n-1))\); their sum is \(Y_p\). Both are positive with probability \(Z_p\), yielding (5) by (4). In particular
\[
 \Pr(\text{second time positive}\mid\text{first time positive},p)
                      =\frac{2n-p-3}{2(n-1)}
 \]
strictly *decreases* in \(p\).

For adjacent positive ranks \(p,p+1\), the derivative in \(b\) of \(\gamma_{p+1}/\gamma_p\) has the sign of
\[
           6n-10-10p+a(2n-4-2p)-\frac{2a}{n}p(p+1)(5+a).             \tag{6}
\]
This follows by taking the two-by-two determinant of the constant and linear \(b\)-coefficients in (5). Formula (6) is independent of \(b\). Its constant term is strictly positive since \(n\ge2p+2\); its quadratic coefficient is strictly negative. It has exactly one positive zero in \(a\), and every larger first-column weight reverses the likelihood comparison. In rank four, for example, \(\gamma_1=6+3a+7b+2ab,\ \gamma_2=2+2a+3b+ab\), and the determinant is \((1-a)(a+4)\).

Even unit weights reverse the comparison in arbitrarily large ranks. For the highest adjacent comparison \(p=\lfloor n/2\rfloor-1\), substitution of \(a=1\) gives \(2-2p\) when \(n=2p+2\), and \((-4p^2+20p+30)/(2p+3)\) when \(n=2p+3\). Thus it is strictly negative for every even \(n\ge6\) and every odd \(n\ge17\). In these ranks the ratio of the whole gamma polynomial after adding a unit height-two column to the board with one unit height-one column, divided by the old polynomial, strictly increases near zero and strictly decreases for sufficiently large positive argument. The first sign comes from the strictly increased \(p=1\) coefficient and the unchanged constant; the leading derivative cross term has the sign of the highest adjacent comparison. This obstructs extending full-height likelihood monotonicity to arbitrary genuine prefixes. It is compatible with the proved real-rootedness on boards involving the two short heights.

## Which fixed second heights can reverse the dense edge?

Take a first column of height one and weight \(a\), and a second column of fixed height \(k\ge2\). Write \(I\) for positivity at time one and \(X\) for the number of positive times through \(k\). The relative gain per unit of the second weight at \(p\) is
\[
       L_p=\frac{\mathbb E_p X+a\mathbb E_p[I(X-1)]}{1+a\mathbb E_p I}.
\]
For \(p=\lfloor n/2\rfloor\) and \(v=1/(1+a)\), as \(n\to\infty\) in either parity,
\[
 \frac n2(L_p-L_{p-1})
   =\sum_{i=1}^{k-1}r_i-(k-1+v)r_k+v^2+O_k(n^{-1}),\qquad
 r_{2s}=\operatorname{Cat}_s/4^s,\quad r_{2s+1}=0.                    \tag{7}
\]
The error is uniform for \(a\ge0\). Thus the dense-edge limiting coefficient is strictly positive for every first-column weight when \(k\) is odd or \(k\ge8\). Exactly the three fixed heights \(k=2,4,6\) can reverse this edge in the limit. For each of them there is one positive limiting threshold in \(a\). Specifically with \(k=2s,\ d_s=\operatorname{Cat}_s/4^s\), the zero lies at
\[
       v_*=(d_s+\sqrt{d_s^2+4((4s+1)d_s-1)})/2,\qquad
       a_*=1/v_*-1;
\]
the comparison reverses at each fixed \(a>a_*\) for all sufficiently large \(n\). This classifies the leading dense-edge sign, leaving the finite-size correction at equality unspecified.

For the proof use first a pure Dyck skeleton of semilength \(p\) and let \(X^0\) count its positive times through \(k\). Its zero probability at time \(2s\) is \(\operatorname{Cat}_s\operatorname{Cat}_{p-s}/\operatorname{Cat}_p=r_{2s}+O_k(1/n)\). Changing \(p\) by one alters this ratio by \(O_k(n^{-2})\), from the fixed product of the consecutive Catalan quotients. After inserting \(f\) uniform horizontal steps, with \(f\in\{0,1,2,3\}\), there is a single flat at any specified early position \(h\le k\) with probability \(f/n+O_k(n^{-2})\), and two early flats have probability \(O_k(n^{-2})\). A flat at \(h\) changes \(X^0\) by the positivity indicator at \(h-1\) minus the one at \(k\). It erases \(I\) exactly when \(h=1\).

In passing from rank \(p\) to \(p-1\) the number of flats increases by two. Put \(S=\sum_{i=1}^{k-1}r_i\), \(r=r_k\), and \(A_0=k-S-r\), the limiting baseline mean. The leading changes, in units of \(2/n\), in \(\mathbb E X,\ \mathbb E I,\ \mathbb E[I(X-1)]\) are respectively
\[
                kr-1-S,\qquad -1,\qquad (k-1)r-S-(A_0-1).
\]
The omitted changes are \(O_k(n^{-2})\) before rescaling. Substitution into the ratio gives (7), using baseline \(L_p=A_0-a/(1+a)+O_k(1/n)\). Dividing numerator and denominator by \(1+a\) makes the error uniform in \(a\), since the scaled denominator is \(1+O_k(1/n)\).

For odd \(k\ge3\), \(r_k=0\) and \(S>0\). For \(k=2s\), the identity \(\sum_{h=0}^{s-1}d_h=2-2(s+1)d_s\) follows immediately by induction on the Catalan quotient. The limiting expression in (7) is \(1-(4s+1+v)d_s+v^2\). At \(s=1,2,3\), it is negative at zero and positive at one. For \(s\ge4\), \((4s+1)d_s\) decreases by the same Catalan quotient, and \(v^2-vd_s\ge-d_s^2/4\); already \(1-17d_4-d_4^2/4>0\) with \(d_4=14/256\). This proves the classification.
