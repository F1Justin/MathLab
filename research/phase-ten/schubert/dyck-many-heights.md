# A rank-independent Dyck test for any fixed number of long columns

Choose $m\ge1$ labelled physical long columns with heights $3\le H_1\le\cdots\le H_m<n$, fixing their physical order when heights coincide. For an original short mask $S_0$ with last time $s$, the extra marked times satisfy $s<j_1<\cdots<j_m$, $j_b\le H_b$. Coincident heights allow several distinct chosen rows in this fixed order. Define $T_p$ by summing $N_p(n,S_0\cup\{j_1,\ldots,j_m\})$ over these choices. Then
\[
 T_p=\sum_{|\alpha|\le2p+m}c_{p,\alpha}
      \binom{H_1-s}{\alpha_0}\binom{H_2-H_1}{\alpha_1}\cdots
      \binom{H_m-H_{m-1}}{\alpha_{m-1}}\binom{n-H_m}{\alpha_m},
       \qquad c_{p,\alpha}\in\mathbb Z_{\ge0}.                     \tag{1}
\]
The coefficients depend only on $p,m,S_0$. Indeed place a Dyck skeleton with $2p$ moves and the $m$ distinct marked times into the $m+1$ row bands after the initial $s$ sites. Within a band, a move can coincide with a single mark, which reads the height immediately after it. The successive marks must satisfy their height deadlines. Once the band allocation, order and coincidences of all events are fixed, choose their distinct occupied times by the independent binomials in (1). An admissible path with its marks determines those choices uniquely.

The first Dyck layer counts $a(n-b)$ for each valid pair of extreme marks $a,b$ of a placement, independent of the intervening marks. The [uniform tail estimate](dyck-degree-reduction.md) therefore still holds with the same constant, for every $m$ and every nonnegative sum of masks. In particular eight pairs suffice to absolute relative precision $1/60000$ at the largest node for all $n\ge20$, and [depth $12i$ suffices at every rank](dyck-interior-nodes.md) at node index $i$. The denominator is the first Dyck count of the chosen group.

With $D$ retained pairs the reduced node sign test is a polynomial of spectral degree $D-1$ and gap degree at most $2D+m$ in $m+1$ nonnegative integer variables. Indeed its $p$th term is a multiple of $[4(n(n+3)-d)]^{D-p}T_p$, whose gap degree is at most $2(D-p)+(2p+m)$. Thus the number of potentially nonzero Newton coefficients in the gaps is at most $\binom{2D+2m+1}{m+1}$, independent of the rank and every height. The board with arbitrary weights must pass this test for the grouped choices of every subset of its long columns.
