# Arbitrarily many full-height columns with both short heights

**Theorem.** There is an absolute $n_0$ such that for every $n\ge n_0$, every choice of nonnegative integers $p,q,k$, and all independent finite nonnegative column weights, the board $1^p,2^q,(n-1)^k$ has $n$ simple negative $Z$-zeros. The number of full-height physical columns has no upper bound. At every positive Jacobi node and every selection count, all present mixed groups have the strict outward signs. No effective value for $n_0$ is asserted here.

The [empty-mask theorem](full-column-radial-moments.md) and [first-row theorem](full-column-first-short-moment.md) cover those groups at all selection counts. The [square-root theorem](square-root-full-columns.md) covers all groups for $m\ge C\sqrt n$. It remains to treat the double short mark and the combined height-two group when $m=O(\sqrt n)$. Throughout $P^S_{n,m}$ is the raw excursion coefficient for $m$ selected full-height columns after the prefix $S$, and $P^1$ denotes $S=\{1\}$. Set $X=1-r^2>0$, $x=r^2$, $y=-X/4$, $A_n(r)=0$, and $L_m=\binom{n-2}m$. We work at large enough ranks that all these small selections are present in every raw mask.

## Two exact short-row identities

In the return decomposition $B_{12}=B_1C$ and $B_2=B_{12}+rzB_1$. The central capacity after both short rows is one less than after row one. Reindexing the actual number of returns shows that the ${1,2\}$ sum is exactly the row-one sum with its zero-return term deleted. Its zero-return term is $[z^n]B_1\binom{n-2}m=yA_{n-2}L_m$. The $rzB_1$ contribution to the second raw mask reduces rank by one and has exactly the first-mask capacity at that rank. Thus
\[
 P^{12}_{n,m}=P^1_{n,m}-y A_{n-2}L_m,\qquad
 P^1_{n,m}+P^2_{n,m}=2P^1_{n,m}-yA_{n-2}L_m+rP^1_{n-1,m}.          \tag{1}
\]
The last factor is evaluated at the root of $A_n$. There $A_{n-2}/(r A_{n-1})=\alpha_n=(2n+1)/(n-1)$. We use the common normalization $yrA_{n-1}L_m$ and denote the normalized $P^1_{n,m}$ and $rP^1_{n-1,m}$ by $U,V$, respectively. The two required signs in this normalization are therefore $U-\alpha_n$ and $2U-\alpha_n+V$.

## Concentration of the signed radial weights

Fix any finite $A>0$. For $m\le A\sqrt n$ and $s=n,n-1$ use the first-row multiplier $H_{m,s}^1(p)$ of the [first-row proof](full-column-first-short-moment.md), with $c^{(s)}_j$ its residue at $-2-j$, $0\le j\le m$, and $C^{(s)}$ its constant at infinity. Uniformly for both ranks,
\[
 \frac{C^{(s)}}{L_m}=-4+O_A((m+1)/n),\quad
 \frac{\sum_j c^{(s)}_j}{L_m}=2n[1+O_A((m+1)/n)],\quad
 \frac{\sum_j(1+m-j)|c^{(s)}_j|}{L_m}\le C_A n(m+1).             \tag{2}
\]
For the first two statements write $s=2N_s+\epsilon_s$, $B_s=N_s+\epsilon_s+3/2$. The normalized $k$th prefactor in (2) of the [first-row proof](full-column-first-short-moment.md), before the radial rational part and $(s-1)/N_s$, is
\[
 a_k=(-1)^k\frac{\binom{s-1}{m-k}}{L_m}\frac{(s)_k(k+2)}{(B_s)_k}.
\]
Here $a_0=2+O_A(m/n)$, and $|a_k|\le C(k+2)(C m/n)^k$ for $k\ge1$. This follows from the adjacent binomial ratios and $(s)_k/(B_s)_k\le3^k$. The constant and $1/p$ coefficients of $(N_s-p)(B_s+p)_k/(p+2)_{k+1}$ at infinity are $-1$ and $N_s+2-k(B_s-3)$, respectively. In particular $\sum c^{(s)}_j$ is exactly its aggregated $1/p$ coefficient; the first two estimates follow.

