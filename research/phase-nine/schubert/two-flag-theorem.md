# Two tall Schubert columns at every rank

**Theorem.** Let \(n\ge3\), \(2\le H\le K<n\), and suppose \(H,K\in\{n-3,n-2,n-1\}\). The board \(1^p,2^q,H,K\), with arbitrary finite nonnegative weights on all columns, has \(n\) simple negative \(Z\)-zeros. At a positive Jacobi node nonzero weights give the same strict outward node signs as in the single-column theorem. Setting one long-column weight to zero also proves the all-rank single-column slice \(H=n-3\).

This covers six ordered choices of the two height deficits. Independent weights allow unequal long-column weights even when their heights agree. The proof separates the extreme Jacobi node from the rest of the spectrum before testing a polynomial sign. An example below shows why that separation matters.

## The mixed prefix for any two heights

Write \(F_{l,S}\) for the length-\(l\) excursion sum constrained at every time in \(S\); write \(A_l=F_{l,\varnothing}\). For an old row set \(S=\varnothing,\{1\},\{2\},\{1,2\}\), put \(s=\max S\), using zero for the empty set. The mixed coefficient when both long columns are chosen is
\[
 M_{n,S,H,K}=\sum_{\substack{s<j\le H\\j<k\le K}}
 \left(F_{n,S}-F_{j,S} A_{n-j}-F_{k,S} A_{n-k}
                     +F_{j,S} A_{k-j} A_{n-k}\right).                    \tag{1}
\]
This is inclusion–exclusion at the two additional marked times. Each excursion touching zero at specified cuts is a product of independent consecutive pieces. In the board polynomial the four tall-pair groups are
\(M_\varnothing,M_{\{1\}},M_{\{1\}}+M_{\{2\}},M_{\{1,2\}}\).
Their short-column factors are respectively \(1,P,Q,U\) in the phase-eight notation; each entire group also has the common product of the two long-column weights. The empty, single-long and both-long choices partition the rook placements. Formula (1) holds without any restriction on \(H,K\).

## A complete triangle and finite edge corrections

Let \(A(v)=\sum_{i\ge0}A_iv^i\). Write
\[
 G_S(v)=\sum_{i>s} F_{i,S}v^i=p_S(v)A(v)-q_S(v).
\]
With \(r\) the Jacobi variable, \(y=(r^2-1)/4,\ b=r^2+y\), the pairs \((p_S,q_S)\) for the four masks listed above are
\[
 (1,1),\qquad (1-rv,1),\qquad(1-bv^2,1+rv),\qquad(1-rv-yv^2,1).
\]
These follow by one or two cuts before time three. Since each of the two new cut segments has positive length, the complete-triangle identities are
\[
\begin{split}
 T_{l,S,l-1}&=[v^l]\big((l-s)G_S-G_S A\big),\\
 M_{n,S,n-1,n-1}&=[v^n]\left(\binom{n-s}2G_S-(n-s)G_S A+G_S A^2\right).
\end{split}                                                              \tag{2}
\]
For the second formula the two single cuts in (1) jointly have weight \(n-s-2\) at each admissible cut. The two factors for lengths after the first cut in the three-piece term are \(A-1\); expanding gives (2).

To form \(M_{n,S,H,K}\), remove from the complete triangle every last cut \(k>K\). Its exact contribution is
\[
 T_{n,S,k-1}-A_{n-k}T_{k,S,k-1}.
\]
Then remove the finitely many individual pairs \(H<j<k\le K\) using (1). Each single prefix \(T_{n,S,h}\) is its full value from (2) less the terms \(F_{n,S}-F_{j,S}A_{n-j}\) at \(h<j<n\). When \(H,K\ge n-3\), all these removed individual terms involve only index shifts of bounded size.

