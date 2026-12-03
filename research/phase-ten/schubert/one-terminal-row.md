# Removing the final permitted row from full-height columns

**All selection counts.** There is an absolute $n_0$ such that $1^p,2^q,(n-2)^h,(n-1)^k$ has $n$ simple negative zeros for every $n\ge n_0$, arbitrary nonnegative integers $p,q,h,k$ and arbitrary finite nonnegative physical column weights. At a positive Jacobi node, every present group for a specified nonempty subset of long columns has strictly positive outward quotient. The proof below gives an existential common rank threshold.

**Square-root selection range.** There are absolute $C,N$ such that $n\ge N$, $m\ge C\sqrt n$ selected physical columns of common height $n-2$ have all four present short-group signs at every positive Jacobi node. The same selected-coefficient assertion holds for every mixture of heights $n-2,n-1$: a specified ordered set has the effective height of its tallest column, since all but the last selected row must be at most $n-2$ anyway. For each fixed number of selected columns the older [near-full theorem](many-flags.md) applies once rank is large enough depending on that number. Here the upper threshold is independent of $m$.

Use $P^S_n(w)=\sum_m P^S_{n,m}w^m$ for all full-height columns and $D^S_n(w)$ for the common height $n-2$. At $n-1>\max S$, either the path visits zero at the last internal time, in which case the last step is horizontal with weight $r$, or it is positive there. In the latter case allowing that row introduces the additional factor $1+w$. This yields the exact identity
\[
       (1+w)D_n^S(w)=P_n^S(w)+rwP_{n-1}^S(w).                     \tag{1}
\]
For the empty group reflection also gives $D^\varnothing_{n,m}=P^\varnothing_{n,m}-P^1_{n,m-1}$: the omitted choices contain row $n-1$, and reversal makes it the first forced short mark. Equation (1) holds coefficientwise for every raw mask, also at an evaluation point which is not a root of either neighboring rank.

## Proof at $m\ge C\sqrt n$

Put $X=u^2=1-r^2$, $x=r^2$, $\tau=m/(n-2-\max S)$, $q=1-\tau$, $e=(1+\tau)/2$, $b=\tau+u$, $h=\tau+u^2$. The [terminal-return identity](terminal-deficits.md) gives the multiplier $E=1+\tau rz$ on the geometric return kernel. At fixed return index $k$ the added signed term is $rz B_S(C^k-\mathbf1_{k\ge1}C^{k-1})$. This bounded shift leaves the [square-root proof](square-root-full-columns.md) valid with changed absolute constants. In detail (i) the unit-disk Schur and reverse-node envelope costs at most a fixed factor for the index shift, (ii) the unit-circle estimate for algebraic values and Volterra bound applies through $K+4$ instead of $K+3$, and (iii) on the small circles the divided difference still costs at most $C(k+1)$ for an empty mask or $C(1+kb)$ for short masks, times the original exponential envelope. On the enlarged circles $E,\partial_q E$ are bounded and $\partial_q^2 E=0$. Thus the twice differentiated geometric kernel has the same bounds $C b^{-4},C b^{-3}$ in the empty and short cases. All the original inverse and sampling error bounds apply. For the capacity shift only the second raw mask changes parameters by $O(\tau/n)$. At $x=1$ its new raw numerator is $5(1+\tau)\tau^3+\tau^3 M_2(1)=5(1+\tau)\tau^3+2\tau^4$ since $M_2(1)=2\tau$. It and its $q$ derivative are $O(\tau^3+u^2)$ and $O(\tau^2+u^2)$ on the whole angular range by polynomiality. This is exactly the derivative estimate used for that capacity shift.

