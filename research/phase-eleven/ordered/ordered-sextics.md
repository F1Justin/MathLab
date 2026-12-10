# Ordered set partitions with six possible large blocks

**Theorem.** For every integer \(j\ge2\) and \(6j\le n<7j\), the polynomial counting ordered partitions of \([n]\) by their number of blocks of size at least \(j\) has six simple negative roots. Together with the earlier strips, all rows of degree at most six are real-rooted. The argument for \(j\ge32\) uses four fixed probes and one probe determined by the two highest coefficients. The cases \(j=2,3,4\) follow from [Schubr's all-order result](../../phase-nine/ordered/schubr-audit.md). The 486 rows with \(5\le j\le31\) are checked by exact integer Sturm remainders.

## Coefficient enclosure

Use the normalization of the [ordered quartic and quintic proofs](../../phase-ten/ordered/ordered-quintics.md). Write \(\rho=\log 2\), \(c=(1+\rho)/2\), \(m_k=n-kj\), \(M_k=m_k+c(k+1)\), \(M=M_2\), \(u=(j-c)/M\), and \(z_k=1+(2-k)u\). The translated polynomial at a negative scaled mark is \(P(y)=\sum_{k=0}^6 b_k(-y)^k/k!\), where \(b_k=k!a_k/M^k\) and
\[
 a_k=\frac{(2\rho)^{k+1}}{U_j(\rho)^k}[w^{m_k}]
     U_j(\rho w)^k(2-e^{\rho w})^{-k-1},\qquad
 U_j(z)=\sum_{l\ge0}\frac{j!z^l}{(j+l)!}.
\]
For \(j\ge32\), \(M>128\), \(19/100<u<1/4\), and \(z_k=M_k/M\). Indeed \(5/6<c<17/20\), so \(u\ge (j-17/20)/(5j+31/20)>19/100\) at \(j=32\) and thereafter. The upper bound follows from \(n\ge6j\). The random shift \(S_k\) with generating function \(U_j(\rho w)^k/U_j(\rho)^k\) is a sum of \(k\) independent variables with mean \(\mu\le q/(1-q)^2<1/40\), where \(q=\rho/(j+1)<7/330\). Thus \(a_k=\mathbb E B_{k,m_k-S_k}\) with \(B_{k,s}=(2\rho)^{k+1}[w^s](2-e^{\rho w})^{-k-1}\), zero for negative \(s\).

In the exact pole identity from the [cubic calculation](../../phase-ten/ordered/ordered-cubics.md), \(k!B_{k,s}\) is the sum defining \(Q_k(s)\) with a factor \(\eta_{s+l}\) in each term. Here
\[
 Q_k(s)=\sum_{l=0}^k [X^l]\!\left(\prod_{i=1}^k(X+i)\right)
                   \rho^{k-l}(s+1)\cdots(s+l).
\]
For \(s\ge5\) all these factors are in \([1-\epsilon,1+\epsilon]\), \(\epsilon=10^{-5}\). For \(s\ge1\) they are at most \(251/250\), and for \(s=0\) the entire coefficient is \(B_{k,0}=(2\rho)^{k+1}\). The elementary symmetric-mean inequality gives \(Q_k(s)\le(s+c(k+1))^k\). The quartic and quintic proofs give the matching lower bound with a debit \(C_k(s+c(k+1))^{k-2}\) for \(k=2,3,4\), with \(C_2=3/2, C_3=6, C_4=15\). The same bound holds for \(k=5\) with \(C_5=100\). In the difference \((s+6c)^5-Q_5(s)\), the two highest coefficients vanish. The coefficient of \(s^3\) is at most \(10(51/10)^2-85-150(2/3)-85(2/3)^2<100\), using the terms with \(l=5,4,3\). The coefficients of \(s^2,s,1\) are bounded by those of \(100(s+5)^3\) even after dropping all of \(Q_5\) in these degrees. Since \(6c>5\), these comparisons give the asserted debit. For \(k=1\) the upper bound on \(Q_1\) is an equality.

For \(1\le k\le5\), \(m_k\ge32\), and terms with \(m_k-S_k<5\) satisfy the upper bound \(k!B_{k,m_k-S_k}\le (7/5)(4+c(k+1))^k < M_k^k\). For the lower bound, on \(m_k-S_k\ge5\) use the tangent inequality at \(M_k\), with loss \(k S_k M_k^{k-1}\) plus the debit \(C_k M_k^{k-2}\). On \(m_k-S_k\le4\) this lower bound is nonpositive because \(k(m_k-4)\ge M_k\) when \(2\le k\le5\). For \(k=1\) use \(2S_1\) in place of \(S_1\), and \(2(m_1-4)\ge M_1\). Taking expectations gives
\[
\begin{aligned}
 |b_0-1|&\le\epsilon,\qquad
 b_1\ge(1-\epsilon)(z_1-2\mu/M),\\
 b_k&\ge(1-\epsilon)(z_k^k-k^2\mu z_k^{k-1}/M-C_k z_k^{k-2}/M^2)
                         &&(2\le k\le5),\\
 b_k&\le(1+\epsilon)z_k^k &&(1\le k\le5),\\
 0&<b_6\le(251/250)z_6^6 .
\end{aligned}
\]
For the last bound use the \(251/250\) upper pole estimate at every \(s\ge1\). At zero use \(720(7/5)^7<(35/6)^6<(7c)^6\). In particular, since \(M z_5>32\), the relative lower bound gives \(b_5>(7/8)z_5^5\).

## Four fixed probes and the extreme probe

Let \(P_d^*(y,u)=\sum_{k=0}^d z_k^k(-y)^k/k!\). On the closed rational interval \(19/100\le u\le1/4\), the following strict bounds are certified in the Bernstein basis on eight equal subintervals.

| Probe \(y\) | Comparison |
|---:|---|
| \(19/8\) | \(P_6^*<-1/200\) |
| \(7/2\) | \(P_5^*>1/50\) |
| 7 | \(P_6^*<-2/5\) |
| 24 | \(P_5^*>80\) |

At the two negative probes the maximum possible upward error uses the lower bounds for the odd coefficients and the upper bounds for the even ones. At the positive probes the sixth term may be dropped, and the maximum possible downward error uses the remaining opposite bounds. In each case evaluate the error at \(M=128,\ \mu=1/40\) and the largest \(z_k\) on the stated interval. The [rational checker](check_sextics.py) compares each total debit with the displayed margin and checks the four Bernstein expansions. This proves \(P(19/8)<0,\ P(7/2)>0,\ P(7)<0,\ P(24)>0\).

The last three coefficients satisfy
\[
 \frac{a_4a_6}{a_5^2}
 \le \frac{5}{6}(1+\epsilon)\frac{251}{250}\left(\frac87\right)^2
               \frac{z_4^4z_6^6}{z_5^{10}}<\frac14.
\]
Writing \(v=u/z_5\), the final quotient is \((1+v)^4(1-v)^6\), decreasing for \(0<v<1\). The rational upper bound at \(u=19/100\) is strictly below \(1/4\). The probe \(y_*=Ma_5/(2a_6)=3b_5/b_6\) is above 24: \(z_5^5/z_6^6\) increases with \(u\) by its logarithmic derivative and its endpoint lower bound suffices. The contribution from terms four through six at this probe is \((y_*/M)^4(a_4-a_5^2/(4a_6))<0\). The first four terms also sum to a negative number for \(y\ge24\), since \(b_3>2/5,\ b_2\le1+\epsilon,\ b_0\le1+\epsilon\) and \(b_1>0\). Hence \(P(y_*)<0\). The alternating signs at \(0,19/8,7/2,7,24,y_*,+\infty\) give all six simple real roots. The original ordered polynomial has positive coefficients and constant term, placing all its roots strictly below zero.

The exact finite check reuses the integer first-block recurrence and Sturm algorithm used in the quartic and quintic strips. It covers every \(5\le j\le31,6j\le n<7j\), ending at \(n=216\). The four analytic margins and this finite complement were verified on Kanako. [Run receipt](../verification/kanako-third.log)

**Continuous consequence.** There is a common open neighborhood of \(\kappa=1\) in which every Gamma row of degree at most six has simple negative roots. Such rows have \(j>n/7\). The [uniform all-shape proportional theorem](../../phase-ten/ordered/all-shapes-proportional.md) handles all sufficiently large \(n\) simultaneously in \(\kappa\). For the finitely many remaining rows, the coefficients vary continuously with \(\kappa>0\) and all roots at \(\kappa=1\) are simple. The minimum of their positive neighborhoods gives the common interval. Its width is existential. The higher-degree ordered rows and the full continuous phase diagram remain open.
