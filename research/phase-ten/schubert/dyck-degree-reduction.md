# A uniform eight-pair reduction for the extreme-node sign

**Theorem.** For every rank $n$ admitting a positive Jacobi node, all $1\le H\le K<n$, every $p,q\ge0$ and all independent nonnegative column weights on $1^p,2^q,H,K$, the signed node quotients of all present mixed groups are strictly positive at the **largest positive Jacobi node**. Thus the board has the strict outward sign there whenever some effective weight is positive. At zero weights the Jacobi polynomial vanishes there. The argument covers all ranks and both heights. The remaining interior Jacobi nodes require additional certificates.

Let $S$ be any nonempty set of marked times, $a=\min S$, $b=\max S$, and let $N_p(n,S)$ be the number of Motzkin excursions with precisely $p$ up steps and $p$ down steps that are strictly above zero at every mark. Write $z=(1-r^2)/(4r^2)$ at a positive Jacobi argument. Then
\[
 \frac{-F_{n,S}(r)}{r^n z}=\sum_{p\ge1}(-z)^{p-1}N_p(n,S),\qquad
                                N_1(n,S)=a(n-b).                   \tag{1}
\]
The same identities hold after any nonnegative aggregation over marked sets. For each $p\ge1$,
\[
 N_p(n,S)\le N_1(n,S)\,C_p\binom{n-2}{2p-2},\qquad
 C_p=\frac1{p+1}\binom{2p}p .                                    \tag{2}
\]
Indeed the first up step must occur by time $a$ and the last down step after time $b$. Once their positions are chosen, there are at most $\binom{n-2}{2p-2}$ choices of the remaining nonhorizontal positions and $C_p$ Dyck skeletons. For $p=1$ every pair counted by $a(n-b)$ works exactly.

At the largest true Jacobi node of every $n\ge20$, the [inverse moment bound](../../phase-nine/schubert/two-flag-theorem.md) gives $n^2z<15/4<4$, because $n(n+3)(1-r^2)<15$ and $3n>15$. Cutting (1) after $p=8$ has absolute error below $N_1(n,S)/60000$, independently of $n,S$. In fact (2) bounds its relative tail by
\[
 \sum_{p\ge9}\frac{C_p4^{p-1}}{(2p-2)!}
 \le\frac{4862\,4^8}{16!}\frac{1}{1-1/20}<\frac1{60000} .
\]
The successive ratios are $8(2p+1)/[(p+2)(2p)(2p-1)]$, decreasing and below $1/20$ for $p\ge9$. For any fixed $B$ and $n^2z\le B$, the corresponding tail is $\sum_{p>D} C_pB^{p-1}/(2p-2)!$. Thus a bounded set of edge frequencies also admits a rank-independent truncation depth.

## A degree bound independent of both heights

Fix one of the short masks $S_0$, with $s=\max S_0$ or $s=0$ for the empty mask. For $s<H\le K<n$ define
\[
 T_p(n,H,K;S_0)=\sum_{s<j\le H,\ j<k\le K}N_p(n,S_0\cup\{j,k\}) .
\]
There exist nonnegative integers $c^{S_0}_{p,i,j,k}$, independent of $n,H,K$, such that
\[
 T_p=\sum_{i+j+k\le2p+2}c^{S_0}_{p,i,j,k}
        \binom{H-s}i\binom{K-H}j\binom{n-K}k .                   \tag{3}
\]
To construct them, choose the Dyck skeleton. Place the two long marks and its $2p$ moves into the row bands $[1,s],(s,H],(H,K],(K,n]$, in weak time order. A move may share a time with one mark, which reads the height immediately after that move. Distinct moves have distinct times and the long marks satisfy strict time order; count each simultaneous move and mark as one occupied time. In the first $s\le2$ positions use the actual times and test the fixed mask. The first long mark lies in the second band and the second long mark in the second or third band. Reject a mark if its height is zero. For any permitted assignment with $i,j,k$ distinct occupied positions in the last three bands, the number of placements is precisely the binomial product in (3). Summing these finite counts proves the representation. There are at most $2p+2$ occupied positions. Equivalently, the transfer on a band of length $L$ is $(I+E)^L=\sum_m\binom Lm E^m$, where $E$ makes one nonempty time and therefore a move or a mark. The expansion stops at $2p+2$.

