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
