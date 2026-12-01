# All-node signs for at least order $n^{3/4}$ full-height selections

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

The ratio of (1) to any margin is $O(1/(n\tau^4))$. In detail, for $u\le\tau$ we have $b^3\le8\tau^3$ and $h\ge\tau$, and both margin numerators are at least $c\tau^3$. For $u\ge\tau$, $b^3\le8u^3$. Dividing by the short-group numerator costs at most $1/u^2$ and $u\le1$. For the empty group, $u^3\le h$ and $h\ge\tau$. These give $b^3/[h^4(\tau^3+u^2)]$ and $b^3/(h^4\tau)$ both at most $8\tau^{-4}$. Choosing $C_*$ to dominate the absolute constant proves strictness simultaneously for every actual positive node.