For the last bound put $l=m-j$ in the [explicit residue formula](full-column-first-short-moment.md). The ratio of its large factorial terms satisfies
\[
 \frac{(s)_j}{j! L_m}\le C_A\frac{m!}{j!}n^{-l},\qquad
 \frac{(B_s-3)_{\underline j}}{(B_s)_j}\le1,\quad
 \frac{(D_s-1)_{\underline l}}{(B_s+j)_l}\le1.
\]
The first inequality uses $m^2/n\le A^2$ to compare the products with powers of $n$; $D_s=N_s+1/2$. The remaining factorial $(j+1)_l/l!$ is at most $m^l/l!$. The outer factor costs $C n$, and the magnitude of the linear bracket is at most $C(m+1)+Cn l/(j+1)$. For its latter term, when $l\ge1$, use $m!/(j+1)!\le m^{l-1}$. Altogether
\[
          |c^{(s)}_{m-l}|/L_m\le C_A n(m+1)(l+1)(1+A^2)^l/l!.
\]
This proves (2).

## Passing to the neighboring rank

Use $N=\lfloor n/2\rfloor$, $\epsilon=n-2N$, $B=N+\epsilon+3/2$ and the moments $\mu_j$ of the actual rank-$n$ node. The exact first-row formulas yield
\[
 U=\frac n{2L_m}\sum_{j=0}^m c^{(n)}_j\mu_{j+1}.
\]
For $V$ write $c'_j=c^{(n-1)}_j$, $C'=C^{(n-1)}$. If $n$ is even the base radial polynomial of rank $n-1$ has series multiplier $(N-p)/N$ relative to $f_n$. Multiplication by $r$ contributes the scalar $x=r^2$. Integration by parts at $f_n(X)=0$ replaces each raw moment $M_{j+1}$ by $[1+(j+2)/N]M_{j+1}$. If $n$ is odd the rank-$n-1$ multiplier is $(B-1)/(p+B-1)$ and no extra $x$ occurs. Its base polynomial at $X$ is $(B-1)M_{B-2}$. Integration of its moments, or partial fractions in $p$, replaces $M_{j+1}$ by $(B-1)(M_{j+1}-M_{B-2})/(B-j-3)$. The normalizing value of the base rank-$n-1$ polynomial, after its parity factor, is precisely $A_{n-1}(r)$. Consequently
\[
 V=\begin{cases}
 C'/L_m+\displaystyle\frac{nx}{2L_m}\sum_j c'_j\gamma_j\mu_{j+1},
        & n\ \text{even},\quad \gamma_j=1+(j+2)/N,\\[3pt]
 \displaystyle\frac{C'-\sum_j c'_j/(B-j-3)}{L_m}
        +\frac n{2L_m}\sum_j c'_j\gamma_j\mu_{j+1},
        & n\ \text{odd},\quad \gamma_j=(B-1)/(B-j-3).
 \end{cases}                                                       \tag{3}
\]
All denominators here are positive for $m\le A\sqrt n$ at large ranks. From (2), replacing $(B-j-3)^{-1}$ by $(B-m-3)^{-1}$ costs $O_A((m+1)/n)$ after normalization by $L_m$. The constant in (3) is therefore $-4+o(1)$ when $n$ is even and $-8+o(1)$ when $n$ is odd. Both sequences $\gamma_j$ are positive and increasing. The [true moment monotonicity](full-column-radial-moments.md) makes $\gamma_j(j+1)(j+2)\mu_{j+1}$ positive and increasing too. The single negative-to-positive crossing and positive comparison mass for $c'_j$ hold independently of which node is chosen. Their weighted sum in (3) is consequently positive at this rank-$n$ node, by the same crossing argument. In particular $V\ge-8-o(1)$ in this range.

## The two scales at the node