At a positive node \(r\) normalize every high-index coefficient by \(A_{n-1}(r)\). Starting from values 1 and 0 at indices \(n-1,n\), apply the Jacobi three-term recurrence in both directions. For the coefficients \(K_i=[v^i]A^2,\ E_i=[v^i]A^3\), the first-return equation gives
\[
 yK_i=A_{i+2}-rA_{i+1},\qquad yE_i=K_{i+2}-A_{i+2}-rK_{i+1}.
\]
Together with (1) and (2), these express each negative group divided by \(R=rA_{n-1}(r)\) as a rational polynomial quotient in \(n\) and \(d=n(n+3)(1-r^2)\). The generating function identities precede the use of node relations; the normalization is applied only to coefficients near \(n\). Low-index factors like \(A_{n-k}\) retain their ordinary values.

## A spectral gap at finite rank

Put \(\Lambda=n(n+3)\). For every \(n\ge20\), the smallest value \(d_1\) over positive Jacobi nodes lies in \((13,15)\); every other value lies in \((30,\Lambda)\).

To see this, let \(Y(t)=A_n(\sqrt{1-t/\Lambda})\). Its Taylor coefficients \(a_j\), with \(a_0=1\), obey
\[
 a_j=-\frac{\Lambda-(j-1)(4j+2)}{4j(j+1)\Lambda}a_{j-1}.
\]
This follows by inserting the substitution in the Jacobi equation. In the logarithmic derivative \(-Y'/Y=\sum_{k\ge1}S_k t^{k-1}\), we have
\(S_k=\sum_i d_i^{-k}+(n\bmod2)/(2\Lambda^k)\). The first four sums from the recurrence are
\[
 S_1=\frac18,\quad S_2=\frac{\Lambda+20}{192\Lambda},\quad
 S_3=\frac{\Lambda^2+22\Lambda+280}{3072\Lambda^2},\quad
 S_4=\frac{\Lambda^3+28\Lambda^2+367\Lambda+3780}{46080\Lambda^3}.
\]
All atoms in these inverse moments are positive, including the possible half atom at \(\Lambda\). Thus \(d_1\le S_3/S_4<15\), where \(15S_4-S_3=(2\Lambda^2+29\Lambda+1260)/(1024\Lambda^3)>0\). Since \(\Lambda\ge460\), \(S_2\le1/184\) gives \(d_1\ge\sqrt{184}>13\). For each other node \(d_i^{-2}\le S_2-d_1^{-2}<1/184-1/225<1/900\). This proves the gap.

It is essential for the complete mixed triangle: at the off-node point \(n=100,\ d=20\), its \(S=\{1\}\) quotient is exactly \(-9377/4823\). The large-rank limit of that quotient divided by \(n^2\), holding \(d\) fixed in its rational expression, is \((d-16)(d-24)/(2d^2)\). This gives a whole open off-node interval with the wrong sign. The actual nodes bypass it.

## Exact positivity and root count

The symbolic checker `check_two_flags.py` builds the four quotients at each of three single heights and each of six double flags. For \(n\ge20\) it certifies the denominators positive by expansion in \(m=n-20,\ d\). For each numerator \(P(n,d)\) of \(d\)-degree \(D\), set \((l,h)=(13,15)\) and \((30,n(n+3))\). In each case the polynomial
\[
 (1+t)^D P\!\left(20+m,\frac{l+ht}{1+t}\right)
\]
is expanded exactly in \(m,t\), also substituting \(n=20+m\) in \(h\). Every nonzero coefficient is positive. At \(m=0\) both the constant and the coefficient of \(t^D\) are positive. This proves strict positivity including both endpoints of both intervals for all \(m\ge0\). The 36 rational quotients yield 72 polynomial checks with 3,186 positive integer coefficients. For \(3\le n\le19\) the verifier restarts from the original finite sum (1), forms the exact polynomial \(-R M\), reduces it modulo \(A_n\), isolates all 89 positive Jacobi nodes over the rationals, and checks 3,111 strict signs including the single prefixes. The 18 structurally absent groups are checked separately.

The original short-board groups are positive and every available long group has the required sign. If at least one weight is positive, the coefficient for that single column already gives strictness. The ordinary alternating-node and parity argument counts all \(n\) simple roots; all-zero weights give the Jacobi polynomial itself. The replay requires Python and SymPy. The execution output is `two-flags-result.json`.
