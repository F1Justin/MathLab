# Five large blocks at the ordered point

For every \(j\ge32\) and \(5j\le n<6j\), the ordered set-partition row \(R^{(1)}_{n,j}\) has five distinct negative zeros. Schubr's theorem separately covers \(2\le j\le4\). To extend this statement over the full strip one needs a finite replay for 486 integer polynomials of degree five, with \(n\le185\).

Use the normalization \(a_k\), the common centers \(M_k=n+c-k(j-c)\), \(c=(1+\log2)/2\), \(M=M_2\), \(u=(j-c)/M\), and \(b_k=k!a_k/M^k\) from the [quartic theorem](ordered-quartics.md). For \(j\ge32\), \(M>98\) and
\[
       6/25<u<1/3 .
\]
For the lower bound, \(u>(20j-17)/(80j+31)\ge623/2591>6/25\). Set \(r=1-u,\ z=1-2u,\ h=1-3u\). Thus \(2/3<r<19/25,\ 1/3<z<13/25,\ 0<h<7/25\).

## Coefficient estimates

Write \(\epsilon=10^{-5}\). The estimates needed for \(P(y)=\sum_{k=0}^5 b_k(-y)^k/k!\) are
\[
\begin{array}{ll}
 |b_0-1|\le\epsilon, & 1+u-54/10^5\le b_1\le1+u+2\epsilon,\\
 1-12/10^4\le b_2\le1+\epsilon, &
 r^3-19/10^4\le b_3\le(1+\epsilon)r^3,\\
 z^4-11/10^4\le b_4\le(1+\epsilon)z^4, &
 b_4\ge(97/100)z^4,\qquad 0<b_5\le(251/250)h^5 .
\end{array}                                                       \tag{1}
\]
As in the quartic proof \(a_k=\mathbb E B_{k,m_k-S_k}\), where \(m_k=n-kj\), \(S_k\) is a sum of \(k\) independent nonnegative integer variables of mean \(\mu\), and \(\mu\le q/(1-q)^2<1/40\) since \(q=\rho/(j+1)<7/330\). Here \(\rho=\log2\). The lower estimates (2) there hold for \(k=1,2,3\). The errors after normalization are at most
\[
  2\mu/M+(4/3)\epsilon,\quad
  4\mu/M+3/(2M^2)+\epsilon,\quad
  9\mu r^2/M+6r/M^2+\epsilon ,
\]
respectively. Substitution of \(M>98,\ \mu<1/40,\ r<19/25\) gives (1) for those indices. The single-pole polynomial satisfies \(Q_k(s)\le(s+c(k+1))^k\) for all \(k\) by the symmetric mean argument there. Applying it at \(s\ge5\) with factor \(1+\epsilon\), and bounding \(0\le s<5\) by \((7/5)(4+c(k+1))^k\), gives \(k!a_k\le(1+\epsilon)M_k^k\) for \(1\le k\le4\), since \(m_k\ge32\). For \(k=5\), \(120B_{5,s}\le(251/250)(s+6c)^5\) for \(s\ge1\). At \(s=0\), \(120B_{5,0}=120(2\rho)^6<120(7/5)^6<5^5<(6c)^5\).

For \(Q_4\) the lower bound is
\[
 (s+5c)^4-Q_4(s)\le 15(s+5c)^2\qquad(s\ge0).
\]
On expanding, the quartic and cubic coefficients of the difference vanish. Its quadratic coefficient is \(5(1+6\rho+\rho^2)/2<15\). Its linear coefficient is \((25+155\rho+165\rho^2+25\rho^3)/2<112<150c\). Its constant is at most \((17/4)^4-(24+60(2/3)+70(2/3)^2)<15(25/6)^2\). The lower bound at \(s=m_4-S_4\ge5\) now gives the tangent estimate \(24 B_{4,s}\ge(1-\epsilon)(M_4^4-4M_4^3 S_4-15M_4^2)\). When \(s\le4\) its right hand side is nonpositive since \(4(m_4-4)\ge M_4\). Take expectations to obtain
\[
 b_4\ge(1-\epsilon)(z^4-16\mu z^3/M-15z^2/M^2).
\]
The absolute error is bounded by \(\epsilon+16(13/25)^3/(40\cdot98)+15(13/25)^2/98^2<11/10^4\), and the relative error by \(\epsilon+48/(40\cdot98)+135/98^2<3/100\). This completes (1).

