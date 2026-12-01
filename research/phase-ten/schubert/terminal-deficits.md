# A terminal correction for equal and unequal near-full columns

**Every fixed terminal deficit.** For every integer $d\ge0$ and fixed $\delta>0$, at all sufficiently large ranks and all positive Jacobi nodes, every specified set of $m\ge\delta(n-1)$ columns of common height $n-1-d$ has strictly positive outward quotients in all four present short groups. The rank threshold is allowed to depend on $d,\delta$. The statement includes arbitrary short columns and nonnegative weights. It also covers any mixture of the heights $n-2,n-1$ by the effective deadline described below. The proof for all $d$ uses the Fejér bound below. Independently, the [exact Kanako record](../verification/terminal-deficits-0-6.json) proves the complete two-variable inequalities for the first seven deficits.

Choose a fixed integer $d\ge0$. For $m$ selected columns all of height $n-1-d$, a short mask $S$ ending at $s$ leaves the capacity $L=n-1-d-s$. For rank $n>s+d$, count actual visits to height zero only at the available positions $s<j\le n-1-d$. With $q$ marking these visits, the exact generating function for the weighted paths is
\[
 [z^n]\frac{B_S(z)}{1-qC(z)} E_d(z;q),\qquad
 E_d(z;q)=1+(1-q)\sum_{\ell=1}^d A_\ell(r)z^\ell.               \tag{1}
\]
Here $C$ is the first-return series, $B_S$ is its restricted initial component and $A_\ell$ is the unrestricted Jacobi excursion moment. Start with weight $q$ for every interior zero after the short mask. Restore the weights at $n-1,n-2,\ldots,n-d$ to one in that order. The increment at $n-\ell$ only concerns paths visiting zero there. The preceding path, with this terminal zero excluded from its own interior count, has generating function $B_S/(1-qC)$. All later positions have already been restored, so the suffix contributes precisely $A_\ell$. Summing the increments proves (1).

The coefficient of $q^k$ in (1) is weighted by $\binom{L-k}{m}$. Put $\tau=m/L$, $q=1-\tau$, $u=\sqrt{1-r^2}$, $a=r+iu$, $w=(1+ra)/2$ and $y=-u^2/4$. For any fixed density lower bound $\delta>0$, uniformly at all positive nodes and all $\tau\ge\delta$, the raw mask group divided by $y rA_{n-1}\binom Lm$ tends, with error $o(1)$, to
\[
   \Phi_{S,d}(q,r)=\frac1{ru}\Im\frac{a^2\bigl(U_S(a)+qD_S(a)\bigr)E_d(a;q)}{(1-qw)^2}.        \tag{2}
\]
Indeed its fixed-$k$ polynomial is $B_SC^k+\sum_{\ell\le d}A_\ell z^\ell B_S(C^k-\mathbf 1_{k\ge1}C^{k-1})$. Each of the finitely many added shifts in the reverse recurrence has bounded size, and the multiplier $A_\ell(r)$ has parity $\ell$ in $r$. Thus the coefficient-norm truncation, the Schur bound at large $k$ and the odd removable divisor $r$ used in the [positive-density proof](positive-density-full-columns.md) apply with constants depending on $d,\delta$. In the summed radical factor, $E_d$ is independent of the algebraic variable $C$, so multiplies the original divided difference. This gives (2). The combined second raw mask again has exact relative multiplier $q$ and its own geometric parameter differs by $O(1/n)$ when it is present.

For $d=1$ the empty-group limiting numerator is $\tau[2e-e^2+x(\tau+e)^2]$, $x=r^2$, $e=(1+\tau)/2$. This is strictly positive uniformly for $\tau\ge\delta$; it follows at once from $E_1(a;q)=1+\tau ra$ and the first two rotated moments in the [full-height proof](positive-density-full-columns.md). The equal-height empty group at $n-2$ therefore has the outward sign at every positive node for sufficiently large rank at every positive fixed selection density.

