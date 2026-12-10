# Adjacent interlacing for two columns near full height

**Theorem.** There are absolute constants \(N\) and \(\eta>0\) with the following property. For every \(n\ge N\), a rank-\(n\) board consisting of two columns of heights \((1-\eta)n\le H\le K<n\) strictly interlaces every admissible last-row extension. The two rows have simple negative \(Z\)-zeros, and \([Z_{n+1}(t)-(1+t)Z_n(t)]/t\) strictly interlaces the smaller row. Each selected column set can carry an arbitrary finite nonnegative weight, shared across its feasible placements and the two ranks. In particular this includes arbitrary independent column weights.

The heights can have a deficit proportional to \(n\). The constants \(N,\eta\) are existential. The proof uses cancellation of the terms omitted from the full board across the adjacent ranks, and an explicit determinant for the bounded-angle Bessel comparison. When both old columns have height \(n-1\), the conclusion holds for all ranks. [Full-height theorem](two-full-columns-row-extension.md)

## The full boards and the size of a cut

Write \(x=\cos\theta\in[0,1)\), \(u=\sin\theta\), \(a=e^{i\theta}\), \(A_m=A_m^{(1)}\), where \(A_m^{(\alpha)}\) is the Jacobi polynomial of parameter \((\alpha,\alpha)\) normalized at one. Put \(D_m=u A'_m/m\) and \(U_m=A_m+iD_m\). In an amplitude representation a polynomial evaluated at \(x\) has the form \(\Re(U_m\overline C)\). We use the basis of the larger rank \(m=n+1\) for both rows.

Let \(s\) be the sum of the two singleton-selection weights and let \(r\) be the pair-selection weight. By the [full-column identities](two-full-columns-row-extension.md#full-column-summation-and-the-last-row), the full board polynomial at rank \(k\) is
\[
 F_k^\mathrm{full}
   =L_k A_k -(s(k+1)+r(k+1)^2)A_k^{(2)}
             +r(k+1)(k+2)A_k^{(3)}/2,\qquad
 L_k=1+s(k+1)+rk(k+1)/2.
\]
Normalize both the smaller and larger row by the same positive factor \(L_n\). Then \(L_{n+1}/L_n=1+O(1/n)\) uniformly in the weights.

We will use estimates along sequences with \(\nu=nu\ge1\), \(n\to\infty\), and \(D=n-H+1=o(n)\). Constants in the estimates are absolute once \(D\le n/4\) and \(n\) is sufficiently large. The same cut bounds apply to both ranks because each column height increases by at most one. The backwards Jacobi transfer from \(k\) to \(k-d\) with \(k\in\{n,n+1\}\) and \(0\le d\le D\) has bounded norm. Its difference from the identity is \(O(d(u+1/n))=O(du)\). Indeed each step is a rotation by \(-\theta\) followed by a stretch bounded by \(1+3/(k-d)\), and the product of stretch norms is bounded when \(D\le n/4\). The same conclusion holds for a nearby starting rank. For the regular Jacobi values, the semicircle representation gives
\[
 |A_j|,|D_j|\le1,\qquad
 |1-A_j|\le 2ju,\qquad |aA_j-A_{j-1}|\le2u\quad(j\ge1).
\]
For the last bound use \(A_{j-1}=xA_j+u D_j\). The derivative bound for \(D_j\) follows by differentiating the semicircle representation in \(\theta\) and bounding the derivative of \(x+iu v\) by one for \(|v|\le1\).

We also record the adjacent comparison for the full rows. In its own rank-\(k\) basis the vector for \(F_k^\mathrm{full}/L_k\) is \((1,0)+O(1/\nu)\), and the consecutive difference between these own-basis vectors is \(O(1/n)\). To check the estimates, the normalized Gegenbauer raising identity gives
\[
 A_k^{(2)}=\frac{4}{(k+3)(k+4)}(k+3+x\partial_x)A_k,\qquad
 A_k^{(3)}=\frac{6}{(k+5)(k+6)}(k+5+x\partial_x)A_k^{(2)}.
\]
Use \(A_k'=kD_k/u\) and \(u^2 A_k''=4x A_k'-k(k+3)A_k\). The amplitude coefficients are \(O(1/\nu)\) for \(A_k^{(2)}\) and \(O(1/\nu^2)\) for \(A_k^{(3)}\). Each of the finitely many rational functions of \(k\) times a power of \(u^{-1}\) changes by at most \(O(1/n)\) times its stated bound from \(k=n\) to \(n+1\). The positive row factors divided by \(L_k\) are bounded with consecutive changes \(O(1/n)\) as well. Finally,
\[
 U_{n+1}=a\big(A_n+i\,nD_n/(n+3)\big).
\]
It follows that the amplitudes \(C^\mathrm{full},V^\mathrm{full}\) of the larger and smaller full rows in the common larger basis, after division by \(L_n\), satisfy
\[
 C^\mathrm{full}=1+O(1/\nu),\qquad V^\mathrm{full}-a C^\mathrm{full}=O(1/n).
 \tag{1}
\]
The same comparison for the two full singleton groups \(C_{k,1}=(k+1)(A_k-A_k^{(2)})\), without division by \(L_n\), gives an \(O(1)\) consecutive difference after the rotation \(a\). Each full singleton group at a rank within \(D\) of \(n\) has amplitude \(O(n)\) in the larger basis.

## Cancellation of the omitted cuts

Let \(R_k\) be the difference between the full and the given board polynomial at rank \(k\). For singletons, this omits the cut times above each column's height. For pairs it omits
\[
 j>K_k\quad(i<j), \qquad H_k<i<j\le K_k ,
\]
where \(H_k,K_k\) are the two heights in rank \(k\). In the first family omitting a last mark \(j\) removes the entire group of earlier marks \(i<j\). In the second family both mark times lie within \(D\) of the end. The same formulas hold if the two columns have equal heights.

Here and below \(V-aC\) refers to the difference of a smaller-rank group's amplitude and \(a\) times its larger-rank counterpart. For a shared omitted singleton \(i\), use \(F_{k,\{i\}}=A_k-A_i A_{k-i}\). The \(A_k\) parts cancel exactly in the common basis, and the \(A_i\) part changes by multiplication by \(A_{n-i}-aA_{n+1-i}=O(u)\). Thus \(V-aC=O(u)\). An unshared omitted singleton \(i=k-d\) has amplitude \(O(du)\), because it compares the uncut value and the product \(A_{k-d}A_d\) using a near-identity transfer. There are at most two unshared times per physical column. Each of the \(O(D)\) omitted singleton amplitudes is individually bounded.

For the entire double-cut group with last mark \(j=k-d\), inclusion–exclusion gives the exact identity
\[
 S_{k,j}=\sum_{i<j}F_{k,\{i,j\}}
   =C_{k,1}-\sum_{i=j}^{k-1}F_{k,\{i\}}- A_{k-j} C_{j,1}.
 \tag{2}
\]
Its amplitude is \(O(n)\). In a rank-\(k\) basis the vectors for \(C_{k,1}\) and \(A_d C_{k-d,1}\) differ by \(O(ndu)\), using the variation of the raising coefficients across \(d\) ranks, the change \(O(d)\) of the rank factor, the \(O(du)\) transfer difference, and \(|1-A_d|=O(du)\). The remaining \(d\) singleton amplitudes total \(O(d^2 u)\). This gives the second bound \(O(ndu)\). Both bounds carry to the common basis.

For a shared last mark \(j\), the unmodified \(C_{k,1}\) parts in (2) have an \(O(1)\) difference after rotation. The short suffix of singletons contributes \(O((D+1)u)\), including the new singleton one step from the end. The scalar \(A_{k-j}\) changes against \(a\) by \(O(u)\) times the common \(O(n)\) amplitude of \(C_{j,1}\). Thus \(V-aC=O(nu)\) per shared last mark. The missing suffix contains \(O(D)\) such marks, and at most two become unshared. Their combined amplitude is \(O(nDu)\) by the bound \(O(ndu)\).

In the second family each pair has bounded amplitude. Indeed in
\[
 F_{k,\{i,j\}}=A_k-A_iA_{k-i}-(A_j-A_iA_{j-i})A_{k-j}
\]
the rank-\(k\) term and the two long factors \(A_i,A_j\) have bounded transfer amplitudes, and each short factor is bounded. For a shared pair the rank term cancels, while the factors \(A_{k-i},A_{k-j}\) change against the rotation by \(O(u)\). Thus \(V-aC=O(u)\). There are \(O(D^2)\) pairs and at most \(O(D)\) unshared pairs because each of \(H_k,K_k\) increases by at most one.

Write \(C^R,V^R\) for the amplitudes of the omissions in the common basis after division by \(L_n\). Summing the preceding bounds and using \(s/L_n\le1/(n+1)\), \(r/L_n\le2/(n(n+1))\) gives
\[
      |C^R|+|V^R|=O(D/n),\qquad |V^R-aC^R|=O((D/n)u).
 \tag{3}
\]
In the second bound the unshared pairs contribute \(O(D/n^2)\), which is covered by the displayed bound when \(\nu\ge1\). The estimates apply even if one or more weights vanish. The separate treatment of shared and unshared cuts gives the factor \(u\) in the adjacent error for a deficit \(o(n)\).

For \(\nu\to\infty\), equations (1) and (3) give the actual row amplitudes \(C=1+o(1)\), \(V=aC+o(u)\). Hence \(\operatorname{Im}(V\overline C)=u(1+o(1))>0\), excluding a common root.

## The bounded-angle limit

It remains to consider a sequence of common roots with \(\nu\) bounded. The [endpoint theorem](../../endpoint-comparison/schubert/endpoint-and-proportional-interlacing.md#a-deletion-on-paths-ending-with-a-descent) gives \(n\tan\theta>2\), even when the new row is nonempty. After taking a subsequence, \(n\theta\to T\) for a fixed \(T\ge2\). Since \(|U_{n+1}|\le\sqrt2\), (3) gives \(R_n/L_n=o(1)\) and \(n(R_{n+1}-R_n)/L_n=o(1)\). For the difference, use \(V^R-C^R=(V^R-aC^R)+(a-1)C^R\) and \(|a-1|\le2u\).

Write \(g_\alpha(T)=\alpha!(2/T)^\alpha J_\alpha(T)\). The Jacobi series of the [full-height proof](two-full-columns-row-extension.md#the-bounded-endpoint-comparison) gives \(A_n^{(\alpha)}(\cos\theta)\to g_\alpha(T)\), uniformly at bounded \(T\). Termwise differentiation there, or the exact divided-difference series in that proof, gives
\[
 n\big(A_{n+1}^{(\alpha)}(\cos\theta)-A_n^{(\alpha)}(\cos\theta)\big)
                      \longrightarrow T g_\alpha'(T).
\]
For the termwise bounds the normalized falling factorials have magnitude at most one in the active terms. The binomial normalization factor \(x^n\) tends to one, and its adjacent change multiplied by \(n\) vanishes at bounded \(T\).

Pass to a further subsequence so that
\[
 \left(\frac1{L_n},\frac{s(n+1)}{L_n},\frac{rn(n+1)}{2L_n}\right)\longrightarrow(c,p,q),
 \qquad c,p,q\ge0,\quad c+p+q=1.
\]
The limits of \(F_n^\mathrm{full}/L_n\) and \(n(F_{n+1}^\mathrm{full}-F_n^\mathrm{full})/L_n\) are, respectively,
\[
 \Psi=c g_1-p h_1-q h_2,\qquad
 Y=T\Psi'-p h_1-2q h_2,
 \quad h_1=g_2-g_1,\quad h_2=2g_2-g_1-g_3 .
 \tag{4}
\]
The last two terms in \(Y\) come from the relative increments of \((n+1)s\) and \(n(n+1)r/2\). Common roots of the original rows would give \(\Psi=Y=0\).

For \(0<T\le\sqrt{18}\), put \(w=T^2/4\). The Bessel recurrences give \(h_1=T^2g_3/24\), \(h_2=T^2(2g_3-g_4)/48\), and \(g_1'=-T g_2/4\). The alternating series give the bounds on \(0\le w\le9/2\)
\[
 \begin{split}
 g_2&\ge1-w/3+w^2/24-w^3/360>0,\\
 g_3&\ge1-w/4+w^2/40-w^3/720>0,\\
 2g_3-g_4&\ge1-3w/10+w^2/30-w^3/360>0 .
 \end{split}
\]
Each right-hand polynomial decreases on the interval and is positive at \(9/2\). Also \(g_1\) is positive through \(T=\sqrt{12}\) by its lower series through \(w^3\), and \(g_1(4)<0\) by its upper series through \(w^4\). Thus its first positive zero \(c_1\) is in \((\sqrt{12},4)\), and \(g_1\) is strictly decreasing through \(T=\sqrt{18}\).

Below \(c_1\) both ratios \(h_i/g_1\) increase strictly. Let \(c_j\) be the positive zeros of \(J_1\). The infinite product for \(J_1\) and the identity \(g_2=-4g_1'/T\) give the following formulas. [DLMF 10.21.15](https://dlmf.nist.gov/10.21.E15)
\[
 \frac{h_1}{g_1}=8T^2\sum_{j\ge1}\frac{1}{c_j^2(c_j^2-T^2)},\qquad
 \frac{h_2}{g_1}=1+8\sum_{j\ge1}\frac{2T^2-24}{c_j^2(c_j^2-T^2)} .
\]
Here \(8\sum c_j^{-2}=1\), by the coefficient of \(T^2\) in \(g_1\). The second formula uses \(g_3=24(g_2-g_1)/T^2\). Both derivatives in \(T^2\) are strictly positive since \(c_j^2>12\). Therefore \(\Psi=0\) below \(c_1\) forces \(\Psi'<0\) from the two increasing ratios, and \(Y<0\) by (4). On \([c_1,\sqrt{18}]\) the only possibility for \(\Psi=0\) is \(T=c_1,\ p=q=0,\ c=1\), for which \(Y=Tg_1'<0\).

For \(T\ge\sqrt{18}\), set \(X=T^2/24\) and \(B_T=Tg_3'/6\). The identities \(g_2=g_3+B_T,\ g_1=(1-X)g_3+B_T\) and the equation \(g_3''+7g_3'/T+g_3=0\) put (4) in the form
\[
 \Psi=(c-X)g_3+(c-q)B_T,\qquad
 Y=-3X(1+c-q)g_3+(4q-6X)B_T .
\]
The determinant of these two coefficient rows is
\[
 6X^2+X[-3c-7q+3(c-q)^2]+4cq.
\]
For \(X\ge3/4\) its derivative in \(X\) is at least \(12X-7>0\). At \(X=3/4\) write \(v=c+q,\ z=q-c\), so the expression is \(6X^2-5Xv-2Xz+v^2+(3X-1)z^2\). It decreases with \(v\) on \([0,1]\). Substituting \(v=1\) and minimizing over all real \(z\) gives \(7/40>0\). Since \(g_3,g'_3\) never vanish together at \(T>0\), no common zero in (4) is possible there either.

## Uniformity and strict root order

The two frequency regimes exclude every sequence of common roots with \(n-H=o(n)\). At the center \(x=0\) the even row is nonzero by the common sign of the surviving Motzkin terms. Parity handles negative \(x\). The uniform assertion for a fixed positive \(\eta\) follows by contradiction, choosing \(n\to\infty\) and \((n-H)/n\to0\) if no such \(\eta,N\) exist.

For any claimed loss of strict interlacing, scale the three selection weights continuously from zero to their target values and test the first loss. At zero weights the two Jacobi rows strictly interlace. The endpoint values remain \(1,(-1)^k\), and the leading coefficients in the normalized variable stay positive by the path model. A first loss of strict alternating order entails a common root while the two rows still weakly alternate. This has just been excluded. The increasing change of variables to \(t=(x-1)/(x+1)\) and the alternating values of the row difference at the old roots give the statements in the original variable.
