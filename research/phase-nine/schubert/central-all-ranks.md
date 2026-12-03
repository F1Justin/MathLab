# All ranks and heights on the central Jacobi spectrum

**Theorem.** For every positive zero \(0<r\le1/2\) of \(A_n\), every allowed \(H<n\), and every present decorated group of \(1^p,2^q,H\), the grouped long-column node quotient is strictly positive. This removes the entire central interval from the remaining single-column problem.

Use the three grouped quotients and drifts of [the single-column theorem](large-rank-theorem.md). The [rank and height certificates](last-tenth.md) cover \(n\le256\) or \(H\le128\). Below \(n\ge257, H\ge129\). Write \(u=\sqrt{1-r^2}\), \(y=-u^2/4\), \(b=1-5u^2/4\), \(\alpha=(2n+1)/(n-1)\). Every drift exceeds \(0.49(H-2)>62\). We work throughout \(0\le r\le1/2\) when taking derivatives, so \(u\ge\sqrt3/2\).

## The orthonormal reverse recurrence

Put \(d_k=\sqrt{(k+1)(k+2)(2k+3)}\), \(p_k=d_k A_k\), and \(a_k=\sqrt{k(k+2)/[(2k+1)(2k+3)]}\). The normalized Jacobi recurrence is \(r p_k=a_{k+1}p_{k+1}+a_k p_{k-1}\). Set \(X_0=0,X_1=1\) and propagate this recurrence backwards from degree \(n\). At a node \(X_l=p_{n-l}/p_{n-1}\), hence \(V_l=A_{n-l}/A_{n-1}=\gamma_l X_l\), with increasing \(\gamma_l=d_{n-1}/d_{n-l}\). For \(1\le l\le n/2+2\),
\[
 1\le\gamma_l\le[n/(n-l+1)]^{3/2}<3,\qquad 0\le\gamma'_l<9/n,          \tag{1}
\]
where the prime in (1) treats \(l\) as a continuous variable. In fact the logarithmic derivative is half the sum of the reciprocals \((n-l+1)^{-1},(n-l+2)^{-1},(n-l+3/2)^{-1}\), and \(\gamma_l\le[2/(1-2/n)]^{3/2}<2.87\). For \(l\le n/2\) we have \(\gamma_l<2^{3/2}<2.83\).

For \(k=n-l\) put \(e_k=1/a_k-2,\ b_k=a_{k+1}/a_k-1\). The recurrence is
\[
 X_{l+1}=2rX_l-X_{l-1}+e_k rX_l-b_k X_{l-1}.
\]
Here \(0<b_k<7/n^3\), \(b_k\le e_k<3.2/n^2\) as long as \(k\ge n/2-2\). Indeed \(2a_k=\sqrt{1-q_k}\) with \(q_k=3/[(2k+1)(2k+3)]<3.05/n^2\) and \(q_k-q_{k+1}=12/[(2k+1)(2k+3)(2k+5)]\). These formulas give \(e_k<1.01q_k\) and \(b_k\le(q_k-q_{k+1})/[2(1-q_k)]\); \(b_k\le e_k\) follows also from \(a_{k+1}+a_k<1\).

With \(r=\cos\theta\), the state \(w_l=(rX_l-X_{l-1},uX_l)\) advances by \(\operatorname{Rot}(\theta)(I+C_l)\), where the first row of \(C_l\) is \((b_k,(e_k-b_k)r/u)\), and the second row is zero. Hence \(\|C_l\|\le2/n^2,\|\partial_\theta C_l\|\le4.4/n^2\). The free state is \((\cos l\theta,\sin l\theta)\) and \(w_1=(r,u)\). Write \(E_l=X_l-U_{l-1}(r)\), \(U_{l-1}=\sin(l\theta)/u\). Uniformly through \(l\le n/2+2\),
\[
 |E_l|\le2.4 l/n^2,\qquad |\partial_r E_l|\le(2.8l^2+8l)/n^2.           \tag{2}
\]
For detail, telescoping the free product marks one \(C\) in each summand; every partial product has norm at most \(\exp(2l/n^2)<1.005\). The state difference is at most \(2.01l/n^2\). In its derivative, the at most \(l\) rotations per marked term, including the initial vector, cost \(2.01 l^2/n^2\) altogether. Hitting the marked \(C\) costs \(1.005(4.4)l/n^2\). Hitting an unmarked \(C\) adds at most \(1.005(2)(4.4)l^2/n^4\). Thus the angular derivative is at most \((2.02l^2+4.5l)/n^2\). Divide the second coordinate by \(u\), using \(\partial_r=-\partial_\theta/u\), to obtain (2).

## Bounded free partial sums

Let \(S_D\) be the sum of one grouped mask \(D_j\) times \(U_{j-1}/r\), for \(2\le j\le D\). Then
\[
                         -7\le S_D\le10.                                \tag{3}
\]
Indeed the limiting sums in [the single-column theorem, §2](large-rank-theorem.md) give \(0\le u^2 Q_0^*(D)\le4\) and \(0\le u^2 D^*(D)\le5\), with \(D^*(D)=\sum_{j=2}^D A_{j-2}U_{j-1}/r\). The first bound follows from \(2b_1-b_2\le b_0<4\) for the decreasing convex sine coefficients there. Also \(|C_1^*(D)|\le4\): for \(D\le8\) use \((3/7)D\); for \(D\ge8\) use the decreasing bound \(8D/[\sqrt\pi u^3(D-1)^{3/2}]\) from [the short-prefix proof](short-prefix.md). The three sums are \(C_1^*\), \(C_1^*+Q_0^*-1-bD^*\), and \(C_1^*-yD^*\). Since \(-1/4\le b\le1/16\) these imply (3).

