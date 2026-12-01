# All Jacobi nodes for dense selections of full-height columns

Take $m\ge1$ selected physical columns, each of height $n-1$. For an original short mask $S$ with last row $s$ (zero for the empty mask), put $L=n-1-s$, and suppose the group is present, $m\le L$. At **every** positive Jacobi node in **every** such rank, its mixed quotient is strictly positive if
\[
 m\ge (10/11)L\quad(S=\varnothing),\qquad
 m\ge (39/40)L\quad(S=\{1\},\{2\},\{1,2\}).                   \tag{1}
\]
The combined height-two group adds the two permitted original masks with their own capacities. These are group signs for a specified number of chosen full-height columns. A board polynomial includes the groups for all smaller chosen subsets as well.

## First returns and unmarked positions

Use $y=(r^2-1)/4$, $D(z)=1-2rz+z^2$ and the first-return series
\[
 C(z)=rz+yz^2A(z)=\frac{1+rz-\sqrt{D(z)}}2,
 \qquad A(z)=(1-C(z))^{-1}.
\]
A return component is a single horizontal step at zero or a positive arch. After the last short mark there are $L$ internal positions. If precisely $k$ of them are at height zero, the $m$ selected columns admit exactly $\binom{L-k}{m}$ increasing choices, also when the heights coincide. The polynomial for this part is $[z^n]B_S(z) C(z)^k$, where
\[
 B_\varnothing=C,\quad B_1=C-rz=yz^2 A,\quad
 B_{12}=B_1-yz^2=B_1 C,\quad B_2=B_{12}+rzB_1.
\]
For a mark at time 1 the first component must be an arch. When times 1 and 2 are both marked this arch must have length at least three. The additional possibility for $S=\{2\}$ is height zero at time 1, which requires an initial horizontal step and then an arch. In each case $B_S$ ends at the first visit to zero after the prescribed prefix, or at the final time. The remaining return components are counted by $C^k$. The identity $B_1C=B_{12}$ follows also from $AC=A-1$.

Write $V_d=A_{n-d}/A_{n-1}$ at a positive node and $b_{k,S}=[z^n]B_SC^k/(yrA_{n-1})$. Dividing the whole group by $y rA_{n-1}\binom Lm$ gives
\[
        \sum_{k=0}^{l}\frac{(l)_{\underline{k}}}{(L)_{\underline{k}}} b_{k,S},
                  \qquad l=L-m.                                  \tag{2}
\]
The factor $y$ is strictly negative, so positivity of (2) gives precisely the required outward sign. The binomial ratio is at most $(l/L)^k$.

## Bounds uniform at every node

Let $\alpha=(2n+1)/(n-1)$, so $V_2=\alpha r$. For $l=0$ and every present group, $b_{0,\varnothing}=b_{0,1}=b_{0,12}=\alpha$, and $b_{0,2}=\alpha+V_3$. In the latter case $n\ge4$ and
\[
 \alpha+V_3\ge1-3/[(n-1)(n-2)]>0
\]
by the reverse three-term recurrence. These formulas follow by extracting the displayed $B_S$ coefficients, and apply whenever the relevant group is present. The empty case at $n=2$ uses $b_{0,\varnothing}=\alpha$ directly.

For the remaining proof take $l\ge1$, so (1) gives $n\ge12$ in the empty case and $n\ge42$ in the decorated cases. From $C^2=B_{12}+rz C$ one gets $b_{1,\varnothing}=\alpha+V_3>0$. The relations among $B_1,B_{12},B_2$ give
\[
 b_{1,1}=\alpha,\qquad b_{1,12}=\alpha-yV_4/r,
 \qquad b_{1,2}=\alpha+V_3-yV_4/r.
\]
Indeed $B_1 C^2=yz^2(A-1-C)$. For $n\ge42$, write $c_j=3/(n-j)\le1/4$ for $1\le j\le3$. Then $V_3\ge-(1+c_2)$ and $V_4/r=(2+c_3)V_3-(1+c_3)(2+c_1)\ge-45/8$. Thus $b_{1,S}\ge-1$ for the three decorated masks, and $b_{0,S}>99/100$ in their range.

Use the sum of absolute coefficients as a norm, with both $r,z$ treated as formal variables. In $C^h$, the part multiplying $\sqrt D$ is a polynomial $P_h(r,z)$ of $z$ degree at most $h-1$, with norm at most $2^{h-2}$ for $h\ge1$. Indeed
\[
 P_h=-2^{-h}\sum_{2q+1\le h}\binom h{2q+1}(1+rz)^{h-2q-1}D^q,
\]
and $\|1+rz\|=2$, $\|D\|=4$. Each coefficient of $z^d$ has parity $d$ in $r$. The polynomial part has $z$ degree at most $h$.

For $k\le l$ all reverse coefficients needed below satisfy $\|V_j\|\le3^{j-1}$. Indeed $V_1=1$, $V_2=(2+c_1)r$, and the recurrence $V_{j+1}=(2+c_j)rV_j-(1+c_j)V_{j-1}$ preserves this bound whenever $c_j\le1/2$. Only $j\le k+2$ in a recurrence step can occur, and $k\le(n-1)/11$, $n\ge12$ ensure $n-j\ge6$. For every power of $z^d$ multiplying $\sqrt D$, extraction uses $[z^{n-d}]\sqrt D=-2y A_{n-d-2}$. Here $n-d\ge2$ and the polynomial parts are of degree below $n$. The product of its $r$ polynomial and $V_{d+2}$ is odd, so division by $r$ leaves the same coefficient norm. Since $|r|<1$, this proves
\[
                    |b_{k,\varnothing}|\le3\cdot6^k .             \tag{3}
\]
For a decorated mask write $B_S=u_SC+d_S$, with $\|u_S\|\le2$, $\|d_S\|\le5/2$, and $z$ degrees at most one and two. The latter bound uses $\|y\|=1/2$ from $y=(r^2-1)/4$. For $k\ge1$ the resulting radical coefficient $u_SP_{k+1}+d_SP_k$ has norm at most $(13/8)2^k$ and $z$ degree at most $k+1$. The same parity and reverse estimate now yields
\[
                       |b_{k,S}|\le30\cdot6^k.                   \tag{4}
\]

In the empty case $6l/L\le6/11$. Equation (3) bounds the absolute sum of $k\ge2$ in (2) by $3(6/11)^2/(1-6/11)=108/55<2$, while $b_{0,\varnothing}>2$ and the $k=1$ term is positive. In the decorated cases $6l/L\le3/20$. Their sum in (2) exceeds $99/100-1/40-30(3/20)^2/(1-3/20)>0$ by (4). This proves (1) throughout the full positive Jacobi spectrum.