## The first three signs

Put
\[
 F_y(u)=1-y(1+u)+y^2/2-y^3r^3/6+y^4z^4/24,\quad
 G_y(u)=F_y(u)-y^5 h^5/120 .
\]
We will use \(P(2)<0,\ P(4)>0,\ P(10)<0\).

At \(y=2\), the derivative of \(F_2\) in \(u\) is \(-1+2z+z^2-16z^3/3<0\). For \(z\le1/2\) both \(-1+2z\le0\) and \(z^2(1-16z/3)<0\). For \(1/2\le z<13/25\) the first term is at most \(1/25\) and the second is at most \(-5/12\). Rational substitution gives \(F_2(6/25)<-1/65\). Dropping the negative fifth term, (1) bounds \(P(y)-F_y(u)\) from above by
\[
 E_y=\epsilon+y(54/10^5)+y^2\epsilon/2+y^3(19/10^4)/6+y^4\epsilon/24 .
\]
In particular \(E_2<1/250\).

At \(y=4\), \(G_4'\ge F_4'=-4+32r^2-256z^3/3\). This last expression increases since its derivative is \(-64r+512z^2\ge-64(19/25)+512/9>0\). At \(u=6/25\) the expression is positive and \(G_4(6/25)>1/10\). From (1) the downward error at this probe is at most
\[
 \epsilon+2y\epsilon+\tfrac{y^2}2(12/10^4)
       +\tfrac{y^3}6\epsilon+\tfrac{y^4}{24}(11/10^4)
       +\tfrac{y^5}{120\cdot250}(7/25)^5<1/40.
\]

At \(y=10\), \(F_{10}''=-1000r+20000z^2>0\) throughout. Its maximum on the closed interval occurs at an endpoint and direct substitution yields \(F_{10}(6/25)<-4,\ F_{10}(1/3)<-6\). The same upward error bound now gives \(E_{10}<1/3\).

## The last two signs

In the highest three coefficients,
\[
 \frac{a_3 a_5}{a_4^2}\le
 \frac{4(1+\epsilon)(251/250)}{5(97/100)^2}\frac{r^3h^5}{z^8}<\frac14 .
\]
The prefactor is below 1. The quotient decreases since its logarithmic derivative in \(u\) is \(-3/r-15/h+16/z=(-2-4u)/(rhz)<0\); at \(u=6/25\) its value is \(19^3 7^5/13^8<1/6\).
Take \(y_*=Ma_4/(2a_5)=(5/2)b_4/b_5\). From \(z>1/3,\ h<7/25\) and (1),
\[
 y_*>\frac{(5/2)(97/100)}{81(251/250)(7/25)^5}>10 .
\]
At \(y_*\) the sum of the highest three terms is \(y_*^3(a_4^2/(4a_5)-a_3)/M^3>0\). The lower three give \(b_0-b_1 y_*+b_2 y_*^2/2>0\), as \(b_1<3/2,\ b_2>9/10\). The resulting sequence of signs at \(0,2,4,10,y_*,+\infty\) is \(+,-,+,-,+,-\), because \(b_5>0\). The five resulting real zeros are distinct and all are negative after return to the original mark by positivity of its coefficients.

For \(5\le j\le31\) the [integer checker](check_small_ordered_quartics.py) with argument \(\texttt{--degree 5}\) constructs each original ordered row by its first block and requires five simple zeros in \((-\infty,0)\) by Sturm's theorem. The cases \(j=2,3,4\) follow from [Schubr's all-order theorem](../../phase-nine/ordered/schubr-audit.md). A successful finite replay, together with the [quartic theorem](ordered-quartics.md) and its smaller-degree predecessors, would complete every finite ordered row of degree at most five. Since \(j>n/6\) throughout, the [uniform proportional result](all-shapes-proportional.md) and continuity at the finitely many remaining ranks would also give one open interval about \(\kappa=1\) working for all those rows.