For $t=n^2z$ put
\[
 \mathcal P(n,H,K,t)=\sum_{p=1}^8(-t)^{p-1}n^{16-2p}T_p(n,H,K;S_0)
                             -\frac1{60000}n^{14}T_1(n,H,K;S_0).
\]
This has degree at most 18 in the three integer gaps $H-s,K-H,n-K$, and degree at most seven in $t$. At every largest actual node where $\mathcal P\ge0$ and the group is present, (1)–(3) prove its strict positive quotient. The strictness uses the strict tail estimate. The second short group permits summing its two original masks with their own lower endpoints. Individual summands can have the opposite sign at real nodes, as shown by the [boundary-layer theorem](two-height-increments.md).

## Certificate on the entire gap cone

For $H\ge3$, put $x=H-3$, $y=K-H$, $w=n-K-1$, so $x,y,w$ range independently over all nonnegative integers. The [integer checker](check_dyck_gap_cone.py) uses $d=n(n+3)(1-r^2)$ and $\Lambda=n(n+3)$, so that $z=d/[4(\Lambda-d)]$. Multiply the degree-seven truncated lower bound by $60000[4(\Lambda-d)]^7>0$. With $w_1=59999$, $w_p=60000$ for $2\le p\le8$, its coefficient of $d^l$ is
\[
 (-1)^l\Lambda^{7-l}\sum_{p=1}^{l+1} w_p\,4^{8-p}
                  \binom{8-p}{l-p+1}T_p .                        \tag{4}
\]
The program constructs (3) by counting one occupied time per transfer. On the final band a state with $U$ previous up steps and $D'$ down steps has $\binom t{p-U}-\binom t{p-U-1}$ completions, $t=2p-U-D'$, by the elementary ballot reflection at height $-1$ in the reversed path. Direct signed-step recurrences on two small boards check the resulting counts at each $p$. Translation of a gap uses Vandermonde convolution. To compute powers of $\Lambda$ in (4), multiplication by a free integer gap uses $x\binom xi=i\binom xi+(i+1)\binom x{i+1}$. Thus (4) is exact in the basis $\binom xi\binom yj\binom wk$.

At every $n\ge20$, the actual largest node has $14<d<15$. The checker establishes both endpoint signs of the anchor independently by truncating $A_n(r)/r^n=\sum_{p\ge0}C_p\binom{n}{2p}(-z)^p$ after $p=7$ and $p=8$, respectively. For $d\le15$ consecutive absolute term ratios are at most $4/((p+1)(p+2))$ from $p\ge1$ onward. Clearing denominators and taking finite differences in $n-20$ gives nonnegative integer Newton coefficients and a positive constant term for the proposed lower sign at 14 and upper sign at 15. The [spectral gap](../../phase-nine/schubert/two-flag-theorem.md) places all later positive-node $d$ values above 30. Hence the bracket singles out the first node.

For each Newton coefficient in the three gaps, substitution $d=(14+15v)/(1+v)$ followed by multiplication by $(1+v)^7$ gives an integer polynomial in $v$ whose coefficient signs certify the entire $d$ interval. In the [zero-shift Kanako record](../verification/dyck-first-origin.json) all four grouped tests have zero failing coefficients over all three nonnegative gaps. Each of the first three groups has a strictly positive constant-gap coefficient throughout the interval. The $\{1,2\}$ group has strictly positive coefficients at gap indices $(1,0,0)$ and $(0,1,0)$, so it is strictly positive whenever $x+y>0$. If $x=y=0$ there is no eligible pair for that mask. At the largest node $rA_{n-1}>0$, so strictness and the tail bound prove all mixed signs. For ranks $n<20$ we have $K\le18$; these are covered by the [all-rank bounded-height certificates](double-large-height.md) and their explicit $H=K=3$ case. Heights $H\le2$ are absorbed in the earlier one-long-column theorem. The inherited single-column signs give the board statement.
