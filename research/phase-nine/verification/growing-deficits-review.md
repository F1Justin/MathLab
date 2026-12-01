# Two growing Schubert deficits on the square-root scale

An independent audit of the [logarithmic-deficit proof](../schubert/growing-deficits.md) gives a wider range. Write $H=n-a,\ K=n-b$.

**Theorem.** There is an absolute $c>0$ such that, for every sufficiently large $n$ and every $1\le b\le a\le c\sqrt n$, the board $1^p,2^q,H,K$ has $n$ simple negative $Z$-roots for all finite nonnegative column weights. Thus every sequence with $a=o(\sqrt n)$ is covered eventually, including $a\le n^{1/3}$ with leading constant one. The rank threshold and $c$ are existential. Deficits that are a positive fraction of the rank remain open.

The proof uses the single-column signs and the four [complete-triangle margins](../schubert/two-flag-theorem.md). Let $r$ be a positive Jacobi node, $u^2=1-r^2$, $y=-u^2/4$, $\Lambda=n(n+3)$, $d=\Lambda u^2$, $R=rA_{n-1}$ and $m=a+5$. In particular $13\le d\le15$ or $d\ge30$ for $n\ge20$. The complete nonempty groups have margin $\epsilon n^2$ for some fixed $\epsilon>0$; the empty group satisfies $u^2 Q_{0,n-1,n-1}/n=4-48/d+O(1/n)$. All estimates below are uniform for $n\ge2a+20$.

## Bounds at both ends of the Jacobi interval

At a node $V_i=A_{n-i}/A_{n-1}$ with $V_0=0,V_1=1$. The backward recurrence extends these functions as polynomials on $[-1,1]$. Write $r=\cos\theta$,
\[
 X_i=rV_i-V_{i-1},\qquad E_i=V_i-U_{i-1},\qquad
 U_{k}(\cos\theta)=\sin((k+1)\theta)/\sin\theta .
\]
The [single-column transfer formula](../schubert/large-rank-theorem.md) for $(X_i,uV_i)$ multiplies by a rotation and $\operatorname{diag}(1+3/(n-i),1)$. Through $i\le a+3$ all partial products are uniformly bounded by the telescoping product of these diagonal norms. Comparing the products with and without the diagonal perturbation, one factor at a time, yields
\[
 |X_i|\le C,\quad |uV_i|\le C,\quad
 |X_i-\cos(i\theta)|\le C(i+1)/n .                         \tag{1}
\]
The unperturbed vector starts at $(r,u)$ and rotates to $(\cos(i\theta),\sin(i\theta))$. At index $0$ use $V_{-1}=-n/(n+3)$, giving $X_0=n/(n+3)$ directly. The forced Chebyshev recurrence gives
\[
 E_i=3\sum_{h=1}^{i-1}U_{i-1-h}X_h/(n-h),\qquad
 |E_i|\le C(i+1)\min(i+1,1/u)/n .                         \tag{2}
\]
Here $|U_k|\le\min(k+1,1/u)$, so also $|V_i|\le C(i+1)$. The special index $-1$, for which $U_{-2}=-1$, has error $O(1/n)$.

On $|r|\le1/2$ we have $V_i,X_i,U_{i-1}=O(1)$, with their first derivatives $O(i+1)$. Differentiate the rotation product and use bounded partial products and a bounded derivative of the rotation. The sine formula treats $U$ directly. Differentiating (2) gives $E_i=O((i+1)/n), E_i'=O((i+1)^2/n)$ in this interval. The latter bounds apply also to $X_i-\cos(i\theta)=rE_i-E_{i-1}$. The Jacobi estimates already proved in the single-column argument give
\[
 |A_s|\le C(1+s)^{-3/2},\qquad |A_s'|\le C(1+s)^{-1/2}
 \quad (|r|\le1/2),
\]
and $|A_s|\le1$ on the full interval by the semicircle integral.