## A single bound for all terminal lengths

Fix $q=1-\tau$, $0<\tau\le1$, $x=r^2$, $U=1-x=u^2$, $e=(1+\tau)/2$. Write
\[
 Z_d=\sum_{j=0}^d a^j A_j(r),\qquad B=\Re Z_d,\qquad P=(u/r)\Im Z_d,
 \qquad E_d(a;q)=q+\tau Z_d.
\]
Continuous values are used at $r=0$. Under the beta representation the coefficients $b_k$ of $Z_d$ in $a^{2k}$ are decreasing and strictly discretely convex through their support. With $\delta_j=b_j-2b_{j+1}+b_{j+2}$ after zero extension, we have $\delta_j\ge0$, $\delta_0>0$ and $1\le b_0<4$. The [beta calculation](../../phase-nine/schubert/large-rank-theorem.md) gives the ratio of consecutive positive first differences explicitly as $(j+3/2)(d-j)/[(j+2)(d-j+1/2)]<1$. At $d=0$ one has $\delta_0=1$. The Fejér square gives
\[
     B=\frac{b_0}2+\frac12\sum_{j\ge0}\delta_j
                   \left|\sum_{k=0}^j a^{2k}\right|^2\ge b_0/2.
\]
The sine sum with the same triangular coefficients lies between zero and $(j+1)\cot\theta$ at $\phi=2\theta$. Its term at $j=0$ vanishes, and $\sum_j(j+1)\delta_j=b_0$. Hence
\[
                                0\le P\le b_0-\delta_0<b_0<4.          \tag{3}
\]

For any of the four group multipliers $M$ put $T=(r\tau+iue)^2M$, $J=\Im T/(ru)$. The [full-height signs](positive-density-full-columns.md) give $J>0$. The numerator after adding the terminal segment is
\[
                      J(q+\tau B)+\tau (\Re T/U)P.
\]
For $U>0$, this is strictly positive whenever
\[
        K(M):=(1+\tau)U J+4\tau\Re T\ge0.                         \tag{4}
\]
Indeed $\Re T\ge0$ gives positivity directly. For $A=\Re T/U<0$, (3) makes the numerator strictly greater than $qJ+\tau b_0(J/2+A)$. If $J/2+A\ge0$ this suffices. If $J/2+A<0$, use $b_0<4$ to bound the expression from below by $(1+\tau)J+4\tau A=K(M)/U$.

This last inequality has no dependence on $d$. Direct multiplication gives
\[
   K(1)=4\tau^3 x,\qquad
   K(ra)=xK(1)-U[6e x\tau^2+2e^3U]\le xK(1).
\]
Thus each $M=\alpha-\beta ra$ with $\beta\ge0$ and $\alpha-\beta x\ge0$ passes (4). For the empty and first multipliers $1,1-qra$ the conditions are immediate. Using $a^2=2ra-1$, the double short multiplier is $1-qU/4-q(1-U/2)ra$; its $\alpha-\beta x$ is at least $1-q(x+U/4)\ge0$. For the combined second multiplier put $b_r=(5x-1)/4$. It is $1+q+q^2b_r-q^2(1+2b_r)ra$. Here $1+2b_r=(1+5x)/2>0$ and $b_r-(1+2b_r)x=(3x-1-10x^2)/4\ge-2$, whence $\alpha-\beta x\ge1+q-2q^2\ge0$. This proves strictness up to and including $x=0$.

At $x=1$ we have $Z_d=d+1$ and $\Im Z_d/(ru)\to d(d+1)/2$, since $A_j(1)=1$. The limiting numerator there is $J[q+\tau(d+1)]+\tau\Re(T)d(d+1)/2$, strictly positive: $J>0$ and $\Re(T)=\tau^2 M(1)\ge0$. The four expressions are continuous in $x,\tau$ on $[0,1]\times[\delta,1]$. Their minima are therefore positive for each fixed $d$. Together with uniform convergence in (2) this proves the theorem.

