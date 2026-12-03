# Arbitrary mixtures of the top three Schubert heights

There exists an absolute $N$ such that for every $n\ge N$ the board
\[
                 1^p,2^q,(n-3)^{k_2},(n-2)^{k_1},(n-1)^{k_0}
\]
has exactly $n$ simple negative roots for all nonnegative integers $p,q,k_0,k_1,k_2$ and all independent finite nonnegative physical column weights. At each positive Jacobi node and each specified nonempty selection of long columns all present short groups have their strict outward signs.

Fix the ordered selected physical columns, with any fixed order for ties. Only their last two deadlines can constrain the last two internal rows. If their maximum is $n-3$ or $n-2$, their permitted placements are those of the common maximum height. If their maximum is $n-1$ and the preceding height is $n-2$ or $n-1$, all placements obey the deadlines. These cases are covered by [all common fixed deficits](equal-terminal-all-counts.md). A single selected column is covered as well. The sole additional pattern has last height $n-1$ and preceding height $n-3$. Exactly the placements using **both** rows $n-2,n-1$ violate a deadline.

## Positive selection density

Write $\tau=\lim m/(n-1-\max S)$ on a subsequence and set $q=1-\tau$. For $\tau>0$, the [finite terminal rule](terminal-deficits.md) allows just the terminal subsets $\varnothing,\{n-1\},\{n-2\}$ in this pattern. For $0<\tau<1$ their normalized binomial weights converge to $q/(1+\tau),\tau/(1+\tau),\tau/(1+\tau)$; here the undivided weights were $q^2,\tau q,\tau q$. At $\tau=1$ only the two maximal one-row patterns contribute and their limiting weights are each $1/2$. Let $y=-X/4$, $X=1-r^2$, $x=r^2$. For these three patterns the respective terminal returns in the geometric kernel are
\[
 1+\tau(rz+A_2z^2),\qquad
 1-qr z+\tau y z^2,\qquad 1+\tau r z-qA_2z^2 .
\]
Indeed forcing the last row changes the suffix of length two to its positive internal component $A_2-r^2=y$. Thus their mixture is simply
\[
                         E(z)=1+\omega(rz+y z^2),\qquad
                         \omega=\frac{\tau^2}{1+\tau}.                 \tag{1}
\]
The same factor works for each raw mask, including the combined group. For the latter, decreasing the central capacity by one gives a relative binomial factor converging to $q$: the ratio for each feasible terminal count $e$ is $(L-m+e)/L$, which tends to $q$ for all $e$, also at $\tau=1$. The relevant common normalization is the number of allowed row placements after the earlier short mask.

Put $a=r+i\sqrt X$, $p_*=1-X/2$. The normalized imaginary part of $ra+ya^2$ is $p_*$ after division by $r\sqrt X$, and its real part is $xp_*+X/4\ge0$. In the notation of the terminal theorem take $T=(r\tau+i\sqrt X(1+\tau)/2)^2M$ for any of the four full group multipliers, $J=\Im T/(r\sqrt X)>0$. Its established inequality $(1+\tau)XJ+4\tau\Re T\ge0$ gives
\[
 \frac{\Im(TE(a))}{r\sqrt X}
  =(1+\omega(xp_*+X/4))J+\omega p_*\Re T
  \ \ge\ J[1+\omega(xp_*+X/4)-\tau Xp_*/4]\ \ge\ 3J/4 .           \tag{2}
\]
Parity and continuity give this inequality at both spectral endpoints of the free limit. Uniform finite-rank convergence on each fixed positive-density band now gives the actual signs. Its use at $\tau=1$ was justified by the maximal terminal patterns.

## Dilution

