# Ordered rows with three possible large blocks

**Theorem.** Let \(R_{n,j}^{(1)}(t)\) count ordered partitions of an \(n\)-element set by the number of blocks of size at least \(j\). For **every** \(j\ge2,\ 3j\le n<4j\), it has three simple negative zeros. For \(j\ge12\) the proof gives two uniform coefficient inequalities. Kanako checked positive integer cubic discriminants at the 65 remaining pairs \(3j\le n<4j,\ 2\le j\le11\), ending at \(n=43\). [Finite checks](../verification/gamma-small-cubics.json)

There is consequently an absolute \(\epsilon>0\) such that every degree-three row of the Gamma family has three simple negative zeros throughout \(|\kappa-1|<\epsilon\). Indeed the [all-shape proportional theorem](all-shapes-proportional.md), with \(\delta=1/4\), covers every sufficiently large rank uniformly in \(\kappa>0\). At each of the finitely many smaller pairs the discriminant is positive at 1 and continuous in the shape. Take the minimum of these finitely many neighborhood radii and \(1/2\). The interval size here is existential.

Write \(\rho=\log 2,\ q=\rho/(j+1)\), and \(U_j(z)=j!z^{-j}\sum_{\ell\ge j}z^\ell/\ell!\). Mark at \(t=1+v\). A positive geometric rescaling of the four coefficients gives
\[
 a_k=(2\rho)^{k+1}[w^{m_k}]\,U_j(\rho w)^k(2-e^{\rho w})^{-k-1},
 \qquad m_k=n-kj,\quad 0\le k\le3 .
\]
Indeed the ordered partition EGF is \(1/[2-e^z-vz^j U_j(z)/j!]\). Thus \(a_k=(2\rho)\rho^n[(2\rho)j!/\rho^j]^k[v^k]R_{n,j}^{(1)}(1+v)/n!\). The two adjacent ratios of interest are invariant under this rescaling.

## Explicit single-pole bounds

Put \(\eta_m=2\rho^{m+1}[z^m](2-e^z)^{-1}\). Then \(\eta_0=2\rho,\ \eta_1=2\rho^2\). For \(m\ge1\),
\[
 \eta_m=\sum_{h\in\mathbb Z}\left(\frac{\rho}{\rho+2\pi\mathrm i h}\right)^{m+1}.
\]
Indeed \(2(2-e^z)^{-1}=\sum_{\ell\ge0}2^{-\ell}e^{\ell z}\); apply Poisson summation to the positive-half-line function \(x^m e^{-\rho x}\), extended by zero to the negative half-line. Its Fourier transform is \(m!(\rho+2\pi\mathrm i h)^{-m-1}\); both sums converge absolutely, and the possible derivative jump at zero for \(m=1\) leaves the periodization continuous. The error at \(h\ne0\) is at most \(2\zeta(m+1)(\rho/(2\pi))^{m+1}\). Using \(2/3<\rho<7/10,\ \pi>31/10,\ \zeta(3)\le5/4\) gives
\[
 \eta_m\le\mu=251/250\quad(m\ge1),\qquad
 \lambda=999/1000\le\eta_m\le1001/1000\quad(m\ge3).
\]
At \(m=1\) use its explicit value.

For \(D=\partial_z\), direct differentiation gives
\[
 (2-e^z)^{-k-1}=\frac1{2^k k!}\prod_{s=1}^k(D+s)(2-e^z)^{-1}.
\]
If \(\sum_s c_{k,s}u^s=\prod_{h=1}^k(u+h)\), its exact scaled coefficient is
\[
 B_{k,m}=(2\rho)^{k+1}[w^m](2-e^{\rho w})^{-k-1}
   =\frac1{k!}\sum_{s=0}^k c_{k,s}\rho^{k-s}
                     (m+1)\cdots(m+s)\eta_{m+s}.
\]
For all \(m\ge0\),
\[
 B_{1,m}\le\mu(m+2),\qquad
 B_{2,m}\le\frac\mu2(m+13/5)^2,\qquad
 B_{3,m}\le\frac\mu6(m+7/2)^3.
\]
To see this when \(m\ge1\), replace each \(\eta\) by \(\mu\). For \(k=2\) the unscaled quadratic is \((m+1)(m+2)+3\rho(m+1)+2\rho^2\), bounded coefficientwise by \((m+13/5)^2\). For \(k=3\) it is \((m+1)(m+2)(m+3)+6\rho(m+1)(m+2)+11\rho^2(m+1)+6\rho^3\), bounded coefficientwise by \((m+7/2)^3\). For \(m=0\) compare directly to \(B_{k,0}=(2\rho)^{k+1}\). The same formula gives, for \(m\ge3\),
\[
 B_{1,m}\ge\lambda(m+1+\rho),\qquad
 B_{2,m}\ge\tfrac\lambda2(m+1)(m+4),
\]
the latter using \(3\rho>2\).

