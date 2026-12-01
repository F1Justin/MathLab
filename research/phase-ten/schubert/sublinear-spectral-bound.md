# All-node signs for at least order $n^{3/5}$ full-height selections

**Theorem.** There are absolute $C,N$ such that $n\ge N$, $m\ge C n^{3/5}$ suffice for all four present grouped coefficients of any specified set of $m$ full-height columns to have the strict outward sign at every positive Jacobi node. All short-column counts and nonnegative weights are allowed. The proof below first establishes a direct contour estimate at exponent $3/4$, then sums the reverse-order residues before estimating them to obtain the exponent $3/5$. Combined with the [fixed-count theorem](many-flags.md), any unbounded-rank sequence of failures must have, after passage to a subsequence, $m\to\infty$ and $m=O(n^{3/5})$.

There are absolute constants $C_*,N$ such that, for $n\ge N$, any specified set of $m\ge C_*n^{3/4}$ labelled columns of height $n-1$ has strictly positive outward quotients in all four present short groups, simultaneously at all positive Jacobi nodes. This includes arbitrary short columns and nonnegative weights. The contribution of each smaller selected subset to the full weighted board is a separate coefficient. For the full-height family the only possible sequence of failing grouped signs at unbounded ranks therefore has, along a subsequence, $m\to\infty$ and $m=O(n^{3/4})$, by the [fixed-count theorem](many-flags.md).

Write $\tau=m/L$, $q=1-\tau$ at the capacity $L$ of the raw short mask, $u=\sqrt{1-r^2}$, and
\[
                               h=\tau+u^2,\qquad b=\tau+u.
\]
We can assume $n^{-1/4}\le\tau\le1/2$, since a fixed positive density is already covered. All notation for return counts and reverse transfer is as in the [sublinear proof](sublinear-full-columns.md). We shall prove the node-dependent estimate
\[
 \left|\sum_k w_k b_{k,S}-\Phi_S(q,r)\right|
                         \le \frac{C}{n b h^4}.                    \tag{1}
\]
The dependence on $u$ in (1) takes account of both the distance between the branch points and the geometric decay of the return counts away from the largest nodes.

## Contours adapted to the angular distance

For $r\ge1/2$ center the two disks at $a=r+iu$ and $\bar a$ and use the boundary of their union, now with radius
\[
                         d=c\frac{h^2}{h+u}
\]
for a small absolute $c>0$. Here and below constants may depend on this fixed choice. We have $d(d+u)\asymp h^2$, $d+u\asymp b$, and $1/d\le C h^{-2}$ since $h+u$ is bounded. For the first comparison divide $d(d+u)$ by $h^2$ and use $h^2+hu+u^2\asymp(h+u)^2$; for the second use $d+u\asymp h+u=\tau+u^2+u$. On the contour, the distances to the two poles are at least $d$, one equals $d$ and their maximum is comparable to $d+u$. Consequently $|D(z)|\asymp d(d+u)$ there. On the disk of radius $d/8$ about $\xi_0=1/z$ we retain $|D(\xi)|\ge c_1d(d+u)$ because inversion interchanges the two unit poles, scales each distance at $z$ by $1/|z|$, and $1-d\le|z|\le1+d$.

