# Four large blocks at the ordered point

For every \(j\ge2\) and \(4j\le n<5j\), the ordered set-partition row \(R^{(1)}_{n,j}\) has four distinct negative zeros. The uniform estimates below apply to every \(j\ge12\). Schubr's all-order theorem covers \(2\le j\le4\). The remaining 56 integer rows, with \(5\le j\le11\) and \(n\le54\), are the finite Sturm calculations specified at the end. Together with the quadratic and cubic strip theorems this covers every finite ordered row of degree at most four. [Schubr's theorem](../../phase-nine/ordered/schubr-audit.md) · [Quadratic strip](quadratic-all-cutoffs.md) · [Cubic strip](cubic-all-cutoffs.md)

## A common translation of rank and cutoff

Write \(\rho=\log 2,\ c=(1+\rho)/2\), so \(5/6<c<17/20\). In the translated mark \(1+v\), let \(a_k\) denote the coefficients after the same positive common and geometric factors as in the ordered cubic calculation, with the additional geometric factor \(U_j(\rho)^{-k}\). Explicitly, \(m_k=n-jk\) and
\[
 a_k=\frac{(2\rho)^{k+1}}{U_j(\rho)^k}
 [w^{m_k}]U_j(\rho w)^k(2-e^{\rho w})^{-k-1},
 \qquad U_j(z)=\sum_{\ell\ge0}\frac{j!\,z^\ell}{(j+\ell)!}.
\]
The single-pole numerator has linear correction \(c(k+1)\) in its effective argument. Consequently all five centers are given by one translation,
\[
 M_k=m_k+c(k+1)=(n+c)-k(j-c).
\]
Take \(M=M_2,\ u=(j-c)/M,\ r=1-u\) and \(b_k=k!a_k/M^k\). For \(j\ge12\) one has
\[
 M>26,\qquad 59/200<u<1/2.
\]
Indeed \(u>(20j-17)/(60j+31)\ge223/751>59/200\). Here \(M_1/M=1+u,\ M_3/M=r,\ M_4/M=1-2u\).

## Finite coefficient estimates

Put \(\epsilon=10^{-5}\). We will prove
\[
\begin{array}{ll}
 |b_0-1|\le\epsilon, &
 1+u-1/200\le b_1\le 1+u+1/50000,\\
 1-3/250\le b_2\le1+\epsilon, &
 r^3-9/500\le b_3\le r^3+\epsilon,\\
 b_3\ge(23/25)r^3, &
 0<b_4\le(251/250)(1-2u)^4 .
\end{array}                                                    \tag{1}
\]
Let \(B_{k,m}=(2\rho)^{k+1}[w^m](2-e^{\rho w})^{-k-1}\), zero for \(m<0\), and \(\eta_m=B_{0,m}\). If \(\prod_{h=1}^k(x+h)=\sum_s C_{k,s}x^s\), put
\[
 Q_k(m)=\sum_{s=0}^k C_{k,s}\rho^{k-s}(m+1)\cdots(m+s).
\]
In the exact formula for \(k!B_{k,m}\) each summand also has a factor \(\eta_{m+s}\). The ordered cubic calculation proves \(\eta_0=2\rho,\ \eta_m\le251/250\) for \(m\ge1\) and
\[
 |\eta_m-1|\le2\zeta(m+1)(\rho/(2\pi))^{m+1}<\epsilon\quad(m\ge5).
\]
The last inequality follows from \(2\zeta(6)<21/10\) and \(\rho/(2\pi)<7/60\). [Exact pole formula](ordered-cubics.md)

For every \(k\ge1\) and \(m\ge0\),
\[
 Q_k(m)\le(m+c(k+1))^k .
\]
Indeed \(C_{k,s}\le {k\choose s}((k+1)/2)^{k-s}\) by the elementary symmetric mean inequality on \(1,\ldots,k\). Taking the arithmetic mean of any two entries increases their product and hence each elementary symmetric sum at fixed total. Also \((m+1)\cdots(m+s)\le(m+(s+1)/2)^s\le(m+(k+1)/2)^s\). The binomial theorem proves the bound.

For \(k=1\) it is an equality. For \(k=2\) the difference is \((1+6\rho+\rho^2)/4<3/2\). For \(k=3\) the difference is \((1+6\rho+\rho^2)m+2+12\rho+13\rho^2+2\rho^3<6(m+4c)\).

Let \(L\) be the nonnegative integer variable with generating function \(U_j(\rho w)/U_j(\rho)\), and \(S_k\) a sum of \(k\) independent copies. Then \(a_k=\mathbb E B_{k,m_k-S_k}\). With \(q=\rho/(j+1)<7/130\), the unnormalized mass at \(\ell\) is at most \(q^\ell\), and the normalizing mass is at least 1. Thus \(\mu=\mathbb E L\le q/(1-q)^2<1/16\).

For \(1\le k\le3,\ m=m_k\ge12\), the uniform upper bound is \(k!a_k\le(1+\epsilon)M_k^k\). If \(m-S_k\ge5\) this follows from the pole estimate and the bound on \(Q_k\). For \(0\le m-S_k<5\), use \(k! B_{k,m-S_k}\le(7/5)(4+c(k+1))^k<(12+c(k+1))^k\). For \(k=4\) use the bound \(24 B_{4,s}\le(251/250)(s+5c)^4\) at every \(s\ge1\). At \(s=0\), \(B_{4,0}=(2\rho)^5\) and \(24(7/5)^5<(25/6)^4<(5c)^4\). This proves the upper bounds even when \(n=4j\).

