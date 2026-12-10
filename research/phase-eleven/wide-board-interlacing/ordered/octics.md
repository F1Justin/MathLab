# Ordered set partitions with eight possible large blocks

**Theorem.** For all \(j\ge2\) and \(8j\le n<9j\), the ordered set-partition polynomial by the number of blocks of size at least \(j\) has eight simple negative roots. Thus every ordered row of degree at most eight is real-rooted with simple roots, and those rows share a common open interval of positive Gamma shapes about \(\kappa=1\) with the same root property.

Use the [septic normalization](../../quartic-colouring/ordered/septics.md), with \(\rho=\log2\), \(c=(1+\rho)/2\), \(m_k=n-kj\), \(M=m_2+3c\), \(u=(j-c)/M\), \(z_k=1+(2-k)u\), and \(b_k=k!a_k/M^k\), where \(a_k\) are the translated coefficients. The polynomial to test is \(P(y)=\sum_{k=0}^8 b_k(-y)^k/k!\). For \(j\ge128\),
\[
             M\ge 768,\qquad 177/1250<u<1/6,\qquad
             m_k\ge128\quad(k\le7).
\]
The upper bound on \(u\) uses \(M\ge6j+3c\), and the lower bound uses \(u>(j-17/20)/(7j+31/20)\). The shift mean in the pole formula is at most \(\mu=11/2000\), using \((\rho/(j+1))/(1-\rho/(j+1))^2\).

## Coefficients and sign probes

The same pole envelopes as in the seventh-degree proof apply, with \(\epsilon=10^{-5}\) and \(C_k=\binom k2(17(k+1)/20)^2\). Its lower estimate retains the first two pole-polynomial coefficients, with loss \(C_k(s+c(k+1))^{k-2}\) at unshifted residual \(s\). Before averaging the shift, replacing the expression by the tangent about \(M_k=m_k+c(k+1)\) yields the same error with \(M_k\) as base. The lower estimate on residuals below five is nonpositive using \(k(m_k-4)\ge M_k\) for \(k\ge2\), or \(2(m_1-4)\ge M_1\). The upper estimate on residuals below five uses \(251/250\) for positive residuals and \(k!B_{k,0}=k!(2\rho)^{k+1}\) at zero. For \(k\le7\) the latter two bounds are less than \(M_k^k\) because \(m_k\ge128\). At \(k=8\) and residual zero use \(8!(7/5)^9<(9c)^8\), so the looser top estimate also holds there. These comparisons give
\[
\begin{aligned}
 |b_0-1|&\le\epsilon,\qquad b_1\ge(1-\epsilon)(z_1-2\mu/M),\\
 b_k&\ge(1-\epsilon)(z_k^k-k^2\mu z_k^{k-1}/M-C_k z_k^{k-2}/M^2)
                                  &&(2\le k\le7),\\
 b_k&\le(1+\epsilon)z_k^k &&(1\le k\le7),\\
 0<b_8&\le(251/250)z_8^8 .
\end{aligned}
\]

The finite probes are \(29/10,193/50,303/50,12,33,174\), with signs \(-,+,-,+,-,+\). The checker keeps each error term as a polynomial in \(u\). It uses the upper bounds for the adverse terms, the lower bounds for the reinforcing terms, and \(M=768\) in the losses. At the three positive probes it may omit the positive eighth term. Each signed lower envelope has positive rational Bernstein coefficients on twenty equal subintervals of \([177/1250,1/6]\).

The coefficient bound gives \(b_7>(7/8)z_7^7\). Then \(a_6a_8/a_7^2<0.061<1/4\), since \(z_6^6z_8^8/z_7^{14}=(1+v)^6(1-v)^8\) decreases in \(v=u/z_7\), and the bound at the left endpoint suffices. At \(y_*=4b_7/b_8=M a_7/(2a_8)>1000\), the sum of terms six through eight is negative. Here \(z_7^7/z_8^8\) increases with \(u\), so the left endpoint also supplies the lower bound on \(y_*\). The lower-degree terms have negative sum for \(y\ge1000\), using \(b_5>(7/8)z_5^5>1/40\), \(b_4,b_2,b_0<2\), and discarding the additional negative terms. The signs at \(0\), the six probes, \(y_*\) and \(+\infty\) exhaust the degree with simple real roots. Positivity of the original coefficients makes them all negative in the original mark.

## Finite complement and shape continuation

For \(5\le j\le127\) the replay extracts the translated coefficients from \([z^n](2-e^z-v\sum_{\ell\ge j} z^\ell/\ell!)^{-1}\). Formal series arithmetic is exact over the rationals. Multiplication by \(n!\) gives integer coefficients, and integer Sturm remainders count eight simple roots in each of the 8,118 remaining rows through rank 1142. At cutoffs 5 and 11 the translated coefficients agree with the independent first-block recurrence. For \(j=2,3,4\) use the [Schubr theorem](../../../phase-nine/ordered/schubr-audit.md). [Checker](check_octics.py) · [Kanako receipt](../verification/ordered-octics.log)

Rows of degree at most eight have \(j>n/9\). For all sufficiently large \(n\), the [uniform proportional theorem](../../../phase-ten/ordered/all-shapes-proportional.md) gives simple negative roots in these rows throughout the positive shape axis. In the remaining finitely many rows the roots at \(\kappa=1\) are simple, so continuity gives a common open neighborhood. This argument gives existence of its width.