At the center, $|(1+ra)/2|=\sqrt{1-3u^2/4}\le1-3u^2/8$. From $|D(z)|\le d(d+2u)$ and the choice of $d$, the two values $C_\pm(z)$ have modulus at most
\[
            1-3u^2/8+C\sqrt c\,h\le\chi:=1+\tau/16-u^2/4.
\]
In particular $q\chi\le1-3\tau/4-u^2/8$ since $q\ge1/2$. Let $b^{[p]}_{k,S}$ be the contraction at reverse order $p$. The divided difference for $P_{k,S}$ costs at most $C(k+1)\chi^k$. In the nested-disk argument for $G_p$, use $p+1$ disks for the calculation of this particular order. The recurrence multiplier $3\xi/D(\xi)$ costs $CQ$, $Q=1/[d(d+u)]$, while each derivative costs at most $Cp/d$ for $p\ge1$. Expanding the recurrence over all compositions therefore bounds the supremum of $\widehat G_p(1/z)$ by $CQ[C(Q+p/d)]^p$. For $p=0$ the bound is $CQ$. Integration over a contour of length $O(d)$ gives, uniformly also through branch coalescence,
\[
 q^k|b^{[p]}_{k,S}|\le \frac{C(k+1)}b(1-3\tau/4-u^2/8)^k
                \left(\frac{C\max(1,p)}{h^2}\right)^p.            \tag{2}
\]
Indeed $dQ=1/(d+u)\asymp1/b$, $Q\asymp h^{-2}$ and $r^{-1}\le2$.

For $0\le r\le1/2$ the two poles stay separated and their common branch values have modulus at most $\sqrt7/4$. Fixed sufficiently small contour radii give an absolute upper bound $\lambda<3/4$ for both algebraic values. The same fixed-radius argument near $r=0$ on a small complex parameter disk handles the removable divisor $r$ by the maximum modulus principle. Here $h,b$ are bounded above and away from zero. We therefore obtain (2), increasing its absolute constants if necessary, since $q\lambda\le (1-\tau)3/4\le1-3\tau/4-u^2/8$ for all $u\le1$. The estimates on $C_\pm$ also prove the corresponding unweighted version of (2) with the factor $(q\chi)^k$ replaced by $\chi^k$ when $r\ge1/2$, or $(q\lambda)^k$ by $\lambda^k$ when $r\le1/2$.

## The normalized error and the sign margins

Take $K=\lceil20\log(n)/\tau\rceil$, $J=\lceil160/\tau\rceil$. For all sufficiently large $n$, $K<L/2$ and $2(K+5)/n\le n^{-1/2}$ throughout this range. The Schur and Christoffel–Darboux estimate for the finite sum after $K$ and the analytic truncation bound $12^k[2(k+5)/n]^J$ on $k\le K$ are thus still $O(n^{-14}/\tau)+O(n^{-15})$. Both are absorbed in (1). Since $CJ/(nh^2)\le C/(n\tau^3)=o(1)$ uniformly, putting $X=C/(nh^2)$ gives
\[
                    \sum_{p=1}^{J}(pX)^p
                  \le X\sum_{p\ge1}p(JX)^{p-1}=O(X).
\]
After summing $(k+1)(1-3\tau/4-u^2/8)^k=O(h^{-2})$ over $k$, (2) bounds all positive reverse orders by $C/(nbh^4)$. Replacing the falling weight by $q^k$ at order zero costs the same: the discrepancy is at most $k^2 q^{k-1}/(L-k)$, $q\ge1/2$, and the geometric sum with factor $k^2(k+1)$ costs $O(h^{-4})$. The infinite free tail beyond $K$ costs at most $C b^{-1}h^{-2}\exp(-3\tau K/8)$ by reserving half the geometric decay. This proves (1).

The combined second group has two capacities differing by one. Their parameters differ by $O(1/n)$, with their $b,h$ comparable; this observation also covers the narrow transition at $q=1/2$ by the fixed-density result. The rational free expression $\Phi_S=J_S/|1-qw|^4$ has bounded polynomial numerator and numerator derivative and $|w|\le1$. The identity
\[
             |1-qw|^2=\tau^2+q(\tau+q/4)u^2\asymp b^2
\]
gives $|\partial_q\Phi_S|\le C b^{-5}$ throughout the parameter interval. The replacement of the second parameter by the first costs $O(n^{-1}b^{-5})$, absorbed in (1) since $h\le b$. Its exact relative binomial multiplier is $q$.