It remains to check that the new free margins preserve the angular and density orders. Let $T=(r\tau+iue)^2 M$ be a grouped multiplier and $J=\Im T/(ru)$. Its new numerator is $(1+\tau x)J+\tau\Re T$. For the empty group it is $\tau[2e-e^2+x(\tau+e)^2]\ge c\tau$. For each short group $|M|\le Cb$ since it vanishes at $q=r=a=1$ and is a polynomial in these arguments. Also $|r\tau+iue|\le b$. Thus $|\tau\Re T|\le C\tau b^3$. The previous $J\ge c(\tau^3+u^2)$ dominates this perturbation with relative cost $O(\tau)$: when $u\le\tau$ use $b\le2\tau$, and when $u\ge\tau$ use $b\le2u$. This proves the same free lower bounds $c\tau/b^4$ and $c(\tau^3+u^2)/b^4$ at sufficiently small $\tau$. The remaining closed density band is covered altogether by the fixed-deficit theorem. Thus the relative errors for $n\tau^2\ge C_1$ still have sum below one for sufficiently large $C_1,n$, proving the result.

## The size of an individual short mark

Write $L_t=\binom{n-2}t$, $a=NB\asymp n^2$, $z=Xa$. For $t\to\infty$, $t\le A\sqrt n$, put
\[
       T(t)=\frac{nt}{z+t^2}+\frac{n^2z}{(z+t^2)^2}.
\]
At every rank-$n$ positive node, uniformly over this range,
\[
 \frac{P^1_{n,t}}{yrA_{n-1}L_t}\asymp_A T(t),\qquad
 \left|\frac{r^iP^1_{n-i,t}}{yrA_{n-1}L_t}\right|
     \le C_A[1+T(t)]\quad (i=1,2).                              \tag{2}
\]
Here $P^1$ forces row one, before all selected long rows. For $s=n,n-1,n-2$ divide its [explicit residues](full-column-first-short-moment.md) by $(j+1)(j+2)$, obtaining $d_j=c_j^{(s)}/[(j+1)(j+2)]$. The normalization $L_t$ for the three ranks differs from their natural one by $1+O_A(t/n)$. The residues have a single negative-to-positive crossing above $t/2-1$. Their comparison mass $Z=\sum d_j$ and last weight satisfy
\[
        Z/L_t\asymp_A 1/t,\qquad d_t/L_t\asymp_A n/t.             \tag{3}
\]
For the first, the exact $I_1$ part of (4) of the first-row proof contributes $(s-1)/(t+1)$ times $[(N_s+1)(B_s-1)/(N_s(B_s-2))-1]$, in units of $\binom{s-2}t$. This is comparable to $1/t$. The additional positive term is $O(n^2)I_{B_s-1}/L_t$, bounded by $C n/L_t$ because $I_{B_s-1}=(s-t-B_s+1)_t/(B_s-1)_{t+1}\le C/n$ at $t\to\infty$. In particular it is $o(1/t)$. The formula for $d_t$ follows by comparing each product of length $t$ in the explicit residue to its leading power with relative factor between $e^{-C_A}$ and $e^{C_A}$.

One also has
\[
 \sum_{j\ge t/2}(1+t-j)|d_j|\le C_A(n/t)L_t,\qquad
                 \sum_{j<t/2}|d_j|\le n^{-10}L_t                 \tag{4}
\]
along these sequences. For the first apply the factorial tail in (2) of the [full short-group proof](full-column-all-short-groups.md), dividing by denominators of order $t^2$. For the second, retain $\lambda=t^2/n$ in its proof: the bound on $|c_{t-l}^{(s)}|/L_t$ is at most $C_A n(t+1)(1+l)(\lambda^l+\lambda^{l-1})/l!$ for $l\ge1$. For $t\ge(\log n)^4$ its factorial tail defeats every power of $n$; below this threshold use $\lambda\le n^{-9/10}$ and $l>t/2\to\infty$. The argument allows a fixed larger power than 10 as needed.