Here is how these bounds apply to division by $r$. Every near-end cut product with a high shift $V_{h+i}$ or $X_{h+i}$ has at most two ordinary factors $A_{l_1},A_{l_2}$ with $l_1+l_2=h$ and $|i|\le2$, times a fixed mask coefficient of degree at most two. A product with no ordinary factor has $h=0$. This follows directly from the tail lengths $n-j,n-k,k-j$ in the [mixed prefix formula](../schubert/two-flag-theorem.md). Write $L$ for the product of these ordinary and fixed factors. On $|r|\le1/2$ the largest $l_i$ is at least $h/2$, hence
\[
 |L|\le C(1+h)^{-3/2},\qquad |L'|\le C(1+h)^{-1/2}.
\]
Thus the derivative of $LV_{h+i}$ or $LX_{h+i}$ is $O(1)$. The derivative with the high factor replaced by $E_{h+i}$ or $X_{h+i}-\cos((h+i)\theta)$ is $O((1+h)^{1/2}/n)$. When the numerator is odd, the mean value theorem gives the same bounds after division by $r$. All cut products have the requisite parity: $A_l$ has parity $l$, $V_i$ has parity $i-1$, $X_i$ has parity $i$, and the coefficient of $v^i$ in a mask polynomial has parity $i$. In the square term, for instance, $A_l\sum_i[v^i]p_S X_{l+i-1}$ is odd. Free-limit differences preserve the same parity.

On $r\ge1/2$ use $1/r\le2$, (1)–(2) and $|L|\le C$ instead. Combining the regions gives the following uniform sizes for the odd normalized products, with $q=h+1$.
\[
 \frac{LV_{h+i}}r=O(q),\quad
 u^2\frac{LV_{h+i}}r=O(1),\quad
 \frac{LX_{h+i}}r=O(1),\quad
 u^2\frac{LE_{h+i}}r=O(q/n),\quad
 \frac{L(X_{h+i}-\cos((h+i)\theta))}r=O(q/n).             \tag{3}
\]
When a bounded-size sum supplies the parity these bounds apply to that sum by the same derivative argument.

## Removing terminal cuts

There are at most $m$ deleted complete rows with last cut $k=n-l,\ 1\le l<b$, and at most $m^2$ additional individual pairs. Before division by $-R$, the deleted row is
\[
 D_k=T_{n,S,k-1}-A_lT_{k,S,k-1}.
\]
For a nonempty mask the first term divided by $R$ is $O(n+m^2)$: its complete single prefix is $O(n)$, and removing the last $O(m)$ summands costs $O(m)$ each by (3). In $A_l T_{k,S,k-1}/R$, the term $(k-s)G_{S,k}$ together with the $q_S A$ term costs $O(nm)$. Apart from its sign the remaining square term is $P/(ry)$ with
\[
  P=A_l\sum_i[v^i]p_S X_{l+i-1}.
\]
Replace $X_j$ by $\cos(j\theta)$ to form $P_0$. Formula (3) gives $(P-P_0)/r=O(m/n)$. The polynomial $P_0$ has degree $O(m)$, norm $O(1)$ on $[-1,1]$, and vanishes at $r=1$ because $p_S(1)=0$ at the endpoint for every nonempty mask. Markov's polynomial inequality therefore bounds $|P_0/r|\le C m^2 u^2$ on $r\ge1/2$, and (3) gives the same bound on the complementary interval. Equivalently this endpoint estimate follows by applying Cauchy's formula to $P_0(\cos(\theta+is))$: if a polynomial has degree $k$ and norm $M$, the maximum principle for $z^kP_0((z+z^{-1})/2)$ gives $|P_0(\cos(\theta+is))|\le M e^{k|s|}$. The second angular derivative is $O(k^2M)$ and the first vanishes at zero.

The square term is consequently $O(m^2+m/(nu^2))=O(m^2+nm)$ since $d\ge13$. Summing the rows and the $O(m^2)$ individual pairs, each $O(m)$ by (3), costs $O(nm^2)$ for every nonempty group. The uniform complete-triangle margin $\epsilon n^2$ survives when $m/\sqrt n$ is small enough.

