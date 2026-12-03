# A power-saving bound for selected full-height columns

The [angular refinement](sublinear-spectral-bound.md) improves the exponent below to $3/5$ by using the separation and the branch values of the two poles and summing the geometric residues.

There are absolute constants $C_*,N$ such that, at every rank $n\ge N$, every specified set of $m\ge C_*n^{17/18}$ columns of height $n-1$ has strictly positive quotients at every positive Jacobi node in all four present short groups. Short-column counts and independent nonnegative weights are arbitrary. This improves the [positive-density theorem](positive-density-full-columns.md) to an explicit sublinear power. The result concerns the coefficient of the specified set. Together with the [fixed-count theorem](many-flags.md) it confines any unbounded-rank sequence of failures to unbounded $m=O(n^{17/18})$ after passing to a subsequence.

We use $C(z),D(z),B_S,P_{k,S},V_j,b_{k,S},G_p,\widehat G_p$ and the free limit $\Phi_S$ defined in the [positive-density proof](positive-density-full-columns.md). For each raw mask let $L=n-1-\max S$, $\tau=m/L$ and $q=1-\tau$. Present masks have $0<\tau\le1$. The normalized finite coefficient is $\sum_k w_k b_{k,S}$ with $w_k=(L-m)_{\underline k}/L_{\underline k}$ up to the available return count, and zero thereafter. We prove, uniformly in the node and in $\tau\ge n^{-1/18}$, that
\[
                   \sum_k w_k b_{k,S}=\Phi_S(q,r)+O(n^{-1}\tau^{-15}).                 \tag{1}
\]

## A quantitative estimate for the reverse recurrence

Write $b^{[p]}_{k,S}$ for the coefficient of $v^p$, $v=1/n$, in the reverse-recurrence contraction. For every integer $J\ge1$ and $0<\tau\le1$ there is one absolute constant $C_0\ge1$, independent of $J,k,\tau,p$, such that for $0\le p\le J$
\[
   \sup_{r\in[0,1]}|b^{[p]}_{k,S}(r)|
     \le C_0\tau^{-9}(1+\tau/8)^k(C_0 J\tau^{-4})^p.             \tag{2}
\]
The contraction before division by $r$ is a sum of residues of $P_{k,S}(z)\widehat G_p(1/z)/z$. Its finite poles can be enclosed by contours about $a=r+i\sqrt{1-r^2}$ and $\bar a$. Indeed $G_0(\xi)=\xi/D(\xi)=O(1/\xi)$ at infinity. If the lower $G_j$ have this property, $(\xi\partial_\xi)^a[(r-\xi)G_j]$ is bounded at infinity for every integer $a\ge0$. The reverse recurrence
\[
 G_p(\xi)=\frac{3\xi}{D(\xi)}\sum_{\ell=1}^p(\xi\partial_\xi)^{\ell-1}[(r-\xi)G_{p-\ell}(\xi)]
\]
then gives $G_p=O(1/\xi)$. Since $\widehat G_p=(G_p-\mathbf1_{p=0}\xi)/\xi^2$, the contour integrand is regular at $z=0$.

Fix a sufficiently small absolute $c>0$ and put $d=c\tau^2$. Use the oriented boundary of the union of the two disks of radius $d$ centered at $a,\bar a$. This covers coalescence; at tangency the separate circles give the same integral. Every point $z$ on the boundary is at least $d$ from both centers and at most $d$ from one. Therefore $|D(z)|\le 3d$, $|z|\in[1-d,1+d]$, and each of the two algebraic values $C_\pm(z)=(1+rz\pm\sqrt{D(z)})/2$ has absolute value at most $1+\tau/32$ by choosing $c$ small, since at each center $|(1+ra)/2|\le1$. The divided-difference formula for $P_{k,S}$ and boundedness of the four mask polynomials give
\[
                  |P_{k,S}(z)|\le C\tau^{-1}(1+\tau/8)^k.        \tag{3}
\]
In fact the divided difference of a power of degree $k+1$ has $k+1$ terms, and the margin between the two geometric bases absorbs $k+1$ at cost $O(\tau^{-1})$.