The rank-$n$ sum is $(n/2)\sum d_j\nu_{j+1}$ with $\nu_j=j(j+1)\mu_j$. For a lower bound fix a sign crossing at $j_0\ge t/2-1$, so that the terms $d_j(\nu_{j+1}-\nu_{j_0+1})$ are nonnegative. The crossing occurs strictly before or at $t$. Independently, the last Abel tail at level $t+1$ is $d_t>0$: writing the sum as $Z\nu_1+\sum_{i=1}^t(\nu_{i+1}-\nu_i)\sum_{j\ge i}d_j$, all tails are positive (before the crossing they are at least $Z$). Hence the sum is at least the larger of $Z\nu_{\lfloor t/2\rfloor}$ and $d_t(\nu_{t+1}-\nu_t)$. The [two-sided moment-slope bounds](radial-moment-slopes.md) give $c_A L_t T(t)/n$. For the upper bound expand at $\nu_{t+1}$, use the uniform slope bound for $t/2\le j\le t+1$, and use (4) and $0<\nu_j\le1$ on the distant tail. This gives $C_A L_t T(t)/n$ since $z\le a=O(n^2)$, and proves the first assertion of (2).

For rank $n-1$, formula (3) of the full short-group proof has a bounded constant, and moments with weights $d_j\gamma_j$ and an extra factor between zero and one, where $\gamma_j=1+O_A(t/n)$ and $|\gamma_{j+1}-\gamma_j|\le C/n$. For rank $n-2$ the base radial coefficient relative to rank $n$ is $(N-p)(B-1)/[N(B+p-1)]$. Its partial fraction after division by $p+j+2$, using $f_n(X)=0$, replaces $M_{j+1}$ by
\[
  \gamma_j M_{j+1}-\frac{f_{n-2}(X)}{B-j-3},\qquad
  \gamma_j=\frac{(N+j+2)(B-1)}{N(B-j-3)}.
\]
The scalar on its moment sum is $nr^2/2$. Its constant part equals $rA_{n-2}/A_{n-1}$ times $[C^{(n-2)}-\sum_jc^{(n-2)}_j/(B-j-3)]/L_t$. Both factors are bounded: $A_{n-2}=\alpha_n r A_{n-1}$, and one replaces the smooth reciprocal by its value at $j=t$ using (2) of the full short-group proof. For either shift, expand the weight at $\gamma_t\nu_{t+1}$. Relative to the original unweighted estimate the extra error after division by $L_t$ is $O_A((n/t)\nu_{t+1}/n)$ before multiplication by $n/2$, by (4). Its contribution costs at most $C_A nt/(z+t^2)$. This proves the remaining two bounds in (2).

## The three nonempty masks

We may take $m\to\infty$, $m\le A\sqrt n$. Normalize throughout by $yrA_{n-1}L_m$. On every potentially failing sequence we can pass to $nX/m\to0$ or $X\ge c_0 m/n$. In the first case $U=P^1_{n,m}/(yrA_{n-1}L_m)\to\infty$ by (4) of the full short-group proof, while $V=rP^1_{n-1,m}/(yrA_{n-1}L_m)\ge-8-o(1)$. Consequently all three full-height short groups have positive normalized values at least $c_A(1+T(m))$, by (2) and the two exact short-row identities. In the second case their normalized values exceed $c/X$ by (6) of the same proof. Since $T(m)\le C_{A,c_0}/X$, this again supplies a fixed positive multiple of $1+T(m)$.

Expand the exact identity (1) at $w=0$. Apart from its leading term $P^S_{n,m}$ its $t<m$ terms are, up to signs, $P^S_{n,t}$ and $rP^S_{n-1,t}$. The two exact short-row identities apply at both ranks, including away from their own roots; their additional explicit terms involve $A_{n-2}$ or $rA_{n-3}$ times $y$ and a binomial. The reverse recurrence bounds their normalized values at this node by a constant (at the second shift $A_{n-3}/A_{n-1}$ is a bounded quadratic). By (2) the total error for $t\ge m/2$ is therefore at most
\[
 C_A\sum_{m/2\le t<m}\frac{L_t}{L_m}(1+T(t))
       = O_A\big((m/n)(1+T(m))\big).
\]
Here $T(t)\le C T(m)$ and $L_t/L_m\le(2m/n)^{m-t}$. At $t<m/2$, include bounded $t$ by using the absolute $C_A n^7 L_t$ bound, in units of $|yrA_{n-1}|$, from the same explicit formulas: $|\mu_j|\le Cn^3$, $\sum |c_j^{(s)}|/L_t\le C_A n(t+1)$, and the two neighbor constants are bounded. The binomial ratio makes their summed cost $o(1)$. Thus the nonempty shortened coefficients have all required signs.