For the lower bounds, using \(M_k=m_k+c(k+1)\) gives
\[
\begin{aligned}
 a_1&\ge(1-\epsilon)(M_1-2\mu),\\
 2a_2&\ge(1-\epsilon)(M^2-4M\mu-3/2),\\
 6a_3&\ge(1-\epsilon)(M_3^3-9M_3^2\mu-6M_3).
\end{aligned}                                                     \tag{2}
\]
On \(m_k-S_k\ge5\) apply \(k!B_{k,m_k-S_k}\ge(1-\epsilon)Q_k(m_k-S_k)\), the preceding difference bounds, and \((M_k-S_k)^k\ge M_k^k-k M_k^{k-1}S_k\). For \(k=1\), decrease \(M_1-S_1\) to \(M_1-2S_1\). These same pointwise lower bounds are nonpositive on \(m_k-S_k\le4\). For \(k=1\) this uses \(2(m_1-4)\ge M_1\), and for \(k=2,3\) it uses \(k(m_k-4)\ge M_k\). These inequalities follow from \(m_1\ge36,\ m_2\ge24,\ m_3\ge12\). Taking expectations proves (2).

After division by \(M^k\), use \(M>26,\ \mu<1/16,\ 1/2<r<141/200\). The absolute error for the third lower bound is at most \(\epsilon+9/(32\cdot26)+6(141/200)/26^2<9/500\). Its relative error is at most \(\epsilon+9/(8\cdot26)+24/26^2<2/25\). The first and second lower errors are at most \(3\epsilon/2+2/(16\cdot26)<1/200\) and \(\epsilon+4/(16\cdot26)+3/(2\cdot26^2)<3/250\), respectively. This proves (1).

## Four separate zero intervals

Consider \(P(y)=\sum_{k=0}^4 b_k(-y)^k/k!\) and the comparison polynomial
\[
 F_y(u)=1-y(1+u)+y^2/2-y^3(1-u)^3/6+y^4(1-2u)^4/24.
\]
At \(y=7/4\), its derivative in \(u\) is bounded above by \(-y+y^3(141/200)^2/2<0\). Direct rational substitution gives \(F_{7/4}(59/200)<-1/30\). By (1) and \(1-2u<41/100\), the possible upward error satisfies
\[
 P(y)-F_y(u)\le\epsilon+y/200+y^2\epsilon/2+9y^3/3000
       +y^4(41/100)^4/(24\cdot250)<13/500 .
\]
Hence \(P(7/4)<0\).

At \(y=7/2\) subtract the last term of \(F_y\), and call the resulting polynomial \(G_y\). Its derivative in \(u\) is at least \(-y+y^3/8>0\), and \(G_{7/2}(59/200)>17/200\). The positive fourth coefficient and (1) give
\[
 P(y)\ge G_y(u)-\epsilon-y/50000-3y^2/500-y^3\epsilon/6
       >17/200-3/40>0 .
\]

Finally
\[
 \frac{a_2a_4}{a_3^2}
 \le\frac{3(1+\epsilon)(251/250)}{4(23/25)^2}
      \frac{(2r-1)^4}{r^6}<\frac14 .
\]
The prefactor is below 1. The last quotient increases from \(r=1/2\) to \(71/100\), since its logarithmic derivative there is \(8/(2r-1)-6/r>0\). At the right endpoint \(2(21/50)^2<(71/100)^3\).
Set \(y_* = M a_3/(2a_4)=2 b_3/b_4\). Inequality (1) gives \(y_*\ge 2(23/25)(1/2)^3/[(251/250)(21/50)^4]>7\), so \(b_0-b_1 y_*<0\). The sum of the other three terms is \(y_*^2(a_2-a_3^2/(4a_4))/M^2<0\). The values at \(0,7/4,7/2,y_*,+\infty\) now have alternating signs. The four disjoint intervals exhaust the degree. In the original mark the polynomial has positive coefficients and a positive constant term, so all four zeros are negative.

## The finite rows and nearby shapes

The finite calculation uses \(P_0=1\) and the first ordered block recurrence
\[
 P_n(t)=\sum_{\ell=1}^n {n\choose\ell}t^{[\ell\ge j]}P_{n-\ell}(t).
\]
For each \(5\le j\le11,\ 4j\le n<5j\), the checker constructs these integer coefficients and applies Sturm's theorem on \((-\infty,0)\). Each pseudo-division step multiplies the current dividend by a positive integer, and primitive reduction divides by a positive integer. The checker requires a final nonzero constant and four changes lost between the two endpoints. [Integer checker](check_small_ordered_quartics.py)

There is also an absolute open interval of shapes containing 1 on which all Gamma rows of degree at most four have simple negative roots. For \(j>n/5\) the [uniform proportional theorem](all-shapes-proportional.md) applies to every sufficiently large rank simultaneously over the positive shape axis. At each remaining finite pair, the polynomial has positive leading coefficient and simple negative roots at 1. Openness and a finite intersection give the interval. This argument supplies no numerical width.