For fixed $d$ all four limiting numerators admit a small two-variable exact test. Represent a complex value by $(f,g)=f+i r u g$ with real polynomials in $x,\tau$. Then $ra=(x,1)$, $a^2=(2x-1,2)$ and
\[
 p_0=1,\quad p_1=ra,\quad
 (j+3)p_{j+1}=(2j+3)ra\,p_j-j a^2p_{j-1},\qquad p_j=A_j(r)a^j.
\]
The desired numerator is the second coordinate of $(r\tau+iue)^2 E_d(a;q)(U_S(a)+qD_S(a))$, with the raw masks combined as in (2). Its degree is at most $d+2$ in $x$ and five in $\tau$. Indeed a pair of real degree at most $k$ and imaginary coordinate degree at most $k-1$ retains these two bounds with added indices under multiplication. The [exact rational checker](check_terminal_deficits.py) interpolates on the corresponding tensor grid, verifies extra off-grid values and checks in the tensor Bernstein basis, optionally subdividing by de Casteljau. On each certified rectangle all coefficients are nonnegative and the required corners strictly positive. The $\tau=0$ corners are exempt since $\tau>0$. The positive top corners alone imply strict positivity throughout the two $x$ edges at every positive local $\tau$ and hence on the whole rectangle. Compactness then gives a positive lower bound once $\tau\ge\delta$.

## A finite terminal rule for unequal heights

Suppose instead $n-1-d\le H_1\le\cdots\le H_m\le n-1$, with $m\ge d$. Put $T=\{n-d,\ldots,n-1\}$. For any prescribed subset $D=\{t_1<\cdots<t_e\}\subseteq T$ of chosen terminal rows, its admissibility is exactly $t_j\le H_{m-e+j}$ for every $j$. All the other chosen rows are at most $n-1-d$ and automatically satisfy their deadlines. For each admissible $D$ force positivity at its rows, and choose $m-e$ rows from the central capacity $L$. Formula (1) for the count of central zeros now uses
\[
 E_{d,D}(z;q)=1+\sum_{\ell=1}^d (v_\ell-q) A_{\ell,D_\ell}(r)z^\ell,
 \qquad v_\ell=\mathbf1_{n-\ell\notin D},\quad
 D_\ell=\{j-(n-\ell):j\in D,\ j>n-\ell\}.                      \tag{5}
\]
The coefficient $A_{\ell,D_\ell}$ is the finite excursion weight with positivity imposed at the displayed suffix positions. To prove (5), again change the zero weight at $n-\ell$ from $q$ to $v_\ell$ in descending time order. The suffix now has exactly the indicated later forced positions. This yields the same product decomposition, and masks excluded by $m-e>L$ have zero binomial weight.

Consequently along any sequence of ranks with $m/(n-1-s)\to\tau\in(0,1]$, the normalized free limit (2) for this height profile is obtained by replacing $E_d$ by the finite mixture of $E_{d,D}$. The common normalization in place of $\binom Lm$ is the number of allowed placements $\sum_{D\;\mathrm{admissible}}\binom L{m-|D|}$. On a subsequence the translated admissible family is fixed since $d$ is fixed. At $0<\tau<1$, the normalized mixture gives each admissible $D$ weight proportional to $\tau^{|D|}(1-\tau)^{d-|D|}$ by the factorial ratios. At $\tau=1$ the mixture is uniform on the admissible $D$ of maximum size: every decrement in $|D|$ multiplies its binomial by $(L-m+|D|)/(m-|D|+1)\to0$, whenever the smaller term is present. At least one maximal term is present when the group exists. These limit statements also follow directly by conditioning on $D$ and applying (2) with the shifted selection count. For fixed $d$ all possible growing height lists therefore reduce to finitely many two-variable numerator tests. For $d=1$ the only effective condition is the tallest height, since every earlier selected row is automatically $\le n-2$.
