# A square-root bound for the number of selected full-height columns

There are absolute constants $C,N$ such that at every $n\ge N$, every specified set of $m\ge C\sqrt n$ columns of height $n-1$ has all four present short-group quotients strictly positive at every positive Jacobi node. Short counts and independent nonnegative physical weights are arbitrary. Combined with the [fixed-count theorem](many-flags.md), any full-height failure on an unbounded-rank sequence must, after passage to a subsequence, have $m\to\infty$ and $m=O(\sqrt n)$.

Preserve $L$, $\tau=m/L$, $q=1-\tau$, $h=\tau+u^2$, $b=\tau+u$, $w_k=(L-m)_{\underline k}/L_{\underline k}$, and the small and large contours of the [angular proof](sublinear-spectral-bound.md). For $q<1/2$ the positive-density theorem applies. We treat $q\ge1/2$ and $n\tau^2\ge C_1$ for a sufficiently large absolute $C_1$. As before $b_{k,S}$ is the raw return-count coefficient divided by $yrA_{n-1}$, and $b^{[p]}_{k,S}$ denotes the $v^p$ coefficient of its reverse contraction, $v=1/n$.

## Three uniform truncations

The semicircle identity gives an angular gap for the Schur function, uniformly on $|z|<1$:
\[
                          1-|C(z)|^2\ge u^2/2.                      \tag{1}
\]
Indeed put $Z=r+iuX$ with $X$ the semicircle variable, $A=\mathbb E(1-zZ)^{-1}$, $C=1-1/A$. Then $2\Re A-1=\mathbb E[(1-|zZ|^2)/|1-zZ|^2]$. Since $1-|zZ|^2\ge u^2(1-X^2)$, weighted Cauchy–Schwarz and $\mathbb E[(1-X^2)^{-1}]=2$ give $2\Re A-1\ge (u^2/2)|A|^2$. The $B_S$ are uniformly bounded on the disk. Together with the [Christoffel–Darboux lower bound](positive-density-full-columns.md), (1) yields $|b_{k,S}|\le C n^6e^{-k u^2/4}$. We can therefore stop the finite return sum at
\[
            K=\lceil 1000\log(n)/h\rceil
\]
with error $O(n^{-100})$, because $w_k\le q^k$ and $\tau+u^2/4\ge h/4$. In this range $K=O(\sqrt n\log n)$, so $K<L/2$ for large $n$.

Only $J=\lceil B/\sqrt h\rceil$ reverse orders are needed through $k\le K$, with one sufficiently large absolute $B$. For $r\ge1/2$, the reverse Volterra identity at complex $|v|\le1/[2(K+5)]$ reads
\[
 V_j=U_{j-1}+\sum_{i<j}\frac{3v}{1-iv}(rV_i-V_{i-1})U_{j-i-1}.
\]
Here $i$ is the integer index and $U_j$ is the Chebyshev polynomial of the second kind. For $j\le K+3$, $|U_{j-i-1}|\le j-i$, and the reverse multiplier is at most $C/(K+5)$. In the supremum norm with weights $e^{-\lambda j}$ choose $\lambda=C'/\sqrt{K+5}$. The convolution operator then has norm at most $C(K+5)^{-1}\sum_{s\ge1}s e^{-\lambda s}<1/2$ on increasing $C'$. This proves $|V_j|\le C(K+5)e^{C\sqrt{K+5}}$ on the whole $v$ disk.

On $|z|=1$, $D(z)=(1-rz)^2+u^2z^2$. The two square roots can be paired with $\pm(1-rz)$ with error at most $u$: the product of the two differences from $\pm(1-rz)$ has absolute value $u^2$. Thus $C_+,C_-$ lie within $u/2$ of $1,rz$ in some order. Each radical coefficient $[z^d]P_{k,S}$ is bounded by $C(k+1)(1+u/2)^k$ on using its divided difference and Cauchy's estimate on the unit circle. There are $O(k+1)$ coefficients and $1/r\le2$. The whole contraction on the $v$ disk is consequently at most a fixed power of $K+5$ times $\exp(C\sqrt{K+5}+CuK)$. Both $\sqrt{K+5}$ and $uK$ are $O(\log(n)/\sqrt h)$, since $u\le\sqrt h$. The Cauchy remainder after $J-1$ reverse orders has an additional factor $2[2(K+5)/n]^J\le2 n^{-J/3}$. Choosing $B$ sufficiently large bounds the total remainder over $k\le K$ by $O(n^{-20})$.

For $r\le1/2$ one has $h\ge3/4$ and $K=O(\log n)$. The same conclusion there uses the original coefficient-norm bound $C12^k[2(k+5)/n]^J$, including the parity cancellation at $r=0$. A larger absolute $B$ suffices for both ranges.

