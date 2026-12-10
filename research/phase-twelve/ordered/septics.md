# Ordered set partitions with seven possible large blocks

**Theorem.** For every \(j\ge2\) and \(7j\le n<8j\), the polynomial counting ordered set partitions of \([n]\) by the number of blocks of size at least \(j\) has exactly seven simple negative zeros. Combined with the earlier strips, every ordered row of degree at most seven is real-rooted. There is a common open neighborhood of the ordered Gamma shape \(\kappa=1\) in which every row of degree at most seven has only simple negative zeros.

## Coefficients uniform in the cutoff

Use the normalized translated coefficients \(a_k\) from the [sextic strip](../../phase-eleven/ordered/ordered-sextics.md). Put \(\rho=\log 2\), \(c=(1+\rho)/2\), \(m_k=n-kj\), \(M_k=m_k+c(k+1)\), \(M=M_2\), \(u=(j-c)/M\), \(z_k=1+(2-k)u\), and \(b_k=k!a_k/M^k\). The probe polynomial is \(P(y)=\sum_{k=0}^7 b_k(-y)^k/k!\). For \(j\ge96\), \(M>480\) and
\[
                          41/250<u<1/5.
\]
For the lower bound use \(u>(j-17/20)/(6j+31/20)>41/250\). Also \(m_k\ge96\) for \(k\le6\). In the pole formula \(a_k=\mathbb E B_{k,m_k-S_k}\) from the preceding proof, the independent shifts composing \(S_k\) have mean at most \(\mu<1/125\), since \(\mu\le q/(1-q)^2\) with \(q=\rho/(j+1)\). Use \(\epsilon=10^{-5}\) for the pole-factor error at residual index \(s\ge5\), and \(251/250\) as an upper bound at \(s\ge1\).

The single-pole polynomial \(Q_k(s)\) has nonnegative coefficients and its top two agree with \((s+c(k+1))^k\). Its upper bound is this same expression by the symmetric-mean estimate in the earlier strip. The new uniform lower bound follows by retaining the top two terms in \(Q_k\) and applying Taylor's theorem to \((s+c(k+1))^k\) around \(s\). For \(k\ge2\),
\[
        Q_k(s)\ge (s+c(k+1))^k-C_k(s+c(k+1))^{k-2},
        \qquad C_k=\binom k2(17(k+1)/20)^2 .
\]
For \(k=1\) the two polynomials agree. To use the lower bound at \(s=m_k-S_k\ge5\), take the tangent at \(M_k\) and subtract \(C_k M_k^{k-2}\). At \(s<5\) the tangent bound with its loss \(k S_k M_k^{k-1}\) is already nonpositive since \(k(m_k-4)\ge M_k\) for \(k\ge2\). For \(k=1\) use the loss \(2S_1 M_1^{0}\). For the matching upper bound when \(1\le s<5\) use the bound \(251/250\) times \((4+c(k+1))^k\). At \(s=0\), \(k! B_{k,0}=k!(2\rho)^{k+1}\le (7/5)(4+c(k+1))^k\) for \(1\le k\le6\), since \(k!\le k^k\) and \((7/5)k\le 4+c(k+1)\). This is smaller than \(M_k^k\) as \(m_k\ge96\). For the entering seventh coefficient \(m_7\) may vanish, but \(7!(7/5)^8<(8c)^7\). These comparisons give
\[
\begin{aligned}
 |b_0-1|&\le\epsilon,\qquad b_1\ge(1-\epsilon)(z_1-2\mu/M),\\
 b_k&\ge(1-\epsilon)(z_k^k-k^2\mu z_k^{k-1}/M-C_k z_k^{k-2}/M^2),
                                     &&2\le k\le6,\\
 b_k&\le(1+\epsilon)z_k^k,            &&1\le k\le6,\\
 0<b_7&\le(251/250)z_7^7 .
\end{aligned}
\]
In particular \(b_6>(7/8)z_6^6\), using \(M z_6\ge96\).

## The seven signs and the integer complement

The first five finite probes are \(y=51/20,19/5,27/4,16,68\), with signs \(-,+,-,+,-\). At the negative probes discard the seventh term for an upper bound. At the positive probes keep all terms. In each case compare the appropriate degree-six or degree-seven polynomial with \(b_k\) replaced by \(z_k^k\). Subtract the absolute adverse coefficient debits above, using the extrema of \(z_k\) on \([41/250,1/5]\), \(M=480\), and \(\mu=1/125\). The [exact checker](check_septics.py) verifies each strict sign using rational Bernstein coefficients on sixteen equal \(u\)-intervals.

The last three coefficients satisfy \(a_5a_7/a_6^2<1/4\), by the relative sixth coefficient bound and the decreasing quotient \(z_5^5z_7^7/z_6^{12}=(1+v)^5(1-v)^7\), \(v=u/z_6\). The checker evaluates the rational upper bound at \(u=41/250\). The next probe is \(y_*=(7/2)b_6/b_7=M a_6/(2a_7)>68\), since \(z_6^6/z_7^7\) increases in \(u\) and its left-endpoint lower bound suffices. At this probe the sum of terms five through seven is strictly positive by the top ratio test. The remaining terms have positive sum for \(y\ge68\), using \(b_4>1/10,\ b_3<1,\ b_1<2,\ b_0,b_2>0\). This gives signs \(+,-,+,-,+,-,+,-\) at \(0\), the five finite probes, \(y_*\), and \(+\infty\). All seven roots are simple and real. The original polynomial has positive coefficients, so on returning to the original mark every root is negative.

For \(5\le j\le95\), the first-block recurrence followed by exact integer Sturm remainders checks all 4,550 rows in the strip, up to \(n=759\). The binomial table is shared among cutoffs without changing the recurrence. For \(j=2,3,4\) the conclusion follows from [Schubr's all-order theorem](../../phase-nine/ordered/schubr-audit.md). [Kanako receipt](../verification/kanako-third.log)

The rows of degree at most seven all have \(j>n/8\). The [uniform all-shape proportional theorem](../../phase-ten/ordered/all-shapes-proportional.md) gives simple negative roots for every positive shape when \(n\) is sufficiently large uniformly in this range. At the remaining finitely many rows the coefficients are continuous in the shape and every root at \(\kappa=1\) is simple. Taking the smallest of finitely many positive neighborhoods proves the common neighborhood.
