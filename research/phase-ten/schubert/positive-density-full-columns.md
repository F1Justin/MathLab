# Every positive density of selected full-height columns at every node

Fix $\delta>0$. For all sufficiently large $n$, all $m\ge\delta(n-1)$ and **every** positive Jacobi node, the four present grouped mixed coefficients for $m$ selected full-height columns have strictly positive node quotients. The cutoff is uniform in the node and in $m$. This covers the coefficient of each specified $m$-element subset of physical columns of height $n-1$ in the presence of arbitrary short columns. Groups of smaller selected subsets enter the full weighted polynomial separately. The [explicit dense bound](dense-full-columns.md) applies at every rank in its stated range.

In particular there is a common sublinear bound $M(n)=o(n)$ above which all such group signs hold. To construct it, take increasing rank thresholds for $\delta=1/k$ and let $k$ increase with $n$ only after its threshold has been reached. Together with the [fixed number of near-full columns theorem](many-flags.md), this confines every possible unbounded-rank sequence of failures for equal full-height columns to $m\to\infty$ with $m/n\to0$, after passage to a subsequence.

## The limiting functions

Retain $y=-(1-r^2)/4$, $u=\sqrt{1-r^2}$, $a=r+\mathrm i u$, $D(z)=1-2rz+z^2$, $C=(1+rz-\sqrt D)/2$, and $B_S=U_S C+D_S$ from the [first-return calculation](dense-full-columns.md). Here $U_S,D_S$ are the following polynomials in $z$, with $b=r^2+y$.

| $S$ | $U_S$ | $D_S$ |
| --- | --- | --- |
| empty | $1$ | $0$ |
| $\{1\}$ | $1$ | $-rz$ |
| $\{1,2\}$ | $1$ | $-rz-yz^2$ |
| $\{2\}$ | $1+rz$ | $-rz-bz^2$ |

For capacity $L=n-1-\max S$, with $\max\varnothing=0$, set $q=(L-m)/L$ in each present group. After division by $y rA_{n-1}\binom Lm$ the individual mark sums equal, uniformly for $0\le q\le q_0<1$ and at all positive nodes,
\[
 \Phi_S(q,r)+o(1),\qquad
 \Phi_S(q,r)=\frac1{ru}\Im\frac{a^2(U_S(a)+qD_S(a))}{(1-qw)^2},
                       \qquad w=(1+ra)/2 .                         \tag{1}
\]
Endpoint values use continuity. To justify (1) we establish uniformity below before using its signs.

For a polynomial in $C,z$, write $P_{k,S}(z)$ for the polynomial multiplying $\sqrt D$ in $B_S C^k$. If $n>k+3$, its normalized coefficient is
\[
 b_{k,S}=-\frac2r\sum_d [z^d]P_{k,S}(z)\,V_{d+2},\qquad
                               V_j=A_{n-j}/A_{n-1}.                \tag{2}
\]
In the free transfer $V_j^*=\sin(j\theta)/u$, $a=\exp(\mathrm i\theta)$, this is $-2\Im(a^2P_{k,S}(a))/(ru)$. At the double branch value $D(a)=0$, $P_{k,S}(a)$ equals $-\tfrac12\partial_C(B_S C^k)|_{C=w,z=a}$. Summing with weights $q^k$ and differentiating $B_S/(1-qC)$ gives (1).

## Uniform passage from finite rank

There are two bounds for $b_{k,S}$, used at different return counts. In the unit disk $|C(z)|\le1$: the semicircle moment formula gives $A(z)=\mathbb E(1-z(r+\mathrm i uX))^{-1}$, whose real part is greater than $1/2$. Hence $C=1-1/A$ lies in the unit disk. Each $B_S$ is bounded there by an absolute constant. Thus $|[z^n]B_S C^k|\le C_0$ uniformly in $k,n,r$. The Christoffel–Darboux identity at a node gives
\[
 1\le\sum_{j<n}\frac{A_j(r)^2}{h_j}
   =\frac{n(n+1)(n+2)}6 A_n'(r) A_{n-1}(r),\qquad
 h_j=\frac6{(j+1)(j+2)(2j+3)} .
\]
These are the squared norms for the probability weight proportional to $1-r^2$. Their ratios follow from the Jacobi recurrence, with $h_0=1$. The same recurrence has forward coefficient $(n+2)/(2n+1)$ at index $n-1$. Finally $u^2 A_n'=n A_{n-1}$ at the node by Jacobi differentiation. Therefore $|A_{n-1}|\ge\sqrt6\,u/[n\sqrt{(n+1)(n+2)}]$. The [angle brackets](dyck-interior-nodes.md) give $u\ge2/(n+3/2)$ and $r\ge1/[2(n+3/2)]$ at every positive node. Consequently
\[
                         |b_{k,S}|\le C_1 n^6 .                    \tag{3}
\]
The return weights $(L-m)_{\underline{k}}/L_{\underline{k}}$ are at most $q_0^k$. Thus all $k>M\log n$ have total absolute contribution $o(1)$ by (3) if $M$ is sufficiently large depending on $q_0$.

