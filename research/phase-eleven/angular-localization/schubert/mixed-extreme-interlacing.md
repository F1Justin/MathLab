# Adjacent Schubert interlacing with one short and one nearly full column

**Theorem.** There are absolute constants \(\eta>0\) and \(N\) such that a rank-\(n\) board with exactly two columns of heights \(1\le H\le\eta n\) and \((1-\eta)n\le K<n\), for \(n\ge N\), strictly interlaces each admissible appended row. The two \(Z\)-polynomials have simple negative zeros, and \([Z_{n+1}(t)-(1+t)Z_n(t)]/t\) strictly interlaces \(Z_n\). Each nonempty selected column set has an arbitrary finite nonnegative weight, shared by all its placements and across the two ranks.

**Theorem (localization for all heights).** There are absolute constants \(M\) and \(N_0\) such that any common real zero of an adjacent two-column pair with \(n\ge N_0\) and \(1\le H\le K<n\) has
\[
           n\sin\theta < M,\qquad n\tan\theta>2,\qquad
           \theta=\arccos |x|,\qquad x=\frac{1+t}{1-t}\in(-1,1).
\]
This holds for all the same weights and allowed row extensions. For \(n\ge21\) the known sharp signed endpoint comparison raises the lower bound to \(2\sqrt{w_n}\). [Sharp endpoint comparison](../../endpoint-comparison/schubert/sharp-endpoint-comparison.md)

