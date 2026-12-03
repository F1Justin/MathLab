# All selection counts at every fixed terminal deficit

For each integer $d\ge0$ there is an $n_0(d)$ such that throughout $n\ge n_0(d)$, the board
\[
                            1^p,2^q,(n-1-d)^k
\]
has $n$ simple negative zeros for all nonnegative integers $p,q,k$ and all independent finite nonnegative column weights. At every positive Jacobi node each present mixed short group has the strict outward sign for each specified nonempty subset of long columns. The long height is common, and $d$ is held fixed as the rank increases.

Write $P_n^S(w)=\sum_t P^S_{n,t}w^t$ for all full-height choices after the raw short mask $S$ and $D_n^{S,d}$ for the shortened ones. The [terminal return identity](terminal-deficits.md), evaluated at zero-visit weight $(1+w)^{-1}$ and multiplied by $(1+w)^{n-1-d-\max S}$, gives exactly
\[
 D_n^{S,d}(w)=(1+w)^{-d}
 \left[P_n^S(w)+w\sum_{\ell=1}^d A_\ell(r)(1+w)^{\ell-1}
                                            P_{n-\ell}^S(w)\right].        \tag{1}
\]
We set $\max\varnothing=0$. Only ranks above $d+\max S$ occur below.

## The fixed boundary at square-root and larger selections

Positive density is already covered by the terminal Fejér theorem; we also need the uniform $\tau=m/(n-1-d-\max S)\to0$ range where $m\ge C_d\sqrt n$. In the [square-root proof](square-root-full-columns.md), replace the geometric kernel by its product with
\[
                    E=1+\tau\sum_{\ell=1}^d A_\ell(r)\zeta^\ell .
\]
This is a fixed polynomial with coefficients bounded in all the contours there. Before summing the returns it acts by a finite combination of shifts through $d$ and the difference $C^k-\mathbf1_{k\ge1}C^{k-1}$ as in the [one-row transfer](one-terminal-row.md). The parity of $A_\ell$ cancels the shift at the removable divisor $r=0$. Thus the Schur tail and Volterra bounds extend by $d$ fixed indices, the small-circle divided differences have the same $C_d(k+1)$ or $C_d(1+kb)$ estimates, and the enlarged-contour second $q$ derivative has the same bounds since $E$ is linear in $q=1-\tau$. For the combined short mask the capacity shift is still $O(\tau/n)$. At $x=r^2=1$ the shifted raw second numerator is $5\tau^3(1+\tau d)+2\tau^4\sum_{\ell=1}^d\ell$, since its real base term there is $2\tau^3$. It is $O_d(\tau^3)$ with $q$ derivative $O_d(\tau^2)$. Polynomiality in $x,\tau$ supplies the additional uniform $O_d(1-x)$ away from the endpoint. These are exactly the orders needed to transfer that capacity shift.

For the margins put $X=1-r^2=u^2$, $b=\tau+u$, $e=(1+\tau)/2$, $Z=\sum_{\ell=0}^d A_\ell(r)(r+iu)^\ell$. At the geometric pole the corrected numerator is
\[
        (1+\tau\Re(Z-1))J+\tau S_d^*\Re T,\qquad
        T=(r\tau+iue)^2M,\quad J=\Im T/(ru),\quad
        S_d^*=\sum_{\ell=1}^d A_\ell(r)U_{\ell-1}(r)/r .
\]
For fixed $d$, $S_d^*$ is a bounded polynomial after the removable division, and $0\le X S_d^*=(u/r)\Im Z\le b_0-\delta_0<4$ uniformly by (3) of the terminal theorem. In the empty case $J=2e\tau$, $\Re T=x\tau^2-Xe^2$, so the new numerator is at least $\tau[2e(1-O_d(\tau))-e^2(b_0-\delta_0)]\ge c_d\tau$ for small $\tau$. In a short group $|M|\le Cb$, $|T|\le Cb^3$ and $J\ge c(\tau^3+u^2)$. Both corrections relative to $J$ cost $O_d(\tau)$. This preserves the original margins for $n\tau^2\ge C_d^2$. The compact positive-density band covers all larger $\tau$. Bounded $m$ is covered by the earlier [fixed number of near-full columns](many-flags.md).

## Finite shifts of the dilute radial sums

We now take $m\to\infty$, $m\le A\sqrt n$. Use $L_t=\binom{n-2}t$, $y=-X/4$, $a=NB\asymp n^2$, $z=Xa$ and $T(t)=nt/(z+t^2)+n^2z/(z+t^2)^2$ as in the [one-row proof](one-terminal-row.md). Let $J_i(r)$ be any fixed polynomial of parity $i$ and bounded coefficients, with $i$ fixed. Uniformly in the positive rank-$n$ node and $t\to\infty$, $t\le A\sqrt n$,
\[
 \left|\frac{J_i P^1_{n-i,t}}{yrA_{n-1}L_t}\right|\le C(1+T(t)),\qquad
 \frac{J_iP^\varnothing_{n-i,t}}{rA_{n-1}L_t}
   =\frac{J_i A_{n-i}}{rA_{n-1}}\,[1+O(t/n)]
                      +O\big((t/n)(1+T(t))\big).                  \tag{2}
\]
The rank-$n$ node need not be a root of a shifted rank. Bounds include $r\downarrow0$.