For the remaining indices expand the reverse recurrence in $v=1/n$:
\[
 V_{j+1}=2rV_j-V_{j-1}+\frac{3v}{1-jv}(rV_j-V_{j-1}),\qquad V_0=0,\ V_1=1.
\]
On $|v|\le1/[2(d+3)]$, for $j\le d+1$ its coefficient of the correction has modulus at most three. The sum of absolute coefficients in $r$ of $V_{d+2}$ there is at most $6^{d+1}$ by induction. Cauchy's bound in $v$ shows that truncation before degree $J$ at $v=1/n$ has coefficient norm at most $2\cdot6^{d+1}[2(d+3)/n]^J$ when $d=O(\log n)$. The norm bound $\sum_d\|[z^d]P_{k,S}\|\le C_2 2^k$ follows from the explicit radical expansion in the dense proof. The product in (2) has odd parity in $r$, so division by $r$ preserves its coefficient norm. The resulting truncation error in (2) is at most
\[
                   C_3\,12^k[2(k+5)/n]^J .                        \tag{4}
\]
For $k\le M\log n$, choose $J>M\log12+2$. The sum of the errors tends to zero.

For each fixed $p<J$, the coefficient $b^{[p]}_{k,S}$ of $v^p$ in (2) satisfies, for every $\eta>0$,
\[
              \sup_{0\le r\le1}|b^{[p]}_{k,S}(r)|
                      \le C_{p,\eta}(1+\eta)^k.                    \tag{5}
\]
Here is the argument controlling the coalescent endpoints. Let $G_p(t)=\sum_{j\ge0}[v^p]V_j\,t^j$. Then $G_0=t/D(t)$, and with $E=t\partial_t$ the recurrence gives
\[
 D(t)G_p(t)=3t\sum_{l=1}^p E^{l-1}[(r-t)G_{p-l}(t)]\quad(p\ge1).
\]
Thus $\widehat G_p(t):=\sum_{d\ge0}[v^p]V_{d+2}t^d$ is a rational function with denominator a power of $D(t)$ and polynomial numerator in $r,t$, by shifting $G_p$ two places. The coefficient contraction with $P_{k,S}$ before division by $r$ equals the sum of the residues of $P_{k,S}(z)\widehat G_p(1/z)/z$ at $0,a,\bar a$, as follows by integrating on a large circle. At $r=1$ the last two poles coincide.

At those three locations both algebraic values $C_\pm=(1+rz\pm\sqrt D)/2$ have modulus at most one. At zero they are $0,1$, and at $a,\bar a$ they coincide with $(1+rz)/2$. Around each fixed real parameter $r_0\in[0,1]$ choose small circles enclosing these three points, one circle for each distinct point at $r_0$. On these fixed contours the rational factor stays bounded for $r$ in a sufficiently small complex neighborhood of $r_0$, and the two algebraic values stay below $1+\eta/2$ in modulus by continuity of the unordered pair of quadratic roots. The polynomial $P_{k,S}$ is one half of the signed divided difference of $(U_SC+D_S)C^k$ at $C_+,C_-$. For powers the divided difference is a sum of at most $k+1$ products of these roots; this bound includes coincidence. The contour bound is therefore $C_{p,\eta,r_0}(1+\eta)^k$ with a constant independent of $k$. A finite subcover gives uniformity. Near $r=0$ the undivided contraction is an odd analytic polynomial in $r$ and the bound holds on a fixed complex disk. Cauchy's estimate for its first derivative gives the very same growth bound after division by $r$ on a smaller real interval. This proves (5).

Choose $\eta$ with $q_0(1+\eta)<1$. Then (5) makes the weighted sum of all terms of degrees $1,\ldots,J-1$ in $v$ an $O_{q_0}(1/n)$ error. Degree zero is the free transfer. For every fixed $k$, the difference between $(L-m)_{\underline{k}}/L_{\underline{k}}$ and $q^k$ tends uniformly to zero as $L\to\infty$, with the falling ratio set to zero when $k>L-m$. Both weights are at most $q_0^k$. Applying (5) at $p=0$ and summing the resulting geometric majorant justifies the free series in (1). Together with (3) and (4) this proves the asserted uniform passage.

## Strict signs of the four groups

Put $t=1-q$, $e=1-q/2$, $x=r^2$. Removing the positive denominator $|1-qw|^4$ gives the numerator $J_S$ of (1). Indeed $a(1-q\bar w)=rt+\mathrm i ue$. Multiplication by $1,ra,a^2$ in its square produces the following three normalized imaginary parts:
\[
 T_0=2te,\qquad T_1=x(t+e)^2-e^2,
 \qquad T_2=2(t+e)[x(t+e)-e].
\]
Hence $J_\varnothing=T_0$, and
\[
 \begin{split}
 J_1&=T_0-qT_1=2t^3+q(1-x)(t+e)^2,\\
 J_{12}&=J_1-qyT_2
 =2t^3+q(1-x)(t+e)[t+e/2+x(t+e)/2].
 \end{split}
\]
For the combined second group use the normalization $\binom{n-2}{m}$ of its first mask. The second raw mask has relative binomial factor $(n-2-m)/(n-2)=q$; its own geometric return parameter differs by $O(1/n)$ whenever present. At the endpoint where this factor is zero, that raw mask is absent. Uniform continuity of (1) allows both evaluations at the same $q$. The combined numerator is
\[
          J_1+qJ_2=(1+q)T_0-q^2[T_1+(5x-1)T_2/4].
\]
It is concave as a polynomial in $x$. At $x=0$ its value is $2(1+q)te+q^3 e/4$, and at $x=1$ it is $t^3(2+5q)$. Every displayed group numerator is therefore strictly positive, uniformly on $0\le x\le1$, $0\le q\le1-\delta$. The denominator is bounded above and bounded away from zero there. Finally $y<0$, so these signs of the normalized groups are exactly the outward signs at the actual nodes. This proves the theorem.