It suffices to argue along any putative sequence of failing ranks $n\to\infty$. Bounded $m$ is covered by the [fixed number of near-full columns theorem](many-flags.md), and $m\ge C\sqrt n$ by the square-root theorem. We may pass to $m\to\infty$, $m\le A\sqrt n$. Further pass to one of the following alternatives.

First suppose $X/(m/n)\to0$. For large $m$ the sign crossing of $c^{(n)}_j$ in the first-row formula occurs above $m/2-1$, since $(m+1)(j+2)<(n-2+2\epsilon)(m-j)$ through $j\le m/2-1$. The first-row comparison mass has the quantitative lower bound
\[
 \frac{H^1_{m,n}(-1)-H^1_{m,n}(0)}{L_m}
 \ge \frac{n-1}{m+1}\left[\frac{(N+1)(B-1)}{N(B-2)}-1\right]
 \ge \frac{c}{m+1}.
\]
Here $(n-1)I_1/L_m=(n-1)/(m+1)$ exactly. The lower bound $b_j>p_j$ in the radial theorem gives $\mu_j>1/[XD_j+j(j+1)]$, with $D_j=(N+j+1)(N+\epsilon+1/2-j)\le Cn^2$. Using the increasing crossing value at an index at least $m/2-1$ therefore yields
\[
              U\ge \frac{c n}{m+1}\frac{m^2}{n^2 X+m^2}
                    \longrightarrow\infty .                       \tag{4}
\]
Its denominator after dividing by $nm$ is $nX/m+m/n\to0$. Since $V\ge-8-o(1)$ and $\alpha_n\to2$, both signs in (1) are strict.

Next suppose $X\ge c_0m/n$ for some fixed $c_0>0$ on the subsequence. Put $a=NB\asymp n^2$. For $1\le j\le m+1$ the radial recurrence gives
\[
 \mu_j=\frac{1+o(1)}{Xa},\qquad
 |\mu_{j+1}-\mu_j|\le\frac{C_{A,c_0}}{Xa}\frac{m+1}{n^2 X}.      \tag{5}
\]
Indeed $D_j=a+O((m+1)^2)$, $|D_{j+1}-D_j|=O(m+1)$, and $t_j=j(j-1)/(X D_{j-1})=O_{A,c_0}(m/n)=o(1)$ here. By $b_1=1$ and $0<b_j\le1$, $b_j=1+o(1)$ uniformly. Also $|t_{j+1}-t_j|\le C(m+1)/(n^2 X)$. Taking consecutive differences of $b_{j+1}=1-t_{j+1}b_j$ therefore gives the same uniform bound on $|b_{j+1}-b_j|$ by induction with a contraction factor at most $1/2$. Dividing by $XD_j$ proves (5).

In either sum of (3), or the formula for $U$, replace $\gamma_j\mu_{j+1}$ by its value at $j=m$, taking $\gamma_j=1$ for $U$. By (5), $\gamma_j=1+O_A((m+1)/n)$ and $|\gamma_{j+1}-\gamma_j|\le C/n$, the difference at index $j$ costs at most
\[
 \frac{C(m-j)}{Xa}\left[\frac{m+1}{n^2 X}+\frac1n\right].
\]
Equation (2) shows that the summed error relative to $nL_m/(Xa)$ is at most $C_{A,c_0}[(m+1)^2/(n^2X)+(m+1)/n]=o(1)$. Since $n^2/a\to4$, it follows uniformly on the subsequence that
\[
            U=(4+o(1))/X,\qquad
            V=-4+4x/X+o(1)/X .                                    \tag{6}
\]
For odd $n$, (3) gives $-8+4/X$ in the second expression, equal to $-4+4x/X$. The two signs in (1) now have normalized values $(4-2X+o(1))/X$ and $(2+10x+o(1))/X$, strictly positive throughout $0<X\le1$. Either the ratio $nX/m$ has a subsequence tending to zero or it is bounded below on a subsequence; these comparisons exclude every putative sequence of failures. This supplies the common rank threshold in the theorem. The known short-only signs and the Jacobi endpoint and parity count then give all $n$ simple negative zeros. For all zero weights the unperturbed Jacobi polynomial gives the same conclusion.
