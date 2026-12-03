# Cubic Gamma rows through shape one

For every $j\ge2$, $3j\le n<4j$, and $0<\kappa\le1$, the row $R_{n,j}^{(\kappa)}$ has three simple negative zeros. For $2\le j\le39$ this also holds at every positive shape and the ordinary endpoint. The proof uses the cubic discriminant on two explicit rectangles for $j\ge40$ and a continuous-shape integer certificate for the remaining 779 rows.

Together with the [quadratic theorem](quadratic-all-cutoffs.md), this gives a constant $\kappa_*>1$ such that **every row of degree at most three is simple and real-rooted for all $0<\kappa<\kappa_*$**. Indeed $j>n/4$ throughout these degree strips. The [uniform proportional theorem](all-shapes-proportional.md) with $\delta=1/4$ covers all sufficiently large ranks, even for arbitrarily large $\kappa$. The finitely many smaller rows have simple negative roots at $\kappa=1$, a condition open in the coefficients, and the minimum of their neighborhood radii is positive. Rows of degree zero and one follow directly from their positive coefficients. This extension beyond one is existential.

Use the positive scaling and translation from [the quadratic strip](quadratic-all-cutoffs.md), with $\lambda=\log(1+\kappa)<7/10$, $h=\lambda(1+\kappa)/\kappa$, $q=\lambda/(j+1)$ and
\[
 A_k=\frac1{k!}[w^{m_k}]U_j(\lambda w)^k\sum_{r\ge0}K_{\kappa+k}(r)w^r,
 \qquad m_k=n-kj,\qquad U_j(z)=\sum_{l\ge0}\frac{j!z^l}{(j+l)!} .
\]
The cubic discriminant has the sign of
\[
 F(u,v)=1-4u-4v+18uv-27u^2v^2,\qquad
 u=A_0A_2/A_1^2,\quad v=A_1A_3/A_2^2.                         \tag{1}
\]
Indeed its normalization divisor is $A_1^2A_2^2>0$. We locate these ratios in two explicit rectangles.

## Coefficient bounds

Put $e=10^{-6}$ and $M=21/20$. The quadratic proof gives the lattice formula and the moment error
\[
 K_p(r)=\frac{\lambda^{r+p}}{r!}\sum_{l\ge1}
 \frac{\Gamma(l+p)}{\Gamma(l+1)}l^r e^{-\lambda l}\quad(r\ge1),\qquad
 \left|\frac{\lambda^{s+1}\sum_{l\ge1}l^s e^{-\lambda l}}{\Gamma(s+1)}-1\right|
 \le2\zeta(s+1)\left(\frac{\lambda}{2\pi}\right)^{s+1}.
\]
The error is below $1/20$ for $s\ge1$ and below $e$ for $s\ge8$. Also
$(l+\kappa)^{\kappa-1}\le\Gamma(l+\kappa)/l!\le l^{\kappa-1}$.
For $r\ge10$ and $k=1,2,3$, the integrand Gamma ratio is at least $l^{\kappa+k-1}$. The resulting ratio $\Gamma(r+\kappa+k)/r!$ is at least $r^\kappa(r+1)\cdots(r+k-1)$. Hence
\[
 K_{\kappa+k}(r)\ge(1-e)r^\kappa(r+1)\cdots(r+k-1),\qquad
 A_0\le(1+e)n^{\kappa-1}.                                         \tag{2}
\]

For $r\ge10$ the polynomial $(l+\kappa)(l+\kappa+1)$ and the upper Gamma-ratio bound give
\[
 K_{\kappa+2}(r)\le(1+e)(r+1)^\kappa
 \left[r+\kappa+1+(2\kappa+1)\lambda+
               \frac{\kappa(\kappa+1)\lambda^2}{r+\kappa}\right]
 \le(1+e)(r+1)^\kappa(r+1+16\kappa/5).
\]
The Gamma factor uses $\Gamma(r+\kappa+1)/r!\le(r+1)^\kappa$. For the second inequality, $(2+1/\kappa)\log(1+\kappa)$ increases to $3\log 2<21/10$, since $\log(1+\kappa)\le\kappa$. Also $(\kappa+1)\lambda^2<1$. At $0\le r<10$ the quadratic proof gives $K_{\kappa+2}(r)\le M(r+3)^{\kappa+1}\le(m_2+1)^{\kappa+1}$ for every $m_2\ge40$. Since $U_j(\lambda)\le(1-q)^{-1}$, we obtain
\[
 2A_2\le\frac{1+e}{(1-q)^2}(m_2+1)^\kappa(m_2+1+16\kappa/5).
                                                                    \tag{3}
\]
By $U_j(\lambda w)\ge1+qw$ coefficientwise, (2) gives
\[
 A_1\ge(1-e)m_1^\kappa[1+q(1-1/m_1)],\qquad
 2A_2\ge(1-e)m_2^\kappa(m_2+1).                                   \tag{4}
\]