For the empty mask, multiply the row quotient by $u^2$ before bounding it. The first term costs $O(1+l)$ after this scaling, since its full single quotient is $O(1/u^2)$ and each removed summand has $u^2$-weighted size $O(1)$ by (3). The square term involves $A_l[v^k]A^2/R$ with $y[v^k]A^2=A_{k+2}-rA_{k+1}$, so its weighted size is $O(1)$ by the $X_{l-1}$ bound. In $-D_k/R$ the main term is $+(k+1)A_lV_l/r$. After multiplication by $u^2$, replacing $k+1$ by $n$ costs $O(l+1)$ by (3), and then replacing $V_l$ by $U_{l-1}$ costs $O(l+1)$ using the fourth bound in (3). The restricted triangle is the full triangle **minus** the deleted rows and pairs. Each individual pair has $u^2$-weighted size $O(1)$. We have proved
\[
 \frac{u^2}{n}Q_{0,H,K}
   =4-\frac{48}{d}-u^2 S^*(B,r)+O(m^2/n),\qquad
 S^*(B,r)=\sum_{l=1}^B A_l U_{l-1}/r,\quad B=b-1 .       \tag{4}
\]
Ignoring the order-$n$ term in a deleted empty row would lose this sine sum. If $d\le n$, then $u^2\le1/n$ and $r\ge1/2$ for large $n$. Since $|A_l|\le1,\ |U_{l-1}|\le l$, the sine-sum term is $O(m^2/n)$. The complete margin $4-48/d\ge4/13$ suffices.

## A uniform margin for the sine sum

For every $B\ge0$ and $0<r<1$,
\[
                     u^2 S^*(B,r)\le19/5 .                 \tag{5}
\]
Let $\phi=2\theta$ and use the decreasing discretely convex sine coefficients $b_l$ from the [single-column proof](../schubert/large-rank-theorem.md), with $M=B$. Extend them by zero past $B$. Put $d_l=b_l-b_{l+1}$ and $e_m=(m+1)(d_m-d_{m+1})$ for $1\le m\le B$. The exact triangular sine kernel gives, with $k=m+1$,
\[
 u^2 S^*=\tfrac12\sum_{m=1}^B e_m
       \left(1-\frac{\sin(k\phi)}{k\sin\phi}\right),\qquad
 W=\sum_m e_m=2b_1-b_2\le b_0\le4.                       \tag{6}
\]
Here the factor $1/2$ follows from $(u/r)\sin\phi/[2(1-\cos\phi)]=1/2$. For $0<\psi\le\pi/2$, $\sin(k\psi)/(k\sin\psi)\ge-1/2$. The ratio is nonnegative for $k\psi\le\pi$; otherwise $k\sin\psi\ge2k\psi/\pi\ge2$. Thus for $\phi\le\pi/2$ every summand in parentheses is at most $3/2$.

For $\pi/2<\phi<\pi$, set $\psi=\pi-\phi$. For odd $k$ the ratio is unchanged and again at least $-1/2$, while for even $k$ its absolute value is at most one by the elementary sine inequality. For $B\ge2$, at least $W/5$ comes from odd $k$. Indeed the beta-binomial formula gives
\[
 \frac{d_{m+1}}{d_m}=\frac{(m+3/2)(B-m)}{(m+2)(B-m+1/2)},\qquad
 \frac{e_{m+1}}{e_m}
 =\frac{(m+2)(2m+3)(B-m)}{(m+1)(m+3)(2(B-m)-1)}
 \in[1/2,2]\quad(1\le m<B).
\]
The first rational factor without $B-m$ lies between one and two, and $(B-m)/(2(B-m)-1)$ between $1/2$ and one. Assign each odd $m$ to an adjacent even $m$; no even $m$ is used more than twice and each assigned weight is at most twice its neighbor. This gives the stated lower bound on the even-$m$, odd-$k$ mass. Formula (6) now gives $u^2 S^*\le(19/20)W\le19/5$. For $B=0$ the sum is empty and for $B=1$ it equals $u^2$. This proves (5).

If $d\ge n$, (4) and (5) leave a positive margin of $1/5-48/n-O(m^2/n)$. Together with the small-$d$ range and the nonempty groups this proves all required signs for $m\le c'\sqrt n$ with sufficiently small absolute $c'>0$. Adjusting $c'$ absorbs the fixed $5$ in $m=a+5$. The short and single groups have the inherited signs, and the usual Jacobi node alternation and parity give the stated root count.

The [independent symbolic check](check_power_deficits.py) verifies the parity and free endpoint identities at four masks and 23 offsets, expands 18 deleted empty rows directly, and checks the weight ratios and parity bound using exact beta moments. Its [run record](power-deficits-check.json) accompanies the uniform argument. The original logarithmic proof also has the correct sign in (4) and valid coarser norm and beta-margin estimates.