To prove (2), reduce rank in pairs after an initial single shift when $i$ is odd. For $s=2N_s+\epsilon_s$, $B_s=N_s+\epsilon_s+3/2$, write $f_s(X)=A_s(r)/r^{\epsilon_s}$ and $M^s_j=\int_0^1 v^j f_s(Xv)\,dv$. At any evaluation, put
\[
   \gamma_{s,j}=\frac{(N_s+j+2)(B_s-1)}{N_s(B_s-j-3)}.
\]
Direct partial fractions of the coefficient multiplier $(N_s-p)(B_s-1)/[N_s(B_s+p-1)]$ give
\[
 M_{j+1}^{s-2}=\gamma_{s,j}M_{j+1}^s
        -\frac{f_{s-2}(X)+(B_s-1)f_s(X)/N_s}{B_s-j-3}.          \tag{3}
\]
Both ranks on the right have the same parity. The initial single shift at $f_n(X)=0$ is formula (3) in the [full short-group proof](full-column-all-short-groups.md). Thus $M^{n-i}$ is a smooth scalar times the true $M^n$, plus finitely many base values of the same parity as $n-i$. On $j\le A\sqrt n$ the moment scalar is bounded with first differences $O_{i,A}(1/n)$; the base coefficients are $O_{i,A}(1/n)$ with first differences $O_{i,A}(1/n^2)$. For odd $i$ the true moment scalar carries, after reinstating the radial parity, the bounded factor $J_i r^{\epsilon_{n-i}-\epsilon_n}$, since $J_i$ is odd. For even $i$ this factor is $J_i$. Every base value $A_{n-v}$ appearing after parity restoration has $v\equiv i\bmod2$. The ratio $J_i A_{n-v}/(rA_{n-1})$ is a bounded fixed-degree polynomial at a node: $A_{n-v}/A_{n-1}=V_v$ has parity $v-1$ and uniformly bounded coefficients by the finite reverse recurrence. A possible $A_n$ term vanishes. These properties remove any small-$r$ loss.

For a first-mark sum the first-row concentration estimates with $s=n-i$ still have normalization $L_t$ up to $1+O_{i,A}(t/n)$. The constant part is $O(L_t)$, the residue sum is $O(nL_t)$ and its first absolute centered moment is $O_A(n(t+1)L_t)$. Inserting the bounded moment scalar increases the summation estimate in (2) of the one-row proof by at most $C_A nt/(z+t^2)$, as seen by subtracting its value at $j=t$. For every base coefficient $g_j$ the residue sum satisfies $|\sum c_jg_j|\le |g_t|\,|\sum c_j|+O(n^{-2})\sum(t-j)|c_j|=O(L_t)$. This proves the first bound in (2).

For the empty sum its constant at infinity divided by $L_t$ is $1+O_{i,A}(t/n)$, directly from the $k=0$ term of (3) of the [empty radial formula](full-column-radial-moments.md) and the binomial ratio for $k\ge1$. By the exact relation (6) of the one-row proof, its residues are first-row residues at rank $n-i+2$ and count $t-1$, times a bounded rational weight with first differences $O(1/n)$. Their unsigned and signed estimates therefore have the same orders in units of $L_{t-1}$, including when a base coefficient $g_j$ of (3) is present. The scalar on the integral at a true node has absolute factor $O(n)$ from the derivative normalization. Applying the same centered-moment estimate as for the first mark bounds the resulting contribution by $C L_{t-1}(1+T(t-1))$ in units of $|rA_{n-1}|$. Since $L_{t-1}/L_t=O(t/n)$ and $T(t-1)\asymp T(t)$, the second assertion of (2) follows.

At all $0\le t<m/2$ the same representations give the coarser $O_{A,d}(n^7L_t)$ absolute bounds in their respective units, using $|\mu_j|\le Cn^3$ and the absolute residue estimates. Whenever these coefficients are convolved with a fixed power $(1+w)^{-h}$, the coefficient at distance $l$ is $O_h((1+l)^h)$. For $m/2\le t\le m$, $T(t)\le C T(m)$ and $L_t/L_m\le(2m/n)^{m-t}$; smaller indices, even with the polynomial factor, contribute $o(n^{-2})$ after division by $L_m$.

## Short masks and the empty mask away from the endpoint