Two upper bounds suffice for the other ratio. For $r\ge2$ the same moment estimate gives $K_{\kappa+1}(r)\le M(r+1)^\kappa[1+\kappa\lambda/(r+\kappa)]$. For $r\ge5$ the square bracket is at most $((r+2)/(r+1))^\kappa$ since $\lambda/(r+\kappa)\le1/(r+2)\le\log((r+2)/(r+1))$. For $2\le r\le4$ the bound is at most $M(5\exp(7/20))^\kappa$. When $r=0$, $K_{\kappa+1}(0)=\Gamma(\kappa+1)h^{\kappa+1}\le\exp(\kappa)$ by log convexity and $h\le\exp(\lambda/2)$. At $r=1$ the additional multiplier $(\kappa+1)\lambda/\kappa$ is at most $\exp(\kappa)$. Consequently
\[
             A_1\le M(m_1+2)^\kappa/(1-q).                        \tag{5}
\]
For $r\ge2$, majorize $(l+\kappa)(l+\kappa+1)(l+\kappa+2)$ by $l^3+6l^2+11l+6$. Summing four moments bounds $K_{\kappa+3}(r)$ by $M(r+1)^\kappa$ times
\[
 (r+\kappa+1)(r+\kappa+2)+6\lambda(r+\kappa+1)
                         +11\lambda^2+6\lambda^3/(r+\kappa)
 \le r^2+(46/5)r+21\le(r+5)^2 .
\]
For $r=0$, $K_{\kappa+3}(0)\le 2\cdot3^\kappa\exp(2\lambda)\le8\cdot3^\kappa$. At $r=1$ the multiplier $(\kappa+3)\lambda/\kappa$ is at most four. Both cases satisfy $K_{\kappa+3}(r)\le M(r+5)^{\kappa+2}$. This yields, with $m=m_3$,
\[
                 6 A_3\le M(m+5)^{\kappa+2}/(1-q)^3.               \tag{6}
\]

## Two ratio intervals

Equations (2)–(4) give
\[
 u\le\frac{(1+e)^2}{(1-e)^2}\frac{m_2+1}{2n}
 \left[\frac{n(m_2+1)}{m_1^2}\right]^\kappa
 \frac{1+(16/5)\kappa/(m_2+1)}{[(1-q)(1+q(1-1/m_1))]^2}.         \tag{7}
\]
The product starting at the power in (7) is at most one. Indeed $m_1^2-n(m_2+1)=j^2-n$ and $(j^2-n)/m_1^2\ge(j-4)/(9j)\ge1/10$. The denominator inside the square is $1-L$, with $L=q^2+q(1-q)/m_1\le6\kappa/(5j^2)$. Here $q\le\kappa/(j+1)$, $q\le 7/[10(j+1)]$ and $m_1\ge2j$. Hence $-2\log(1-L)\le5\kappa/(2j^2)$. The logarithm of that product is at most
\[
 \kappa\left[-1/10+\frac{16}{5(m_2+1)}+\frac5{2j^2}\right]<0
\]
as $m_2\ge j\ge40$. For all $n\le4j-1$, $(m_2+1)/(2n)\le j/(4j-1)\le40/159$. If $n\le19j/5$, it is at most $9/38+5/(38j)$. Equation (7) yields $u<63/250$ everywhere and $u<49/200$ on the latter interval.

From (4)–(6),
\[
 v\le\frac{2M^2}{3(1-e)^2(1-q)^4}
 \left(\frac{m+5}{m+j+1}\right)^2
 \left[\frac{(m+2j+2)(m+5)}{(m+j)^2}\right]^\kappa .
\]
The bracket is below one since its denominator minus numerator is $j^2-10j-7m-10>0$. The first ratio increases with $m$ through $j-1$, so it is at most $(j+4)/(2j)\le11/20$. As $q\le7/410$, this gives
\[
        v\le\frac{2M^2}{3(1-e)^2}(410/403)^4(11/20)^2<6/25.       \tag{8}
\]
For $n\ge19j/5$ we have $m\ge4j/5\ge32$. Using (2) for $6A_3\ge(1-e)m^\kappa(m+1)(m+2)$, along with (3) and (4), gives
\[
 v\ge\frac{2(1-e)^2(1-q)^4}{3(1+e)^2}
 \frac{(m+1)(m+2)}{(m+j+1+16\kappa/5)^2}
 \left[\frac{m(m+2j)}{(m+j+1)^2}\right]^\kappa>1/25.             \tag{9}
\]
Indeed the leading factor exceeds $1/2$. The middle factor is at least $4/25$ since $m+j+21/5\le5m/2$. The last is at least $1/2$ because $m+j+1\le2j$, $m\ge4j/5$, $m+2j\ge14j/5$, and $0<\kappa\le1$.

The rectangles are therefore $[0,49/200]\times[0,6/25]$ when $n\le19j/5$, and $[0,63/250]\times[1/25,6/25]$ when $n\ge19j/5$. The function (1) is concave in either variable with the other fixed. Its minimum lies at a vertex of each rectangle. Direct rational substitution gives $F>1/100$ at all eight vertices. The strict positive cubic discriminant gives three distinct real zeros, and positivity of the original coefficients, including the constant term, puts them below zero.

## Finite discriminants

The [checker](check_cubic_shapes.py) writes $\beta=\kappa^{-1}=\beta_0+u$, and $W_b=\prod_{i=0}^{b-1}(1+i\beta)$. It forms the marked coefficient $[v^k]R_{n,j}^{(\kappa)}(1+v)$ as
\[
 \sum_{m=0}^{n-jk}\binom nm G_{n-m,k,j}
                  \sum_{b=0}^{m}{m\brace b}W_{k+b},
\]
where $G_{s,k,j}$ counts partitions of an $s$-set into exactly $k$ blocks of size at least $j$. Choose the complementary $m$ labels, partition them freely, and count the $k$ distinguished large blocks without order. Distinguishing these $k$ among all large blocks gives exactly the translated coefficient. Conditioning on the block containing the first label computes $G$ by integer binomial recurrence. The univariate Stirling sums are shared across thresholds. The checker forms the integer cubic discriminant, then certifies its sign over $u\ge0$ by the same exact Bernstein test as the quadratic proof.

For $\beta_0=0$ the [recorded run](../verification/gamma-cubic-small-all.json) covers every $2\le j\le39$, $3j\le n<4j$. All 779 discriminants had strictly positive monomial coefficients, with highest degree 388. Therefore every $\beta\ge0$ is covered by the same finite identities, including $\beta=0$, the ordinary partition endpoint.