The [explicit four numerators](positive-density-full-columns.md) give a lower bound $c\tau/b^4$ for the empty group and $c(\tau^3+u^2)/b^4$ for each short group. For the single first and both-short groups this follows directly from their positive expansions. The combined second numerator is concave in $x=r^2$ with its value at $0$ bounded below by an absolute positive constant when $q\ge1/2$ and its value at $1$ at least $2\tau^3$. The linear chord therefore supplies the same lower bound.

The ratio of (1) to any margin is $O(1/(n\tau^4))$. In detail, for $u\le\tau$ we have $b^3\le8\tau^3$ and $h\ge\tau$, and both margin numerators are at least $c\tau^3$. For $u\ge\tau$, $b^3\le8u^3$. Dividing by the short-group numerator costs at most $1/u^2$ and $u\le1$. For the empty group, $u^3\le h$ and $h\ge\tau$. These give $b^3/[h^4(\tau^3+u^2)]$ and $b^3/(h^4\tau)$ both at most $8\tau^{-4}$. This proves the preliminary exponent $3/4$.

## Summing the reverse-order residues before estimating them

Assume now $n\tau^{5/2}\ge C_1$ for a sufficiently large fixed $C_1$, and $q\ge1/2$ as above. The same $K,J$ satisfy $2(K+5)/n\le n^{-1/2}$ for large $n$, since $K=O(n^{2/5}\log n)$. Thus the tail beyond $K$ of the finite sum and the reverse expansion error through $J-1$ are still $O(n^{-14}/\tau)+O(n^{-15})$.

On the original small contours $|r-\xi|\le C(d+u)$ for each $\xi$ in all the nested disks. Every composition term of length $\ell$ in the recurrence therefore costs at most $CQ(d+u)(Cp/d)^{\ell-1}$, where $Q=1/[d(d+u)]$. Indeed the factor $r-\xi$ is included in the holomorphic function to which the nested Cauchy estimates are applied. Hence the order factor $(Cp/h^2)^p$ in (2) can be replaced by $(Cp/d)^p$. In addition the divided difference for a nonempty mask costs only $C(1+kb)\chi^k$ on these contours. All the nonempty masks satisfy $U_S(1)+D_S(1)=0$ at $r=1$. The contour values obey $|z-1|+|r-1|+|C_\pm-1|\le Cb$, so $|U_SC_\pm+D_S|\le Cb$. In the divided difference of $(U_SC+D_S)C^k$, the linear factor contributes $U_SC_+^k$ and the difference of powers contributes at most $C kb\chi^{k-1}$. On the fixed contours for $r\le1/2$, $b$ stays bounded below, and the same bound follows. All statements in this paragraph include $p=0$, with its order factor equal to one.

Since $d^{-1}=c^{-1}(h^{-1}+u h^{-2})\le C\tau^{-3/2}$, we have $CJ/(nd)\le C/(n\tau^{5/2})\le1/2$ on increasing $C_1$. Thus the sum of the absolute estimates for all $p<J$, with weights $n^{-p}$, costs at most twice the preceding zeroth-order envelope. In replacing the falling weights by the geometric weights at **all** retained orders, use the sharper bound
\[
                 0\le q^k-w_k\le \frac{\tau k^2}{L-k}q^{k-1}
                            \quad(1\le k\le K).
\]
It follows by telescoping because $q-\max(0,(L-m-j)/(L-j))\le \tau j/(L-j)$. The geometrically summed error is at most $C\tau/(nbh^4)$ for the empty mask and $C\tau/(nh^4)$ for the short masks: in the latter case the sum of $k^2(1+kb)(q\chi)^k$ is $O(h^{-3}+b h^{-4})=O(b h^{-4})$. Extending the geometric sums at every retained reverse order past $K$ costs $O(b^{-1}h^{-2}e^{-3\tau K/8})$ by the same absolute envelopes.