For $\xi_0=1/z$ its distance to each reciprocal branch point is at least $d/(1+d)$. On the disk $|\xi-\xi_0|\le d/8$, $|\xi|\le2$, $|D(\xi)|\ge c_1d^2$ for an absolute $c_1>0$. To estimate $G_p(\xi_0)$ take concentric disks with radii $(d/8)(1-p/(J+1))$ for $0\le p\le J$, and let $M_p$ be the supremum of $|G_p|$ on the $p$th disk. In going to the next disk each application of $\xi\partial_\xi$ costs at most $C J/d$ by Cauchy's estimate. Thus $M_0\le C d^{-2}$ and
\[
          M_p\le C d^{-2}\sum_{\ell=1}^p(C J/d)^{\ell-1}M_{p-\ell}
                  \le C d^{-2}(C'J/d^2)^p .                       \tag{4}
\]
The second bound follows by expanding over compositions of $p$, of which there are $2^{p-1}$. The same estimate holds for $\widehat G_p(\xi_0)$ since $|\xi_0|$ stays bounded away from zero. The contours have bounded total length. Equations (3) and (4) therefore bound the undivided contraction by $C\tau^{-1}d^{-2}(1+\tau/8)^k(C'J/d^2)^p$.

Division by $r$ costs at most $C d^{-2}$ for all $r\ge c_2d^2$. At the other end take fixed circles about $+i,-i$ of radius $d$ and allow $r$ to be complex with $|r|\le 2c_2d^2$. For a sufficiently small absolute $c_2$, the same bounds hold there: $D(z)=1+z^2-2rz$ has modulus $O(d)$ on the contours and modulus at least $c_1d^2$ on their reciprocal $d/8$ neighborhoods, by the triangle inequality at the two separated roots of $1+z^2$. The undivided contraction is odd in $r$. The maximum modulus bound for its analytic quotient by $r$ on this parameter disk costs at most $1/(2c_2d^2)$. Substitution of $d=c\tau^2$ proves (2), also at $r=0$.

## Summing the return weights

Choose $K=\lceil20\log(n)/\tau\rceil$, $J=\lceil160/\tau\rceil$. Uniformly for $\tau\ge n^{-1/18}$ and sufficiently large $n$, $K<L/2$ and $2(K+5)/n\le n^{-1/2}$. Since $w_k\le q^k$ and $|b_{k,S}|\le C n^6$ by the Schur and Christoffel–Darboux bounds, the tail after $K$ costs $O(n^{-14}/\tau)$. For $k\le K$, the coefficient-norm remainder of the reverse contraction after $J-1$ terms is bounded by $C12^k[2(k+5)/n]^J$. Its proof by Cauchy's estimate on $|v|=1/[2(k+5)]$ uses only $n\ge4(k+5)$. With these values its sum over $k\le K$ is $O(n^{-15})$ because $20\log 12<50$ and $J/2\ge80/\tau$.

Apply (2) to the nonconstant terms $p=1,\ldots,J-1$. The geometric sum over $k$ costs $O(\tau^{-1})$ since $q(1+\tau/8)\le1-7\tau/8$. Furthermore $C_0J\tau^{-4}/n=O(n^{-1}\tau^{-5})=o(1)$ uniformly. Hence the sum of all such terms is $O(n^{-1}\tau^{-15})$.

The free constant term uses weights $q^k$ instead of $w_k$. For $1\le k\le K$, telescope the products, replacing $(L-m-j)/(L-j)$ by its positive part and bounding all other factors by $q$. This gives
\[
           0\le q^k-w_k\le\frac{k^2}{L-k}q^{k-1}.
\]
The inequality includes $q=0$ with $0^0=1$. By (2) at $p=0$ the resulting error is $O(n^{-1}\tau^{-12})$, using $\sum_{k\ge1}k^2(1-7\tau/8)^{k-1}=O(\tau^{-3})$. The tail of the free geometric series beyond $K$ is $O(\tau^{-10}n^{-35/2})$. The summed free contraction is exactly $\Phi_S$; this proves (1).

In the combined second group the two capacities differ by one. Its second raw mask has relative binomial weight exactly $q$ and its own geometric parameter differs from $q$ by $O(1/n)$ when present. Each $\Phi_S$ is a polynomial numerator in $q,x=r^2$ divided by $|1-qw|^4$, and its $q$ derivative is $O(\tau^{-8})$ on $[0,1-\tau]$ since $|1-qw|\ge\tau$ and the numerator and both polynomial derivatives are bounded. The difference in parameters is therefore absorbed by (1). If the second raw mask is absent its relative multiplier vanishes. The four grouped numerators in the [sign calculation](positive-density-full-columns.md) are at least $c_3\tau^3$, including at $x=0,1$; the positive denominator is at most $16$. Taking $C_*$ large enough that $n\tau^{18}$ exceeds the fixed ratio of the error and margin constants proves the theorem.
