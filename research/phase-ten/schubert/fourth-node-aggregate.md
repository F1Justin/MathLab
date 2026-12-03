# Effective all-height closure at the fourth actual node

At the fourth positive Jacobi node from the right, every present two-column mixed group has its strict outward sign for every \(1\le H\le K<n\) whenever \(n\ge10^9\). This covers the entire remaining angular triangle at this index, including the [negative marked-pair rectangle](fourth-wave-marked-pair.md). The proof reuses the archived single fourth-node continuum certificate. No new spatial grid or rank sweep is required. The [three-section theorem](fourth-node-hermite.md) lowers the all-height rank floor at this node to 11,200. The [integer prefix certificate](../verification/fourth-low-ranks.md) covers all heights through rank 133, and the [quadratic transfer](fourth-node-second-order.md) covers two comparable-height ranges from ranks 950 and 1,300.

Put \(c=j_{1,4}\), \(d=g'(c)>.03,\ x=(n+3/2)\theta,\ u=\sin\theta,\ r=\cos\theta\), and \(d_n=D_{n,1}/u\). Here \(x<13.36,\ \theta<1.336\cdot10^{-8}\), \(c\le x\le c+\theta^2/x\), and \(n\theta<c\). These follow from the [true angular bracket](positive-bessel-dilations.md) and the [one-point scalar bounds](fourth-wave-marked-pair.md). Write \(s=j\theta,\ t=k\theta,\ Y=K\theta\). By the [three half-wave theorem](true-third-wave.md) it suffices to consider \(Y>3\pi\). Reduce \(H=K\) by the diagonal identity beforehand.

Define the continuous forward interpolation \(F(z)=T\int g(z\sqrt v)d\mu(v)\) from the [positive dilation theorem](positive-bessel-dilations.md). For \(p=0,1\),
\[
 |F^{(p)}-g^{(p)}|\le q\,\|g^{(p)}\|_\infty,\qquad
 q={9\theta^2\over32-9\theta^2}<0.282\theta^2 .
\]
This uses the positive unit atom and \(T\ge1\), as in the [second-wave mass estimate](../verification/true-second-wave-certificate.md). Since \(A_i=F(i\theta+3\theta/2)\), \(A_{n-i}=F(x-i\theta)\), it gives the asymmetric bounds
\[
 |A_i-g(i\theta)|<0.563\theta,\qquad
 |A_{n-i}-g(c-i\theta)|<0.32\theta^2.                        \tag{1}
\]
The second uses \(\|g'\|_\infty\le3/8\). For an original mark put \(f_i=D_{i,S}/(m_Su)\). Then, on every admitted row,
\[
 |f_i-g'(i\theta)|<1.2\theta,\quad |d_n-d|<.02\theta,\quad
 \big|(C_S/m_S)d_n-d\big|<.025\theta.                        \tag{2}
\]
For the first mask \(D_{i,1}/u=-(i-1)u B_{i-2}/4\), also zero at \(i=1\). The raised transform \(b=8J_2(z)/z^2\) satisfies \(g'(z)=-zb(z)/4,\ |b|\le1,\ |b'|\le1/\sqrt6<0.409\). Replacing \(B_{i-2}\) with \(b(s+\theta/2)\) costs at most \(25\theta^2/(48-25\theta^2)\). The argument shift, replacing \(u/\theta\) with one, and the front factor \(s-\theta\) in place of \(s\) give a total below \(0.94\theta\) for \(s<13.36\). Adding the two-short shift \(uA_{i-2}/4\) costs at most \(0.25\theta\). Averaging it with the other first mask at \(i-1\) costs at most the same \(0.94\theta+0.25\theta\) for that second input, plus \(1-r\) times its bounded value. This proves the first part of (2).

For \(d_n\) use the [differentiated single-column comparison](free-outer-decorated-pairs.md) at \((n+1/2)\theta=x-\theta\). Between this argument and \(c\), \(|g'|<.035\) and \(|g|<.035\theta\), since \(0<d<.034\) and \(|g''|\le1/4\). The equation \(g''=-g-3g'/z\) therefore gives \(|g''|<.008\). The prefactor \((n+1/2)/(n+2)\) costs at most \(1.5(.035)/(n+2)<.0041\theta\) since \(n\theta>13\). The inner error is at most \(2\theta/(n+2)\), and \(T-1<.27\theta^2\). This proves the stated bound on \(d_n\), in particular \(d_n>0\). The exact normalized drifts differ from one by at most \(3/[2(n-1)]+2\theta^2<.12\theta\), proving the last inequality.

## The signed integral and the integer reserve

Multiply an empty pair by \(u d_n/r\) after removing its positive division by \(r\), and a marked pair by \(d_n/r\) after dividing its numerator by its multiplicity. Their resulting integrands are exactly
\[
 \begin{split}
 e_0^n&=-A_j A_{n-j}-(A_k-A_j A_{k-j})A_{n-k},\\
 e_1^n&=(C_S/m_S)d_n-f_j A_{n-j}-(f_k-f_j A_{k-j})A_{n-k}.
 \end{split}
\]
Use \(uV_i=-r A_{n-i}/d_n\). Their continuous counterparts are \(d e_0,d e_1\) from the [signed Bessel triangle](interior-triangle.md), obtained by substituting \(A_i\mapsto g(i\theta)\), \(A_{n-i}\mapsto g(c-i\theta)\), \(f_i\mapsto g'(i\theta)\), and \((C_S/m_S)d_n\mapsto d\). Let \(E_\ell(X,Y)=\int_{0<s<X,\ s<t<Y} e_\ell(s,t)\,ds\,dt\). Equations (1)-(2) imply
\[
 |e_0^n-d e_0(s,t)|<2.26\theta,\qquad
 |e_1^n-d e_1(s,t)|<4\theta .                                  \tag{3}
\]
Indeed in the empty integrand there are four unshifted forward occurrences, with error \(0.563\theta\) each, and at most three reverse errors \(0.32\theta^2\). In the marked integrand there are three replacements with error \(1.2\theta\), and the unmarked forward factor costs less than \(0.3751(0.563)\theta\); the reverse and drift errors fit the remainder. The two coordinate derivatives of \(d e_0\) have magnitude at most \(1.5\); the corresponding bounds for \(d e_1\) are one, by the product rule, \(|g'|\le3/8,\ |g''|\le1/4\). Also \(|d e_0|\le3,\ |d e_1|<1.16\).

At the fourth node the [archived two integer minima](../verification/all-bessel-triangles.json) are \(4169300,99865536\) at mesh \(h=1/8\), in common units \(1/(24\cdot8^3\,2^{20})\). The [independent interpolation audit](../verification/triangle-review.md) and the [first-cell extraction](normalized-edge-slack.md) imply
\[
 \begin{array}{c|cc}
       &E_0(X,Y)&E_1(X,Y)\\\hline
  X\ge h &>0.00032 &>0.0077\\
  X\le h\le Y &\ge0.85hX^2/6 &\ge0.85hX/2 .
 \end{array}                                                       \tag{4}
\]
No lower bound on the individual pair functions is used in (4).

## Transfer at every first height

For empty let \(X=H\theta\). Ordinary lattice rectangles with right endpoints \(j\theta,k\theta\) differ from the triangular domain by diagonal half cells of total area \(X\theta/2\). From (3) and the derivative bounds, the absolute difference between the scaled pair sum \(\theta^2\sum e_0^n\) and \(dE_0(X,Y)\) is at most
\[
  [5.26(XY-X^2/2)+1.5X]\theta<490\theta .
\]
Here \(Y<c<13.324\). At \(X\ge h\) this costs less than \(490(1.336\cdot10^{-8})<.03(0.00032)\). The fourth-node bound for the entire empty group follows in this range.

For a nonempty raw mask put \(s_0=\max S\in\{1,2\}\), \(X=(H-s_0)\theta\). Only \(X>0\) requires checking. Use the first coordinate \((j-s_0)\theta\) in the rectangles. Its distance from the actual \(j\theta\) within a cell is at most \(3\theta\), and the other coordinate is within \(\theta\). The discarded diagonal strip has area at most \(2.5 X\theta\), since it has thickness \(s_0\theta\) plus a half-cell per row. The cost in (3) is therefore at most
\[
        [8(XY-X^2/2)+2.9X]\theta<751\theta,\qquad
        [8Y+2.9]\theta X<110\theta X .
\]
Use the first bound for \(X\ge h\) and the second below \(h\). Both are smaller than \(dE_1\) by (4). This includes the first-mask-only second row in the combined group.

It remains to preserve the small empty row scale \(X<h\). Define \(J(s,t)=d e_0(s,t)/s\) by continuity. For \(s\le0.13\), \(|J|<0.77\) and its first coordinate derivatives each have magnitude below one. In fact \(g(c-s)/s=-\int_0^1g'(c-zs)\,dz\); the other coefficient after division by \(s\) is \(\int_0^1g'(t-zs)\,dz+[(1-g(s))/s]g(t-s)\). The bracket is at most \(s/8\) and has derivative at most \(1/8\), by its own first-derivative integral. Differentiation gives the asserted bounds.

For these same rows \(|e_0^n/s-J(s,t)|<1.1\theta\). To see this, express each divided difference of \(A_k-A_{k-j}\) and \(1-A_j\) as the integral mean of \(F'\), using \(F(3\theta/2)=1\). Comparison with the corresponding mean of \(g'\) costs below \(0.376\theta\) for each, including the shift \(3\theta/2\). The other forward factor in their bracket costs at most \((s/8)(0.563)\theta\). In the early term \(F(x)=g(c)=0\) allows comparison of \(A_{n-j}/s\) and \(g(c-s)/s\) with error \(<0.13\theta^2\) by the derivative bound for \(F-g\) and \(|x-c|\le\theta^2/x\). Replacing its first \(A_j\) costs less than \(0.563(0.376)\theta\). The remaining reverse error is at most \(0.32\theta^2\) times the bounded difference quotient. Their sum is less than the claimed value.

Use \(a_j=\theta\sqrt{j(j+1)}\), so \(\int_{a_{j-1}}^{a_j}s\,ds=j\theta^2\) and \(|s-j\theta|\le\theta\) in that cell. Then the mass-preserving right sum differs from \(d E_0(a_H,Y)\) by at most
\[
       \big[(1.1+1+1)Y+0.77\big]\theta a_H^2/2<22\theta a_H^2.
\]
The final term accounts for the signed horizontal boundary displaced by at most one \(\theta\). Here \(a_H<Y\) since \(H<K\). At \(a_H\le h\), (4) gives \(E_0\ge0.017 a_H^2\). If \(X<h\le a_H\), then \(a_H<h+\theta<0.126\) and (4) gives \(E_0>0.00032>0.017 a_H^2\) as well. Thus the transfer cost is smaller than the positive signed integral. This completes the actual fourth-node proof at the stated ranks.

## Endpoint form of the signed long-row sum

The [three-piece endpoint decomposition](three-piece-endpoints.md) already bounds the number of two-series primitives by the shortest of the first height, the separation or the final deficit, up to fixed endpoints. Specializing it to the full signed fourth-node quotient gives the following row and terminal forms in the remaining finite ranks. It is convenient to use the same positive normalization as above and to take \(f_m=A_m\) for empty, \(f_m=D_{m,S}/(m_Su)\) for an original mask. In the empty case \(f_n=0\); in a marked case \(f_n=(C_S/m_S)d_n\) by the exact node relation. Put \(a=\max S\), using zero for empty, and define the two-piece prefixes
\[
 P(L;N)=\sum_{b=0}^L A_b A_{N-b},\qquad
 L_f(H;N)=\sum_{a<j\le H}f_j A_{N-j}.
\]
Each is a closed finite combination of endpoint Gegenbauer entries by the [discrete primitive](finite-prefix-primitive.md), keeping the initial shifts when \(f\) is marked. If \(T(H,K)\) is the scaled complete double sum, its row at a fixed first index \(j\) is exactly
\[
 (K-j)(f_n-f_j A_{n-j})
 -[L_f(K;n)-L_f(j;n)]
 + f_j[P(K-j;n-j)-A_{n-j}].                                  \tag{5}
\]
This follows by summing the inclusion-exclusion pair
\(f_n-f_j A_{n-j}-f_k A_{n-k}+f_j A_{k-j}A_{n-k}\) over \(j<k\le K\). In particular the row can be signed and still be evaluated using only its four endpoint lengths. For \(K\ge H\) set \(z=n-K\). Equivalently the exact difference from the full second cut is
\[
 T(H,n-1)-T(H,K)=
 \sum_{b=1}^{z-1}
 \{(H-a)(f_n-f_{n-b}A_b)-L_f(H;n)+A_b L_f(H;n-b)\}.          \tag{6}
\]
Here \(k=n-b>K\) makes every original first row admissible. The summand also vanishes identically at \(b=0\). The formula preserves the covariance cancellation at the terminal endpoint, including the marked terms that were negative inside the fourth half-wave.

In fact \(T(H,n-1)\) itself has a finite endpoint expression. Using \(\sum_{m=0}^N A_m A_{N-m}=(A_{N+2}-r A_{N+1})/y\), \(y=(r^2-1)/4\), (5) or direct counting gives
\[
\begin{split}
 T(H,n-1)={}& (H-a)\big(n-1-(H+a+1)/2\big) f_n\\
 &-(n-H-2)L_f(H;n)-(H-a)L_f(n-1;n)\\
 &+{L_f(H;n+2)-r L_f(H;n+1)\over y}-2L_f(H;n).
\end{split}                                                     \tag{7}
\]
For the last line, for each \(j\) the nonempty two other segments have combined length \(n-j\); their convolution is \([z^{n-j}]A(z)^2-2 A_{n-j}\). The two singles in the second line count each admissible row in both of its roles. Thus (6) has at most \(n-K-1\) scalar endpoint evaluations; (5) offers the alternative of \(H-a\) evaluations. At the fourth node \(K\theta>3\pi\) forces \((n-K)\theta<c-3\pi<3.9\). Once \(K\theta\ge9.5\), each \(A_b\) in (6) is strictly positive: \((b+3/2)\theta\le x-(K+1)\theta<c-9.5<3.824\) because \(x-c<\theta\), whereas the first Bessel zero exceeds 3.83. The positive dilation represents all such indices by positive first-lobe values. The differences in braces still require signed control.

## The shorter terminal sum gives a lower rank floor

The [archived one-dimensional full-second-cut certificate](../verification/full-second.log) gives at \(c=j_{1,4}\), simultaneously for \(0.3\le X\le c\),
\[
                    E_0(X,c)>0.557,\qquad E_1(X,c)>3.65 .
\]
Together with terminal cancellation, this proves **every first-height group at this node for \(n\ge500000,\ K\ge999n/1000\)**, and also for \(n\ge10^6,\ K\ge499n/500\). The argument uses the actual signed row sum, including the negative individual pairs.

Here (1)–(3) and their quadrature constants remain valid at \(\theta<2.7\cdot10^{-5}\): the \(O(\theta^2)\) residuals still fit the displayed constants, \(n\theta>13\), and \(d_n>0\). Write \(\zeta=c-Y\), so \(0\le\zeta<(n-K+3/2)\theta\). The continuous counterpart of the summand cancellation at \(b=0\) in (6) is \(e_i(s,c)=0\) for both masks and every \(s\). Therefore
\[
 |d(E_0(X,Y)-E_0(X,c))|\le0.75X\zeta^2,\qquad
 |d(E_1(X,Y)-E_1(X,c))|\le0.5X\zeta^2
\]
by integrating the coordinate derivative bound already proved. At \(n\ge500000,\ K\ge0.999n\) one has \(\zeta<0.01341\) and \(\theta<13.36/500000\). The empty losses at \(X\ge0.3\) sum to less than \(490(13.36/500000)+0.75(13.324)(0.01341)^2<0.0150<0.03(0.557)\). At \(n\ge10^6,\ K\ge0.998n\) use \(\zeta<0.02675\): the corresponding sum is less than \(0.0138\). The marked losses \(751\theta+0.5(13.324)\zeta^2\) are below \(0.03(3.65)\) in each case.

At \(0<X\le0.3\), the [full second cut origin inequalities](full-second-boundary.md) give \(E_0(X,c)>5.8X^2,\ E_1(X,c)>11.9X\), by substitution of \(13.323<c<13.324\). The mass-preserving empty comparison works unchanged through \(a_H\le0.301\). Indeed \((1-g(s))/s<0.038\) there, \(|J|\le0.79\), its two coordinate derivatives remain below one, and the two divided-difference sample errors still total less than \(1.1\theta\). The transfer cost is \(<22\theta a_H^2\) as before. Since \(J(s,c)=0\) and \(|\partial_t J|<1\), the terminal loss is at most \(a_H^2\zeta^2/4\). If \(a_H\le0.3\) use the origin margin at \(a_H\); if \(X<0.3\le a_H<0.301\), use \(E_0(a_H,c)>0.557>5.8 a_H^2\). For marked use the previous relative cost \(110\theta X\) and the terminal loss \(0.5 X\zeta^2\). These comparisons cover even the shortest present rows and complete the two terminal claims.