For each reverse order $p$, the radical polynomial in the geometric sum is exactly the rational function
\[
              \sum_{k\ge0}q^k P_{k,S}(z)
              =-\frac{U_S(z)+qD_S(z)}{2(1-qC_+(z))(1-qC_-(z))}.    \tag{3}
\]
This follows by the divided difference of $(U_SC+D_S)/(1-qC)$ on the small contours, where $q\max|C_\pm|<1$. For (3) we can enlarge their radii to $\tilde d=c' b$, with small fixed $c'>0$ and the earlier $c$ chosen smaller as necessary. On the whole union of the enlarged disks $|C_\pm(z)-w|\le C\sqrt{c'}\,b$ relative to the value $w$ of the nearest center (conjugated at $\bar a$), since $u\le b$. At either center $|1-qw|\ge c_3 b$ by the exact denominator identity. Taking $c'$ sufficiently small shows that neither denominator in (3) vanishes anywhere in the enlarged disks. The integral is unchanged by this contour deformation. The bound for (3) is $C b^{-2}$ for the empty group and $C b^{-1}$ for each short mask, since $U_S+qD_S=O(b)$ there by its vanishing at $(q,r,z)=(1,1,1)$. For $r\le1/2$ the original small fixed contours already give these bounds with $b\asymp1$.

The enlarged contour has length $O(b)$, and $Q=O(b^{-2})$ and $|r-\xi|=O(b)$ on its reciprocal pole neighborhoods. Repeating the nested-disk recurrence estimate there gives $|\widehat G_p(1/z)|\le C b^{-2}(C p/b)^p$ at positive orders. The removable $1/r$ at $r=0$ is handled on the fixed parameter disk as before. Consequently the nonconstant reverse orders after summing (3) are bounded by $C/(n b^4)$ for the empty group and $C/(n b^3)$ for the short groups. Here $CJ/(nb)\le C/(n\tau^2)=o(1)$, so $\sum_{p=1}^J(Cp/(nb))^p=O(1/(nb))$. The constant order is the exact free limit.

The change of capacity in the combined group costs only $O(1/n)$ **relative to its margin**. The two $q$ values differ by $O(\tau/n)$. For its second raw mask $J_2(q,1)=5\tau^3$ by the two endpoint formulas $J_1(q,1)=2\tau^3$ and $J_1(q,1)+qJ_2(q,1)=(2+5q)\tau^3$. Since $J_2$ is a polynomial in $q,x$, subtracting its value at $x=1$ gives $|J_2|\le C(\tau^3+u^2)$ and $|\partial_qJ_2|\le C(\tau^2+u^2)$. On the interval between the two $q$ values all $\tau,h,b$ are comparable. The derivative of $|1-qw|^{-4}$ is $O(b^{-5})$. Dividing the resulting absolute error by the combined margin $c(\tau^3+u^2)/b^4$ costs at most
\[
            \frac Cn\left(\frac{\tau(\tau^2+u^2)}{\tau^3+u^2}+\frac{\tau}{b}\right)=O(1/n).
\]

For the empty group the relative geometric and sampling errors are $O(1/(n\tau))$ and $O(b^3/(nh^4))$, respectively. The latter is $O(1/(n\tau^{5/2}))$ since $b\le2\sqrt h$. For each short group the corresponding relative errors are bounded by
\[
     \frac{Cb}{n(\tau^3+u^2)}
       +\frac{C\tau b^4}{nh^4(\tau^3+u^2)}=O(1/(n\tau^2)).
\]
For $u\le\tau$ use $b\le2\tau$ and $h\ge\tau$. For $u\ge\tau$ use $b\le2u$, $u^2\le h$ and $h\ge\tau$. The polynomially small discarded tails are negligible even against the smallest margin $c\tau^3$. Choosing $C_1$ large makes every relative error strictly below one. Since $L\le n$, the hypothesis follows from $m\ge C_*n^{3/5}$ for an absolute $C_*$. This proves the theorem.