## The empty group

Let $F_{n,m}=P^\varnothing_{n,m}$. Reversal yields $D^\varnothing_{n,m}=F_{n,m}-P^1_{n,m-1}$. We compare in units of $yrA_{n-1}L_{m-1}$, at $m\to\infty$, $m\le A\sqrt n$. Let $c_j$ be the [empty residues](full-column-radial-moments.md) and $e_j=-c_j/[(j+1)(j+2)]$. Their total is strictly positive and their signs cross at most once, from negative to positive. The last Abel tail has size
\[
                e_{m-1}/L_{m-1}\ge c_A n/m,
\]
by the explicit formula (2) there, comparing products of length $m$ against their leading powers within $e^{\pm C_A}$. Hence the normalized $F_{n,m}$ is bounded below by
\[
 \frac{2n}{X}\frac{e_{m-1}}{L_{m-1}}(\nu_m-\nu_{m-1})
                  \ge c_A\frac{n^2a}{(z+m^2)^2}.                 \tag{5}
\]
Indeed every tail in its Abel sum is positive, and multiplication by $-n/(2y)$ converts $\sum e_j\nu_{j+1}$ into its quotient by $yrA_{n-1}$. If $X\to0$, the right side of (5) divided by the two terms of $T(m-1)$ is bounded below by constant multiples of $na/[m(z+m^2)]$ and $1/X$, respectively. Both tend to infinity, because $m=O(\sqrt n)$, $a\asymp n^2$, and $X\to0$. Thus (2) bounds the deleted coefficient by $o(1)$ times $F_{n,m}$.

It remains to consider $X\ge c_0>0$. In (3) of the empty radial proof the constant radial value vanishes at the node. The $1/p$ coefficient of $(p+B)_k/(p+2)_k$ is $k(B-2)$. Since $\binom{n+k}{k}(2)_k/(B)_k\le (k+1)3^k$ at $k\le A\sqrt n$, the $k=1$ term dominates the sum of residues at infinity, giving
\[
              -\sum_{j=0}^{m-1}c_j/L_{m-1}=(2+o(1))n .
\]
In detail the first term is $\binom{n+1}{m-1}(n+1)2(B-2)/B$, and the terms $k\ge2$ cost $O_A(m/n)$ of it by the adjacent binomial ratio. Also $\sum_j(1+m-1-j)|c_j|/L_{m-1}\le C_A nm$. Indeed compare the empty residue to the first-row residue (3) at rank $n+2$, selection count $m-1$, with radial parameters $B+1,D+1,N+1$. The linear brackets agree. The large products cancel by $(n+1)_{j+1}=(n+1)(n+2)_j$, $(B-2)_{\underline{j+1}}=(B-2-j)(B-2)_{\underline j}$ and $(B+1)_{m-1}/(B)_m=1/B$. This yields the exact identity
\[
       c^{\varnothing}_{n,m,j}
          =-\frac{(N+1)(B-2-j)}{B(N+j+3)}\,c^1_{n+2,m-1,j}.     \tag{6}
\]
Together with the first-row concentration bound this proves the claimed absolute estimate. By (5) of the full short-group proof, $\mu_{j+1}=(1+o(1))/(Xa)$ near its last index, and replacing every $\mu_{j+1}$ by $\mu_m$ incurs $o(nL_{m-1}/(Xa))$ in their signed sum. It follows that the normalized $F_{n,m}$ is $(16+o(1))/X^2$, while the normalized $P^1_{n,m-1}$ is $(4+o(1))/X$. Their difference has strictly positive sign since $X\le1$.

The two alternatives $X\to0$ and $\inf X>0$ cover a subsequence of every putative failure. This closes the increasing dilute selection range. Bounded counts and counts at least $C\sqrt n$ were covered above. For mixed long heights use the specified tallest-column reduction in the statement; the short-only terms and the Jacobi endpoint and parity count then give the asserted number of simple negative roots.
