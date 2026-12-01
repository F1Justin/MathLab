# Positive signs for clustered cuts at the largest Jacobi node

Let $r$ be the largest positive zero of $A_n=P_n^{(1,1)}/(n+1)$, and let $F_{n,S}$ be the Motzkin excursion polynomial with height strictly positive at each time in a nonempty $S\subset\{1,\ldots,n-1\}$. Write $a=\min S$, $b=\max S$ and $g=|\{a+1,\ldots,b-1\}\setminus S|$. The following give strict outward node signs $F_{n,S}(r)<0$.

* Every single interval $S=\{a,a+1,\ldots,b\}$ has the asserted sign in every rank with a positive node.
* For every $n\ge100$, it suffices that $\max(a,n-b)\ge n/4$ and $g\le n/32$. In particular every nonempty set of marks of span $b-a\le n/32$ works, regardless of its location or cardinality.
* For every $n\ge100$, $g\le\sqrt n/9$ suffices at any location and any span.

These tests include both long cuts together with any short-mask marks whenever the resulting set meets their hypotheses. Summing over any collection of such choices with positive multiplicities preserves the sign.

## The exact arch decomposition

Put $v=(1-r^2)/4$. A positive arch is an excursion between two successive visits to zero with at least one internal time. Its up-down steps contribute $-v$, and its freely shifted interior has polynomial $A_L$ when there are $L$ interior steps between those two steps. All $0<A_i(r)\le1$ for $0\le i<n$, by strict interlacing and the monotone positive run of Jacobi values at the [largest node](../../phase-nine/schubert/extreme-node.md).

Classify an excursion by the distinct arches that contain marked times. If just one arch contains all marks, its initial time is $h<a$, its terminal time is $n-R>b$, and the sum of its weights is exactly
\[
                 -v\sum_{h=0}^{a-1}\sum_{R=0}^{n-b-1}
                             A_h A_R A_{n-h-R-2}.                  \tag{1}
\]
For $s+1$ distinct marked arches with $s\ge1$, the $s$ intermediate returns to zero and $s$ following departures are weakly ordered times strictly between $a$ and $b$. Each falls at an unmarked time. The return and departure may coincide when the arches meet. For fixed $h,R$ there are at most $g^{2s}$ choices, and each choice uniquely identifies the containing arches and the unmarked intervening gaps. The free interior of each arch and every intervening gap has a factor $A_i$ of index below $n$. The contribution of these choices therefore has absolute value at most $v^{s+1} g^{2s} A_h A_R$. All other candidate endpoint lists can be discarded. Setting $D=(\sum_{h<a}A_h)(\sum_{R<n-b}A_R)>0$, the absolute sum with at least two marked arches is bounded by
\[
                      vD\,\frac{vg^2}{1-vg^2}
                     \qquad(vg^2<1).                             \tag{2}
\]
When $S$ is an interval, (1) is the whole polynomial and every summand is strictly negative. This proves the first assertion.

## Explicit Jacobi bounds

Assume $n\ge100$. The [inverse moment bound](../../phase-nine/schubert/two-flag-theorem.md) gives $1-r^2<15/[n(n+3)]$, so $r>99/100$ and $d=(1-r)/2<1/1000$. The normalized Jacobi expansion at one is
\[
 A_m(r)=\sum_{l=0}^m\frac{(-1)^l}{l!(l+1)!}
             \prod_{i=0}^{l-1} (m-i)(m+i+3)d .
\]
Put $T=m(m+3)d$. For $m\le7n/8$ the bound $T\le[15/(2(1+r))](m/n)((m+3)/n)<3$ holds. The absolute terms decrease from $l=1$ onward since successive ratios are at most $T/[(l+1)(l+2)]$. The degree-three lower truncation, for $m\ge3$, is consequently at least
\[
 1-T/2+T^2/12-T^3/144-dT/3,
\]
using the two next factors $T-4d$ and $T-10d$. The cubic without the last correction decreases on $[0,3]$ and equals $1/16$ at three. At $m\le2$ use the first two terms. This gives $A_m>1/20$ for $m\le7n/8$. For $m\le2n/3$ the same estimates have $T<9/5$ and give $A_m>1/4$. For $m\le n/4$ one has $T<3/10$, and already $1-T/2>4/5$.

Suppose first that $\max(a,n-b)\ge n/4$. In the longer endpoint range choose its index ($h$ or $R$) between $\lceil n/8\rceil$ and $\lfloor n/4\rfloor-1$. There are at least $n/10$ choices of weight greater than $4/5$ each, while the weight of that entire endpoint range is at most $n$. The internal degree in (1) is now at most $7n/8$ and its polynomial value exceeds $1/20$. Thus the absolute value of (1) exceeds $vD/250$. When $g\le n/32$, $vg^2<15/4096$ and $15/(4096-15)<1/250$. Equation (2) proves the second assertion. For a short span use $a+(n-b)=n-(b-a)$.

At arbitrary endpoint locations the first-return recurrence at the node gives
\[
 r A_{n-1}=v\sum_{t=0}^{n-2} A_t A_{n-2-t}>v n/64,
\]
by the at least $n/4$ indices $\lceil n/3\rceil\le t\le\lfloor 2n/3\rfloor-2$, where both factors exceed $1/4$. The minimum of $A_i$ over $0\le i<n$ is $A_{n-1}$, so (1) has absolute value greater than $vD\cdot v n/64$. For $g\le\sqrt n/9$, $g^2/(1-vg^2)\le(n/81)/(1-15/(324n))<n/64$. Equation (2) proves the last assertion.

For a composition $\alpha$ formed by the lengths between successive marks and the two endpoints, inclusion–exclusion also identifies $F_{n,S}=(-1)^{|S|}r_\alpha$ under the complete-symmetric specialization $h_i=A_i$, where $r_\alpha=\sum_{\beta\text{ coarsens }\alpha}(-1)^{\ell(\alpha)-\ell(\beta)}h_{\beta_1}\cdots h_{\beta_{\ell(\beta)}}$ is the ribbon Schur function. The reciprocal series gives $e_1=r$ and $e_k=v(-1)^{k-2}A_{k-2}$ for $k\ge2$. Thus the same sign theorems apply to these ribbon evaluations.