For bounded $m$ use the fixed number of near-full columns theorem. Write $P^S_{n,m}$ for the unrestricted full-height coefficient and $W^S_{n,t}$ for paths with both terminal rows forced positive and $t$ additional selected rows after the short mask and before the last two rows. The desired raw coefficient is $P^S_{n,m}-W^S_{n,m-2}$. The exact generating polynomial of the omitted choices is
\[
 W^S_n(w)=(1+w)^{-2}(P_n^S(w)-rP_{n-1}^S(w))
                              -y(1+w)^{-1}P_{n-2}^S(w).              \tag{3}
\]
In the terminal rule with both rows forced the multiplier at zero-visit weight $v$ is $1-v(rz+yz^2)$. Use $v=(1+w)^{-1}$ and central capacity $n-3-\max S$ to obtain (3). In the empty case reflection gives the shorter identity $W^\varnothing_{n,t}=P^{12}_{n,t}$ for all $t$.

If $m\to\infty$, $m\le A\sqrt n$, normalize by $y rA_{n-1}$ and use $L_t=\binom{n-2}t$ and $T(t)$ of the [fixed-deficit proof](equal-terminal-all-counts.md). For each nonempty short group (3), its two short-row identities and its rank-shift estimates bound the normalized omission at $m-2$ by $C_A L_{m-2}(1+T(m-2))$. The full group is bounded below by $c L_m(1+T(m))$ along each of the two dilute subsequences in that proof, so the omission has relative cost $O_A((m/n)^2)$. The empty-group omission $P^{12}_{n,m-2}$ satisfies the same upper bound by reflection. In units of $L_{m-1}$ the unrestricted empty group dominates $1+T(m-1)$ when $X\to0$ and exceeds a fixed positive constant when $\inf X>0$; $T(m-1)$ stays bounded in the latter range. Since $L_{m-2}/L_{m-1}=O(m/n)$ this omission is also negligible.

Finally take $m/\sqrt n\to\infty$, $m/n\to0$. Write $\tau=m/L$ for the appropriate full capacity. The subtracted coefficient has count $m-2$, capacity $L-2$ and density $\tau'=(m-2)/(L-2)\sim\tau$. The ratio of its binomial normalization to the full one is exactly $m(m-1)/[L(L-1)]=O(\tau^2)$. By the [square-root contour theorem](square-root-full-columns.md), the full free margins in units of $y rA_{n-1}\binom Lm$ have orders at least $c\tau/b^4$ and $c(\tau^3+u^2)/b^4$ in the empty and short groups, respectively, with $u^2=X$, $b=\tau+u$. At $n\tau^2\to\infty$ the corresponding errors are little-$o$ of those margins.

The subtracted kernel has the extra fixed polynomial $E_f=1-(1-\tau')(rz+yz^2)$. It leaves the same inverse-order and sampling error bounds as in the [fixed-deficit transfer](equal-terminal-all-counts.md): its degree and coefficients, first two geometric derivatives and powers of its bounded shifts are uniformly bounded, and its shifts have the required parity. For its size use $e'=(1+\tau')/2$, $T'=(r\tau'+iue')^2M_S$ with each individual raw $M_S$. We have $|\Re E_f|\le C$ and $|\Im E_f|/(ru)\le C$. In the empty case $|\Im T'|/(ru)=2e'\tau'$, $|\Re T'|\le Cb^2$. Consequently the subtracted limiting numerator is $O(\tau+u^2)$. For each short mask $M_S=O(b)$ and $|\Im T'|/(ru)=O(\tau^3+u^2)$: the latter numerator is a fixed polynomial in $r^2,\tau'$ and at $r=1$ is $2\tau'^3$ for the first and two-short masks or $5\tau'^3$ for raw mask two. Its real part is $O(b^3)=O(\tau^3+u^2)$. Thus after division by the pole denominator its normalized size is at most $C(\tau+u^2)/b^4$ for empty and $C(\tau^3+u^2)/b^4$ for every short mask, with the same bounds on the corresponding actual coefficients by the contour errors. Here $b$ at $\tau'$ is comparable to that at $\tau$, and an additional one-unit capacity adjustment in the second raw mask has the same property. Multiplication by the binomial ratio $O(\tau^2)$ costs $O(\tau)$ of the full empty margin and $O(\tau^2)$ of the short margin. This gives all dilute signs. Each possible failure sequence has a subsequence in one of the covered regimes, proving the common rank threshold. The standard endpoint and parity count gives the whole-board root statement.