The lower height in the first theorem may stay bounded as the rank grows. The proof reduces the limiting adjacent rows in this regime to four explicit vectors in the Bessel basis \((g,Tg')\). The other extreme, with both columns near full height, was treated separately. [Near-full pair](../../full-height-columns/schubert/near-full-two-column-interlacing.md)

## Comparing paths away from the bounded angular scale

Let \(m=n+1\), \(u=\sin\theta\), \(z=e^{i\theta}\), and \(A_j=P_j^{(1,1)}(x)/(j+1)\). By parity take \(0\le x<1\). Write \(D_j=u A_j'/j\) for \(j\ge1\) and \(D_0=0\). Use the common rank-\(m\) basis \(U_m=A_m+iD_m\), writing the representation of any real value in the form \(\operatorname{Re}(U_m\overline B)\). In particular \(B_j\) measures the amplitude for \(A_{m-j}\), with \(B_0=1\) and \(B_1=z\). For each fixed \(\epsilon>0\), the backward transfer gives, for \(j+1\le(1-\epsilon)m\),
\[
 |B_j|\ll_\epsilon1,\qquad
 |B_j-z^j|\ll_\epsilon j/m,\qquad
 |B_{j+1}-zB_j|\ll_\epsilon uj/m.
 \tag{1}
\]
The transfer is a unit rotation and a stretch of one coordinate by \(1+3/(m-j)\). The product of stretch norms is bounded in this range. Telescoping against the unstretched pair gives the second bound. For the third use the transfer formula \(B_{j+1}-z B_j=u[(1+3/(m-j))Q_j-iB_j]\), with \(Q_j-iz^j=O_\epsilon(j/m)\). At \(j=0\) the difference is zero. Also, writing \(b_j=(1+ju)^{-3/2}\), the Jacobi envelope and adjacent identity give
\[
 |A_j|+|D_j|\ll b_j,\qquad A_j-z A_{j+1}=u(D_{j+1}-i A_{j+1}),\qquad
 \sum_{j\ge0} b_j=O(1/u).
 \tag{2}
\]
The signs in the middle identity use \(A_j=xA_{j+1}+uD_{j+1}\). [Transfer proof](../../endpoint-comparison/schubert/endpoint-and-proportional-interlacing.md#transfer-across-a-proportional-number-of-cuts) · [Jacobi envelope](../../../phase-nine/schubert/large-rank-theorem.md#3-growing-heights-outside-the-bounded-index-upper-edge)

For a shared set of cut times in an inclusion–exclusion term, choose a longest resulting segment of the old path. Its length is at least \(n/3\), because the terms have at most two cuts. Use (1) on this longest factor, leaving the other one or two factors as scalars. Keep the same chosen segment across ranks. Only the last segment gets longer in the new rank. If it is the chosen one, (1) bounds the older amplitude minus \(z\) times the newer amplitude by \(O(u)\) times the product of the scalar envelopes. Otherwise (2) gives the same bound through the last scalar. The absolute amplitudes themselves are \(O(1)\) times the product of the scalar envelopes. An empty term has amplitudes \(z\) and 1, so its rotated difference vanishes.

Suppose first that \(Hu\to\infty\) along an increasing-rank sequence. For each singleton or pair selection group, the number of old placements is \(H\), \(K\), or \(P=HK-H(H+1)/2\), respectively. In a singleton group, for each length of the unchosen segment there are at most two placements. In a pair group with one cut retained, there are at most \(2K\) placements per possible unchosen segment length. With two cuts retained, fixing any segment length from \(i,j-i,n-j\) leaves at most \(K\) choices of the other mark. These estimates give absolute corrections \(O(1/u)\) for each singleton and \(O(K/u)\) for the pair. Their rotated differences are \(O(u)\) times those bounds. Since \(P\gg HK\), each correction relative to its group's placement count is \(o(1)\) and the rotated difference is \(o(u)\).

An appended nonempty row can only add a placement with mark \(n\). There is at most one new singleton per column and at most \(H\) new pairs. Each of their inclusion–exclusion products has a longest segment of length at least \(m/3\), so its amplitude is bounded. Dividing by the relevant group count, the new terms have amplitude \(O(1/H)=o(u)\). Let \(L\) be the sum of the old placement counts with their nonnegative weights, including the empty placement of weight one. For the larger and smaller rows divided by \(L\), the amplitudes \(C,V\) now satisfy \(C=1+o(1)\) and \(V-zC=o(u)\). In particular \(\operatorname{Im}(V\overline C)>0\), which excludes a common zero.

It remains to control sequences with \(nu\to\infty\) and \(Hu\) bounded. If \(K\le n/2\), the previously proved proportional-height estimate applies with \(\eta=1/2\). The allowed appended row has no new board cells here. Otherwise pass to a subsequence with \(K>n/2\), so \(Ku\to\infty\) and \(H=o(n)\). Write
\[
   W=\sum_{i=1}^H iu,\qquad
   S=\sum_{i=1}^H(1-A_i z^i),\qquad
   P_i=1-A_i B_i .
\]
The short singleton amplitude satisfies \(\sum_{i\le H}P_i=S+O(W/(nu))\), and its rotated difference is \(O(W/n)\), by (1). We have
\[
                    \operatorname{Re}S\ge0,\qquad |S|\gg W.
 \tag{3}
\]
Constants may depend on the assumed upper bound for \(Hu\). For sufficiently small \(Hu\), use \(A_i=1+O(iu)\) and \(-\operatorname{Im}S=\sum A_i\sin(i\theta)\gg W\). For \(Hu\) bounded below, \(1-|A_i|\gg\min(1,i^2u^2)\) gives \(\operatorname{Re}S\gg H\) using \(i\ge H/2\). This inequality follows from the normalized Gegenbauer integral and its finite Fourier weights. [Proportional-height comparison](../../endpoint-comparison/schubert/endpoint-and-proportional-interlacing.md#transfer-across-a-proportional-number-of-cuts) · [Gegenbauer gap estimate](../../../priority-frontier/schubert/rook_jacobi.md)

For the long singleton, choosing the longest segment as before gives amplitude \(K+O(1/u)\) and rotated difference \(O(1)\), including a possible new singleton. In the pair group, separate
\[
 \sum_{i=1}^H(K-i)(A_n-A_iA_{n-i})
       -\sum_{i=1}^H\sum_{i<j\le K}(A_j-A_iA_{j-i})A_{n-j}.
 \tag{4}
\]
For \(j\le n/2\), keep \(A_{n-j}\) as the long factor. The covariance satisfies \(|A_j-A_iA_{j-i}|\ll iu b_j\). This uses (2) and telescoping when \(j\ge2i\), and the bound \(|A_j-A_{j-1}|\ll u\) with \(ju\) bounded when \(j<2i\). For \(j>n/2\) both \(j\) and \(j-i\) exceed \(n/3\) for large \(n\). Represent their difference in the same basis. Its amplitude is \(O(iu)\) by (1), since the difference of the two long transfers across \(i\) steps is \(O(iu)\) and \(1-A_i=O(iu)\). Now keep \(A_{n-j}\) scalar, with envelope \(b_{n-j}\). Both kinds of terms have rotated differences bounded by \(O(u)\) times the preceding absolute bounds. Summing over \(j\), the second part of (4) has absolute amplitude \(O(W/u)\) and rotated difference \(O(W)\). In the first part the factors \(K-i\) can be replaced by \(K\) at relative cost \(O(H/K)\), since \(|P_i|\ll iu\). Its rotated difference is \(O(KW/n)\).

If the tall column extends, the additional pair masks have the form \(\{i,n\}\). Their amplitudes are \(C_i-xV_i\), where \(C_i,V_i\) are the amplitudes of the adjacent rows with just mark \(i\). The path identity follows by subtracting the paths of the larger rank that are at zero at time \(n\). Since \(|C_i|\ll iu\), \(V_i=zC_i+O(ui/n)\) and \(|1-xz|=u\), their amplitude sums are \(O(uW)\). This is \(o(uKW)\).

Writing the independent singleton and pair weights as \(w_H,w_K,w_{HK}\), normalize by
\[
                 L=1+w_K K+(w_H+w_{HK}K)W .
\]
The unnormalized larger amplitude is \(1+w_K K+(w_H+w_{HK}K)S+o(L)\). The rotated difference is \(o(uL)\). The positive real contribution and (3) give a lower bound \(cL\) for the larger amplitude, with \(c>0\) independent of the weights along the sequence. Again the two amplitudes are real linearly independent. A common zero at \(x=0\) is also impossible, since the even row has the nonzero contribution from the empty mask and all other paths evaluating nontrivially there have the same sign. The endpoint comparison gives the stated lower bound on \(n\tan\theta\). This proves uniform localization by contradiction.

**Corollary.** The same upper localization bound holds when there are at most \(D\) columns and every column height is at least \(\delta n\), for fixed \(D\) and \(\delta>0\). The constants may depend on them.

Every group of \(q\) selected columns has at least \(\binom{\lfloor\delta n\rfloor}{q}\) placements. Fixing any non-longest segment length in a nonempty cut term leaves \(O_D(n^{q-1})\) placements, so the relative absolute error is \(O_{\delta,D}(1/(nu))\), with a further factor \(u\) for the rotated difference. At most \(O_D(n^{q-1})\) placements are new. The longest-segment argument therefore applies to every group and excludes common zeros away from the bounded angular region.

## Exact edge limit for one short and one nearly full column

Suppose \(H/n\to0\), \(K/n\to1\), and \(n\theta\to T\in(0,\infty)\). Put \(g(T)=2J_1(T)/T\), \(g(0)=1\), and \(R=\sum_{i\le H}i/n\). Normalize the adjacent rows by
\[
                 L_0=1+w_H R+w_K K+w_{HK}KR
\]
and take a subsequence on which the four positive-normalized weights tend to \((c,p,q,r)\), with \(c,p,q,r\ge0\) and sum one. For each placement group consider the old row and \(n\) times the new row minus the old row, at the same angle. The respective normalization factors within the four groups are \(1,R,K,KR\).

To compute the limits, put \(E_\theta=x+i u Z\), with \(Z\) the semicircle random variable. Then \(A_j=\mathbb E E_\theta^j\). Uniformly for \(0\le j\le n+1\), \(A_j\) is approximated by \(g(Tj/n)\), the scaled first difference by \(Tg'(Tj/n)\), and the scaled second difference by \(T^2g''(Tj/n)\). This follows by inserting \((E_\theta-1)\) or its square before taking the expectation, and using \(n(E_\theta-1)\to iTZ\). In the short column use
\[
  A_j-A_i A_{j-i}
  =(A_j-A_{j-i})+(1-A_i)A_{j-i},\qquad 1-A_i=O((i/n)^2)
\]
for \(1\le i\le H\), \(j\ge i\). The bound for \(1-A_i\) follows by subtracting the linear term of \(E_\theta^i\) before taking expectations. The remainder is \(O(i^2\theta^2)\), and the linear term is \(i(x-1)\). Telescoping the first difference gives the limit \(Tg'(Tj/n)\) after dividing by \(i/n\). Telescoping the second difference gives the adjacent scaled limit \(T^2g''(Tj/n)\). The estimates are relative to \(i/n\), and are uniform even when the smaller index stays bounded. The extra last-row masks have value \(O(1/n)\) for the singleton and \(O(i/n^2)\) for a pair, since they are the old shared-mask difference with \(x\) multiplying its smaller row. These are negligible under the proposed normalizations. Thus the resulting two limits are a convex combination of
\[
\begin{array}{c|cc}
 & F & Y\\ \hline
\varnothing & g & Tg'\\
H & Tg' & T^2g''\\
K & g+4g'/T & Tg'+4g''+g\\
H,K & Tg'+4g''+g & T^2g''+4Tg'''+2Tg'.
\end{array}
 \tag{5}
\]
For the tall terms the Riemann sums run over the whole interval \([0,1]\). The integral reduction uses \((g*g)(T)=-4g'(T)\), which follows from the Catalan convolution on the Taylor coefficients. In particular \(g'*g=-4g''-g\) and \(g'*g'=-4g'''-2g'\), giving the adjacent limits from (4). [Convolution identity](../../../priority-frontier/schubert/two_column_edge.md#the-full-height-edge-integral)

## Excluding a common limit

Write \(B=Tg'\) and \(X=T^2\). The equation \(g''+3g'/T+g=0\) expresses (5) in the basis \((g,B)\). The determinant of the two rows of coefficients of the convex combination is
\[
\begin{split}
 D={}&c^2-3cp+(2-12/X)cq+(-8+48/X)cr\\
     &+Xp^2+4pq+(2X-15)pr+q^2-qr+(X-9)r^2.
\end{split}
\tag{6}
\]
For \(X\ge16\), put \(A=4-24/X\) and complete the square \((c-3p/2-Ar)^2\). The remaining \(p^2\) and \(pr\) coefficients are positive. The remaining \(r^2\) coefficient \(X-9-A^2\) is at least \(3/4\), its value at \(16\), since its derivative is \(1-48A/X^2>0\). Combining \(q^2-qr\) with \(r^2/4\) leaves a strictly positive quadratic on the nonnegative coefficient simplex. Thus \(D>0\) throughout this interval. The Bessel equation prevents \(g,B\) from vanishing together.

For \(T<4\), write \(g_j=j!(2/T)^j J_j(T)\) and let \(T_1\) be the first positive zero of \(g\). It is in \((\sqrt{12},4)\), and \(g_2,g_3\) are positive through 4, by the alternating series. The first-row group values other than \(g\) are \(B\), \(C=g-g_2\), and \(E=(T-12/T)g'-3g\). For \(T<T_1\), the derivative-in-rank differences for the normalized group values \(F/g\) are negative. For the \(B\) group the difference is \(T^2(\log g)''<0\) by the product over the simple Bessel zeros. For \(C\), it is \(T(C/g)'+C/g<0\). In fact, if \(t_j\) are the positive zeros of \(J_1\),
\[
 \frac{-C}{g}=8\sum_{j\ge1}\frac1{t_j^2-X}-1,\qquad
 \frac{-E}{g}=2X\sum_{j\ge1}\frac{t_j^2-12}{t_j^2(t_j^2-X)} .
\]
These quantities are positive and strictly increasing in \(X\). The identities use \(\sum t_j^{-2}=1/8\) and \(g'=-Tg_2/4\). For \(E\) the normalized rank difference is exactly \(T(E/g)'\). The group \(g\) has zero normalized rank difference. Consequently, if the convex combination has \(F=0\) there, it gives \(Y<0\), since some weight lies on the three nonempty groups. [Bessel product, DLMF 10.21.15](https://dlmf.nist.gov/10.21.E15)

For \(T\in[T_1,4]\), both \(B\) and \(C\) are negative. Also \(E=-3g-(X-12)g_2/4<0\). To see the last sign, \(3g+(X-12)g_2/4\) decreases on \(12\le X\le16\), with derivative \(-g_2/8-(X-12)g_3/48\). At \(X=16\) its lower bound by the terminating alternating estimates is \(3(-23/675)+7/45=4/75>0\). Meanwhile \(g\le0\) there, with equality only at \(T_1\). At \(T_1\) the combination can vanish only if it consists of the empty group, giving \(Y=B<0\). This finishes the exclusion in (5).

If uniform constants \(\eta,N\) failed, one could find \(n\to\infty\) and a first loss of interlacing with \(H/n\to0\), \(K/n\to1\). Scale the weights on a common ray from the unweighted-empty board to the given board. At the start the Jacobi rows strictly interlace. The endpoint values are fixed at \(x=\pm1\), and the leading coefficients stay positive by the path formula. At the first loss the real roots still weakly alternate, so there must be a common root in the open interval. The localization theorem gives a subsequence with \(n\theta\to T\in[2,M]\), contradicting (5)–(6). Returning to \(Z\) by the increasing change of variables, the values of the row difference at the old roots have alternating signs because there they equal \(Z_{n+1}(t)/t\). Its degree is at most \(n-1\), proving the relative interlacing.

## The remaining scaled parameters

**Proposition.** For \(0<\alpha\le\beta\le1\) with \(H/n\to\alpha\) and \(K/n\to\beta\), the old row and its scaled difference admit an exact limiting convex-hull test. For a cut set \(S=\{s_1,\ldots,s_j\}\subset(0,\beta]\), let \(s_0=0\) and set
\[
 G(S,\ell)=\left(\prod_{h=1}^j g(T(s_h-s_{h-1}))\right)g(T(\ell-s_j)),\qquad
 G(\varnothing,\ell)=g(T\ell).
\]
The inclusion–exclusion limit of a mark set \(J\) at total scaled length \(\ell\) is \(\mathcal K(J,\ell)=\sum_{S\subseteq J}(-1)^{|S|}G(S,\ell)\). For each of the selected column groups define \(F(\ell)\) by averaging this kernel over its mark choices. For the two singleton groups the ranges are \([0,\alpha]\) and \([0,\beta]\), and for the pair they are \(0\le s\le\alpha,\ s\le t\le\beta\). The empty-group value is \(g(T\ell)\). Then the four group vectors are \((F(1),\partial_\ell F(1))\), where the derivative keeps the mark coordinates fixed. The semicircle expansion above and Riemann sums give these limits. An added mark at \(n\) contributes \(O(1/n)\) per new placement at this angular scale. The number of these placements is \(O(1/n)\) times the old group count, hence their combined contribution vanishes after averaging and multiplying the adjacent difference by \(n\).

If these four vectors have convex hull disjoint from the origin, common roots cannot approach these scaled parameters. Conversely, if the origin lies in the interior of the convex hull, every sufficiently large approximating rank has a common root for some nonnegative selected-set weights at angle \(T/n\). Indeed the four finite group vectors converge, so the finite convex hull still has the origin in its interior. The barycentric weights can then all be chosen positive, in particular the empty-group weight. Dividing all weights by the empty-group weight realizes the required normalization in the finite row. This implication concerns the freely weighted model.

A numerical scout evaluated this criterion at a mesh of positive \(\alpha,\beta\) and \(2.25\le T\le64\). It found no convex hull with the origin in its interior. The calculation uses interpolated Bessel values and quadrature and leaves the continuum exclusion at the remaining heights open. [Scout](edge_bessel_scout.py) · [Receipt](../verification/edge-scout.log)