Coefficientwise \(1+qw\le U_j(\rho w)\le(1-qw)^{-1}\). Each upper bound for \(B_{k,m}\) is increasing in \(m\), so convolution costs at most the factor \((1-q)^{-k}\). In particular
\[
\begin{split}
 a_0&\le\mu,\qquad
 \lambda[(m_1+1+\rho)+q(m_1+\rho)]\le a_1
       \le\mu(m_1+2)/(1-q),\\
 \tfrac\lambda2(m_2+1)(m_2+4)&\le a_2
       \le \mu(m_2+13/5)^2/[2(1-q)^2],\\
 a_3&\le\mu(m_3+7/2)^3/[6(1-q)^3].
\end{split}
\]
Only \(m_1-1\) and \(m_2\) need to be at least 3 for these lower bounds; this holds throughout the claimed range.

## Two strict ratio inequalities

Set \(q_0=7/130\), so \(q\le q_0\) for \(j\ge12\). We have
\[
 (1-q)a_1\ge\lambda\big[(1-q_0^2)(m_1+5/3)-q_0\big]
        >\tfrac{17}{12}\mu (m_2+13/5).
\]
For the strict inequality put \(m_1=m_2+j\). Its left minus right decreases with \(m_2\), so it suffices to take \(m_2=2j-1\). The resulting difference is affine with positive slope \(3\lambda(1-q_0^2)-(17/6)\mu\); at \(j=12\) its value \(\lambda[(1-q_0^2)(110/3)-q_0]-(17/12)\mu(128/5)\) exceeds \(1/20\) by rational arithmetic. Since \(17/12>\sqrt2\), this proves \(a_1^2>4a_0a_2\).

For the other ratio, writing \(m=m_3\in[0,j-1]\) gives
\[
 \frac{a_2^2}{a_1a_3}\ge
 \frac32(\lambda/\mu)^2(1-q_0)^4
 \frac{(m+j+1)^2(m+j+4)^2}{(m+2j+2)(m+7/2)^3}.
\]
The last fraction decreases with \(m\). Its positive logarithmic derivative terms sum to at most \(4/(m+j+1)<3/(m+7/2)\), since \(m+11<3j\). At \(m=j-1\) the fraction is \(4(2+3s)^2/[(3+s)(1+5s/2)^3]\), with \(s=1/j\). This expression decreases on \(0\le s\le1/12\), because \(6/(2+3s)\le3<(15/2)/(1+5s/2)\). Consequently
\[
 \frac{a_2^2}{a_1a_3}\ge
 \frac32(\lambda/\mu)^2(123/130)^4
 \frac{4(9/4)^2}{(37/12)(29/24)^3}>4 .
\]

For \(f(v)=a_0+a_1v+a_2v^2+a_3v^3\), the first inequality gives \(f(-2a_0/a_1)<0\), and the second gives \(f(-a_2/(2a_3))>0\). Their product implies \(a_1a_2>16a_0a_3\), so the positive test lies to the left of the negative test. The signs at \(-\infty\) and at zero complete three disjoint real intervals. Returning to the original mark preserves simplicity and reality. Positive original coefficients and positive constant term put all three roots strictly below zero.

The finite test works directly in the original mark. With \(P_0=1\), the first ordered block gives
\[
 P_n(t)=\sum_{b=1}^n\binom nb\,t^{[b\ge j]}P_{n-b}(t).
\]
Writing \(P_n=A+Bt+Ct^2+Dt^3\), the integer test is \(B^2C^2-4AC^3-4B^3D-27A^2D^2+18ABCD>0\). The labels of the first block and the ordering of all remaining blocks justify the recurrence at every finite rank. Every one of the 65 finite pairs passed this test.
