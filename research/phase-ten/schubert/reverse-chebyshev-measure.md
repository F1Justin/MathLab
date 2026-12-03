# Positive Chebyshev coefficients and an obstruction to a common positive quadrature

At a positive Jacobi node $r$ of rank $n$, let $V_i=A_{n-i}(r)/A_{n-1}(r)$ for $1\le i\le n$, with $V_0=0$, and $U_k(\cos\theta)=\sin((k+1)\theta)/\sin\theta$. There is an exact expansion of every $V_i$ in the $U_k$ with nonnegative coefficients. At the largest positive node, however, even after matching leading coefficients, a single positive measure on the free spectral interval cannot represent all depths through the fixed fraction $4095/4096$ of a large rank. An explicit polynomial nonnegative on the entire free interval detects the failure.

## A positive expansion

Use the finite reverse recurrence $V_{i+1}=(2+3/(n-i))rV_i-(1+3/(n-i))V_{i-1}$. Put $\gamma_1=1$, $\gamma_{i+1}=\gamma_i(1+3/(2(n-i)))$, and $W_k=V_{k+1}/\gamma_{k+1}$. Treating the reverse recurrence as a polynomial identity also defines these polynomials off-node. Then
\[
 W_0=1,\quad W_1=2r,\qquad W_{k+1}=2rW_k-(1-\delta_k)W_{k-1},
 \qquad \delta_k=\frac3{(2n-2k+1)(2n-2k+3)} .                  \tag{1}
\]
Indeed $1-\delta_k=4(n-k)(n-k+2)/[(2n-2k+1)(2n-2k+3)]$. Hence $W_L$ is the determinant of the $L$-vertex path matrix with diagonal $2r$ and neighboring entries $-\sqrt{1-\delta_i}$. Expanding by matchings and writing $-(1-\delta_i)=-1+\delta_i$ proves
\[
 W_L(r)=\sum_I\left(\prod_{i\in I}\delta_i\right)
                  \prod_B U_{|B|}(r).                           \tag{2}
\]
Here $I$ ranges over sets of edges sharing no vertex. The components $B$ are the intervals of vertices left after deleting both endpoints of every edge in $I$. The determinant of each remaining free path is $U_{|B|}$. The identity $U_aU_b=\sum_{h=0}^{\min(a,b)}U_{a+b-2h}$ follows by multiplying the finite geometric sums for $U_a,U_b$ on the unit circle. Thus (2) has nonnegative coefficients in the $U$ basis, with coefficient one at $U_L$ and all other degrees at most $L-2$.

In particular
\[
 V_i(\cos\theta)\ge\gamma_i U_{i-1}(\cos\theta)\quad
       (0<\theta<\pi,\ i\theta\le\pi).
\]
Every term in the lower degrees has nonnegative sine in this range. This extends the forward angular comparison to a full first half-wave and supplies its finite-rank factor. For every $L$ the exact uniform error is $\max_{|r|\le1}|W_L(r)-U_L(r)|=W_L(1)-(L+1)$, since $|U_s(r)|\le s+1$ on the interval and equality holds at 1.

## A witness on the actual largest node

Let $r_n$ be the largest Jacobi node. For every sufficiently large $n$ put $\eta=4095/4096$ and $k=\lfloor\eta n\rfloor$. On real polynomials of degree through $k+1$ define the linear functional $\mathcal L_n(U_j)=W_j(r_n)$. Then
\[
 p_k(x)=2(1-x)\big(k+1+U_k(x)\big)\ge0\quad(-1\le x\le1),
 \qquad \mathcal L_n(p_k)<0.                                    \tag{3}
\]
Consequently no nonnegative measure on $[-1,1]$, discrete or continuous, can represent these moments through depth $k+1$. Without normalizing the leading coefficients there is already a first-moment obstruction. Indeed $V_1=1$, $V_2/2=(1+3/(2(n-1)))r_n>1$ for all sufficiently large $n$, whereas the mean of a probability measure on this interval is at most one.

To prove (3), use $U_{k+1}-2U_k+U_{k-1}=-2(1-x)U_k$ and $W_1(r_n)=2r_n$. Equation (1) gives exactly
\[
 \mathcal L_n(p_k)=2(k+1)(1-r_n)-\Delta^2W_k(r_n),\qquad
 \Delta^2 W_k=-2(1-r_n)W_k+\delta_k W_{k-1}.                    \tag{4}
\]
Let $c$ be the first positive $J_1$ zero and $g(t)=2J_1(t)/t$, with $g(0)=1$. The [Jacobi endpoint limit](../../phase-nine/schubert/one-small-double.md) at this node gives $n\arccos r_n\to c$ and, for every fixed $0<y<1$ and $i/n\to y$,
\[
 \frac{V_i(r_n)}n\longrightarrow\frac{g(c(1-y))}{-c g'(c)}.
\]
In particular $2n^2(1-r_n)\to c^2$. The logarithm of $\gamma_i$ is a sum of $3/(2(n-l))+O((n-l)^{-2})$ for $1\le l<i$, hence $\gamma_i\to(1-y)^{-3/2}$. Thus $W_k/n$ and $W_{k-1}/n$ tend to
\[
 H(y)=\frac{(1-y)^{3/2}g(c(1-y))}{-c g'(c)}.
\]
It follows directly from (4), with no differentiation of asymptotic estimates, that
\[
 n\Delta^2 W_k\longrightarrow
    \left[\frac3{4(1-y)^2}-c^2\right]H(y),\qquad
 2n(k+1)(1-r_n)\longrightarrow y c^2.                           \tag{5}
\]
Here $0<c<4$, by the [largest-node bound](../../phase-nine/schubert/two-flag-theorem.md) and the endpoint limit, and $g'(c)<0$ because its first zero is simple. The semicircle integral $g(t)=\mathbb E\cos(tX)$, $\mathbb EX^2=1/4$, gives $|g'|\le1/2$ and $g(t)\ge1-t^2/8$. Take $a=1-y=1/4096$. Then $1/(-c g'(c))>1/2$, $g(ca)>3/4$ and $3/4-c^2a^2>2/3$. Consequently the first limit in (5) is larger than $(2/3)(1/2)(3/4)/\sqrt a=16$, while the second is below 16. Nonnegativity of $p_k$ follows from $|U_k(x)|\le k+1$. This proves the explicit witness.

Since $0\le p_k\le8(k+1)$ and $n\mathcal L_n(p_k)$ tends to a strictly negative number, any signed measure on the same interval representing these moments must have negative mass at least $b/n^2$ for an absolute $b>0$ and every sufficiently large $n$. The obstruction concerns averaging the free transfer at all depths with the same scalar measure. The positive expansion (2) remains available at every single depth. The mixed Schubert quotients include their forward polynomials and drift terms in addition to these reverse transfers.