On the small contour of radius $d=c h^2/(h+u)$ the [return coefficient estimate](sublinear-spectral-bound.md) costs at reverse order $p\ge1$ a factor $(Cp/d)^p$. Now $J/d\le C(h+u)/h^{5/2}\le C/h^2\le C/\tau^2$. Fixing $C_1$ after $B$ therefore ensures $CJ/(nd)<1/2$. We may sum the absolute bounds for all $p<J$, weighted by $n^{-p}$. Up to an absolute factor the result at each $k$ is bounded by
\[
        b^{-1}(k+1)e^{-c_2hk}\quad\hbox{for the empty mask},\qquad
        b^{-1}(1+kb)e^{-c_2hk}\quad\hbox{for a nonempty mask},    \tag{2}
\]
after inserting the geometric weight $q^k$. The explicit estimate there gives $c_2=1/8$. For the small-$r$ fixed contours the same estimate holds with $b,h\asymp1$. In particular tails beyond $K$ with any additional factor up to $1+k^4$ cost $O(n^{-20})$ under (2).

## The first correction for sampling without replacement

For $k\le K$ all factors in $w_k/q^k$ are positive. Their factors are $1-s_j$, $s_j=\tau j/[q(L-j)]$, $0\le j<k$. Uniformly $\sum s_j=O(\tau K^2/n)=O(\log^2(n)/(n\tau))=o(1)$. Replacing $(L-j)^{-1}$ by $L^{-1}$ in their sum costs $O(\tau k^3/n^2)$. The difference of the product from one minus the sum costs $O((\sum s_j)^2)$. Consequently
\[
  w_k=q^k\left[1-\frac{\tau}{qL}\binom{k}{2}
                  +O\left(\frac{\tau k^3+\tau^2k^4}{n^2}\right)\right].                \tag{3}
\]
By (2), the total sampling remainder over all retained inverse orders is at most $C\tau/(n^2 b h^5)$ for the empty group and $C\tau/(n^2 h^5)$ for a short group. Indeed one sums the indicated powers of $k$ against $e^{-c_2hk}$ and uses $\tau\le h\le b$. All sums for the first two terms in (3) can be extended to infinity using (2).

For each order $p$, the geometric radical factor is the [resummed rational function](sublinear-spectral-bound.md)
\[
         F(z,q)=-\frac{U_S(z)+qD_S(z)}{2(1-qC_+(z))(1-qC_-(z))}.
\]
Inserting the second term in (3) replaces it by $-\tau q\,\partial_q^2F/(2L)$, exactly. Termwise differentiation is valid on the small contour since $q\max |C_\pm|<1$ there. Both functions can be integrated on the larger contour of radius $c'b$ around the poles, since $|1-qC_\pm|\ge c_3 b$ on its entire interior. On this contour $|\partial_q^2 F|\le C b^{-4}$ in the empty case; in the short cases its numerator $U_S+qD_S$ is $O(b)$ and its first derivative bounded, giving $C b^{-3}$. The $p$th reverse kernel costs $C b^{-2}(Cp/b)^p$ there and the contour length is $O(b)$. Since $CJ/(nb)=o(1)$, summing all weighted orders gives a contribution of the first sampling correction of at most $C\tau/(n b^5)$ for the empty group and $C\tau/(n b^4)$ for the short groups. As in the [angular proof](sublinear-spectral-bound.md), the uncorrected geometric piece contributes exactly $\Phi_S$ at order zero and has total higher-order error $C/(n b^4)$ and $C/(n b^3)$ respectively. The capacity shift for the combined raw second mask costs $O(1/n)$ relative to its grouped margin.

The free margins are at least $c\tau/b^4$ and $c(\tau^3+u^2)/b^4$. For the empty group, the ratios of the inverse-order correction, first sampling correction and sampling remainder to its margin are respectively
\[
  O(1/(n\tau)),\qquad O(1/(nb)),\qquad
  O(b^3/(n^2h^5))=O(1/(n^2\tau^{7/2})),
\]
using $b\le2\sqrt h$. For a short group the corresponding ratios are at most
\[
 \frac{Cb}{n(\tau^3+u^2)}+\frac{C\tau}{n(\tau^3+u^2)}
        +\frac{C\tau b^4}{n^2h^5(\tau^3+u^2)}
       \le \frac C{n\tau^2}+\frac C{n^2\tau^3}.
\]
For the last inequality split at $u=\tau$, using $b\le2\tau$ below and $b\le2u$, $u^2\le h$ above. The discarded polynomial tails are negligible against all these margins. All ratios can be made strictly below one in sum by taking $C_1$ sufficiently large and then $n$ sufficiently large. Since $L\le n$, $m\ge C\sqrt n$ ensures $n\tau^2\ge C_1$ on every present raw mask. This proves the theorem.