In the reflected orientation replace the reverse polynomials in the following three expressions by their free values \(V_i=U_{i-1}\):
\[
 W_l=V_l-rV_{l+1},\quad 2V_l-rV_{l+1}-bV_{l+2},\quad V_l-rV_{l+1}-yV_{l+2}.
\]
Write \(W_l^0\) for the resulting expression. For every \(D\),
\[
                 -5\le \sum_{l=1}^D A_l W_l^0/r\le13.                  \tag{4}
\]
The three building blocks are \(T_D=\sum_{l=1}^D A_l U_{l-1}/r=Q_0^*(D)\in[0,16/3]\), \(P_D=\sum_{l=1}^D A_l U_{l+1}/r=D^*(D+2)-2\in[-2,14/3]\), and \(L_D=\sum_{l=1}^D A_l U_l\). To bound \(L_D\), use the same binomial coefficients \(b_k\) as in the free-prefix proof, now for \(\sum_{l=0}^D\mathbb E(1-t+t e^{2i\theta})^l\). Taking the imaginary part after multiplying by \(e^{i\theta}\) and dividing by \(u\) gives
\[
 1+L_D=\sum_{m=0}^D(b_m-b_{m+1})\frac{\sin^2((m+1)\theta)}{u^2}
          \in[0,4/u^2],
\]
since the coefficients decrease, \(b_{D+1}=0\) and \(b_0<4\). Thus \(-1\le L_D\le13/3\). Inserting these intervals in \(T_D-L_D,\ 2T_D-L_D-bP_D,\ T_D-L_D-yP_D\) gives (4).

## The actual finite prefixes

For \(H\le n/2\) write \(V_j=\gamma_j(U_{j-1}+E_j)\). By Abel summation and (3), the free part of the grouped correction is at least \(-7\gamma_H-10(\gamma_H-\gamma_2)\ge-41\). For the error use the [central mask bounds](short-prefix.md), \(|D_j|\le7j^{-3/2}\) and \(|D'_j|\le9j^{-1/2}\). Either \(D_j\) or \(E_j\) is odd. Integrating the derivative of the odd factor from zero and using (2) bounds \(|D_j E_j/r|\le48\sqrt{j}/n^2\) for \(j\ge2\), since \(7(2.8+8/j)\le47.6\). After multiplying by \(\gamma_j\le3\), the sum is at most \(144 (n/2)^{3/2}/n^2<52/\sqrt n\). This is smaller than the drift margin above 41.

For \(H>n/2\), start from the full quotient at \(H=n-1\) and delete \(D=n-1-H<n/2\) rows. The full quotient minus its own constant drift is positive for \(n\ge257\) on the central interval. Indeed the [exact full formulas](last-tenth.md) give respectively
\[
 1-12n/(Eu^2),\quad 5+\alpha b-(36n+48)/(Eu^2),\quad 2+\alpha y-12n/(Eu^2),
 \qquad E=(n+3)(n+4).
\]
It therefore suffices to upper bound \(\sum_{l=1}^D A_l W_l/r\) by the drift at \(H\). The part with \(W_l=\gamma_l W_l^0\) is at most \(13\gamma_D+5(\gamma_D-1)<46\) by (4) and (1), with the empty sum understood separately.

For explicit bounds on the two remaining parts, write \(W_l=\sum_{i=0}^2 c_i V_{l+i}\) with coefficients from its definition. We have \(\sum |c_i|\le2.75,\ \sum|c_i'|\le2.25\). For \(F_l=\sum_i c_i\gamma_{l+i} E_{l+i}\), (1)–(2) give
\[
 |F_l|\le20(l+2)/n^2,\qquad |F_l'|\le[24(l+2)^2+83(l+2)]/n^2.
\]
For \(G_l=\sum_i c_i(\gamma_{l+i}-\gamma_l)U_{l+i-1}\), the term at \(i=0\) vanishes. By (1) the weighted coefficients have absolute sum at most \((9/2+18/4)/n=9/n\) and their derivatives have absolute sum at most \((9+1.25\cdot18)/n<32/n\). Since \(|U_{i-1}|\le1/u\), \(|U'_{i-1}|\le i/u^2+r/u^3\),
\[
 |G_l|\le10.4/n,\qquad |G_l'|\le(12l+69)/n.
\]
Both \(F_l,G_l\) have parity \(l-1\). From the [central energy estimate](sturm-transfer.md), \(|A_l|\le4(l+1)^{-3/2},\ |A_l'|\le4(l+1)^{-1/2}\). Apply the derivative bound to the odd factor of each product. With \(v=l+1\), this gives
\[
 |A_l F_l/r|\le[96\sqrt v+524/\sqrt v+428/v^{3/2}]/n^2,
 \qquad |A_l G_l/r|\le[48/\sqrt v+228/v^{3/2}]/n.
\]
For \(1\le l\le D\) the sums of \(\sqrt v,1/\sqrt v,1/v^{3/2}\) are bounded by \(0.356 n^{3/2},\sqrt{2n},2\), respectively. Consequently the summed \(F\) error is below \(35/\sqrt n+742/n^{3/2}+856/n^2<2.5\), and the summed \(G\) error is below \(68/\sqrt n+456/n<6.1\). The total reflected correction is below \(46+2.5+6.1<55\). The positive drift exceeds 62 throughout. This proves the all-rank assertion.