For every nonempty short group the full answer at $m$ in units of $yrA_{n-1}L_m$ has a lower bound $c(1+T(m))$ along both subsequences $nX/m\to0$ and $X\ge c_0m/n$, by the [one-row proof](one-terminal-row.md). Extracting (1) leaves the leading full group and terms of counts at most $m-1$ with fixed shifted rank. At every shifted rank the two exact short-row identities express each raw or combined group by $P^1_s,rP^1_{s-1}$ and $y A_{s-2}\binom{s-2}t$. The factors at shifts $i,i+1,i+2$ have the required parity in (2) or in its fixed-base estimate, since $A_i$ and $rA_i$ have parities $i,i+1$. Hence after binomial summation the total error relative to $yrA_{n-1}L_m$ is $O_{A,d}((m/n)(1+T(m)))+o(1)$. This gives the three short-group signs.

For the empty group away from the endpoint pass to $X\ge c_0>0$ and normalize by $yrA_{n-1}L_{m-1}$. Its full-height leading term is $(16+o(1))/X^2$. All terms of count at most $m-2$ in (1) cost $o(1)$ by (2) and the binomial summation, since $T(t)$ stays bounded over $t\ge m/2$. At count $m-1$ the contribution from expanding $(1+w)^{-d}$ against rank $n$ also costs $o(1)$, since $A_n(r)=0$. The leading term from the rank shifts is therefore
\[
 \frac1y\sum_{\ell=1}^d\frac{A_\ell V_\ell}{r}+o(1)
                           =-\frac4X S_d^*+o(1).
\]
Indeed for fixed $\ell$ the reverse recurrence gives $V_\ell-U_{\ell-1}=O_d(1/n)$ in coefficient norm; $A_\ell(V_\ell-U_{\ell-1})$ is odd, so dividing by $r$ preserves that order. Thus the normalized shortened empty value is
\[
                  \frac4{X^2}[4-XS_d^*+o(1)]>0
\]
by the strict uniform Fejér bound for fixed $d$.

## First marked row after reflection

It remains to handle the empty case on sequences $X\to0$. Reflect the selected rows of a full-height excursion. The omitted selections have a unique least reflected row $h\in[1,d]$. Consequently
\[
         D^\varnothing_{n,m}=P^\varnothing_{n,m}
                    -\sum_{h=1}^d P^{\{h\}}_{n,m-1},             \tag{4}
\]
where row $h$ is forced positive and all subsequent choices come after $h$. Earlier rows have no imposed height condition. This exact separation is useful when the raw return decomposition in (1) has individually large terms.

The last zero before the mark $h$ is at some $0\le i<h$. The first arch after this zero has length strictly greater than $h-i$. Thus with $B_1=C-rz=yz^2A(z)$ and $B_h$ the initial component for the single forced mark $\{h\}$,
\[
 B_h(z)=\left(\sum_{i=0}^{h-1}A_i z^i\right)B_1(z)
             -\sum_{j=2}^{h}(A_j-rA_{j-1})z^j.
\]
In fact the removed arch terms at degree $j$ sum to $y\sum_{i=0}^{j-2}A_i A_{j-2-i}=A_j-rA_{j-1}$ by the excursion recurrence. Applying the full-height return kernel to this identity gives
\[
 P^{\{h\}}_n(w)=
 \sum_{i=0}^{h-1} A_i(1+w)^{i+1-h}P^1_{n-i}(w)
 -\sum_{j=2}^h(A_j-rA_{j-1})(1+w)^{j-h-1}P^\varnothing_{n-j}(w). \tag{5}
\]
In the second sum, the constant term of the series $1/(1-C/(1+w))$ contributes only at rank $n=j$, excluded here. For $n>j$ the remaining positive-degree series is $(1+w)^{-1}C/(1-C/(1+w))$, yielding the extra negative unit of exponent in (5).

Under normalization by $yrA_{n-1}L_{m-1}$, all the first terms of (5) cost at most $C_{A,d}(1+T(m-1))$ by (2) and binomial summation. In every term of the second sum, $(A_j-rA_{j-1})/y$ is the preceding finite sum of Jacobi products, a bounded fixed polynomial of parity $j$. Thus (2) gives the same bound with no inverse power of $X$. Meanwhile (5) in the one-row proof bounds the normalized full empty term below by $c_A n^2 a/(z+m^2)^2$. This tends to infinity when $X\to0$. Its ratios to the two summands of $T(m-1)$ tend to infinity as well, being bounded below by multiples of $na/[m(z+m^2)]$ and $1/X$, respectively. The sum of the finitely many costs in (4) is therefore negligible; the required shortened sign follows. Combining the two $X$ regimes excludes every sequence of dilute failures. The single-column signs, the known purely short groups and the Jacobi endpoint and parity count finish the whole-board theorem.
