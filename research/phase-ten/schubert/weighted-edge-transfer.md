# A summable Jacobi–Bessel error at both ends of the true row

**Theorem.** At every actual positive Jacobi node with \(0<\theta\le10^{-26}\), the four present mixed groups of every \(1^p,2^q,H,K\), \(1\le H\le K<n\), have their strict outward signs. For every \(K\ge2\cdot10^{32}\) the whole board has \(n\) simple negative roots at every \(n>K\) for all independent finite nonnegative column weights. The same conclusion holds at every \(n\ge4\cdot10^{35}\) with unrestricted heights. A possible double-column failure has
\[
       26\le K<2\cdot10^{32},\qquad K<n<2000K ,
\]
and every failing upper node would have \(\theta>10^{-26},\ Ku<10^6\).

Use the [true short-proportion theorem](free-all-to-finite.md) at \(n\ge2000K\) and the [true frequency theorem](finite-upper-frequency.md) at \(Ku\ge10^6\). The case \(Y=K\theta\le1/3\) has the [small-angle all-rank signs](angular-two-cut.md). In the remaining edge proof \(\theta\le10^{-26},\ Y>1/3\), \(M=n+3/2\), \(c\) is the matched Bessel zero, \(0<c-n\theta\le3\theta/2,\ 3<c<3\cdot10^9\). These are the same-index comparisons of the [earlier edge proof](paired-edge-cutoff.md). Put
\[
      w(s)=(1+s)^{-3/2},\qquad p_c(s)=c^{3/2}w(c-s)\quad(0\le s\le c).
\]
In particular \(w(s)p_c(s)\le1\). Use \(|g^{(a)}(s)|\le16w(s)\) for \(a=0,1,2\), \(|g'(c)|^{-1}\le c^{3/2}\). Thus \(q=-g(c-s)/g'(c)\) and its first derivative are bounded by \(16p_c(s)\).

## Forward and reverse entries with matching weights

For \(0\le j\le n\) and the original admissible masks,
\[
 |A_j-g(j\theta)|\le30\theta w(j\theta),\qquad
 \left|\frac{F_{j,S}}{m_Su}-g'(j\theta)\right|\le100\theta w(j\theta).
 \tag{1}
\]
These estimates already hold at \(\theta\le10^{-5},\ c<3\cdot10^9\). Put \(x=M_j\theta,\ T=(\theta/u)^{3/2},\ h_j(x)=A_j/T\). The [Sturm energy estimate](../../phase-nine/schubert/sturm-transfer.md) bounds both \(|h_j-g|,|h'_j-g'|\) at \(x\) by \(\theta/M_j=\theta^2/x\). If \(x\ge2\), \(\theta\sqrt{x}<1\), giving a bound \(\theta x^{-3/2}<2\theta w(x)\). Below two use \(M_j\ge3/2,\ w(x)\ge3^{-3/2}\), giving \(4\theta w(x)\). The weights change by a factor less than \(1.001\) over distances at most \(2\theta\). Moving \(x\) to \(j\theta\) costs at most \(24\theta w(j\theta)\) using \(|g'|\le16w\); \(T-1\le\theta^2\) gives the first estimate.

For the first short mask the exact expression divided by \(uT\) is
\[
 \frac{j+1/2}{j+2}h'_{j-1}((j+1/2)\theta)
       +\frac{T'/T}{j+2}h_{j-1}((j+1/2)\theta).
\]
The Sturm and phase errors cost at most \(4\theta w(j\theta)\) and \(8\theta w(j\theta)\). Removing the prefactor costs at most \(24\theta w(j\theta)\) using \(1/(j+2)\le\theta/(j\theta)\) at \(j\theta\ge1\); below one use \(|g'(j\theta)|\le j\theta/4\). The last term costs at most \(6\theta w(j\theta)\), and the \(T\) factor adds at most \(\theta w(j\theta)\). Thus the first error is below \(45\theta w(j\theta)\). The raw identities \(D_{j,12}=D_{j,1}+u^2A_{j-2}/4,\ D_{j,2}=D_{j,12}+rD_{j-1,1}\), with \(|A_l|\le17w(l\theta)\), one more phase shift of size \(\theta\), and \(m_S=1,2,1\), give (1).

At the node \(d_n=D_{n,1}/u\), the same comparison with \(n\theta\) shifted to \(c\) gives
\[
 |d_n-g'(c)|\le130\theta w(c),\qquad
 |A_{n-i}-g(c-i\theta)|\le55\theta w(c-i\theta).
\]
Since \(\widehat q_i=uV_i/r=-A_{n-i}/d_n\), the relative denominator error is at most \(130\theta\). Subtracting the two quotients yields
\[
       |\widehat q_i-q(i\theta)|\le2200\theta p_c(i\theta),\qquad
       |\widehat q_i|\le17p_c(i\theta).                            \tag{2}
\]
The reflected growth is thus the precise partner of the forward decay, independently of the Bessel index.

## Summing the error over both heights

Use the continuum raw summands \(e_0,e_1\) of the [edge-cutoff proof](effective-double-height.md) and the scalings \(u\theta^2\) for empty or \(\theta^2/m_S\) for a decorated mask. At \(s=j\theta,\ t=k\theta\), define
\[
 W(s,t)=w(s)p_c(s)+w(t)p_c(t)+w(s)w(t-s)p_c(t).
\]
After separating the constant drift, the sampled summand differs from its continuum value by at most \(610000\theta W(s,t)\). For a single product (1)–(2) cost \((100\cdot17+16\cdot2200)\theta wp_c\). For the triple the coefficient is at most \(100\cdot17^2+16\cdot30\cdot17+16^2\cdot2200<610000\). The only adverse constant-drift discrepancy is bounded by \(2u^2\) per pair: \(C_{1}=1,\ C_{2}/2\ge1-5u^2/4,\ C_{12}=1-\alpha_n u^2/4,\ \alpha_n\le3\). Empty has no drift. Each partial derivative of either continuum summand is bounded by \(13000W\) directly using the same derivative envelopes. Supremum weights on a mesh rectangle of width \(\theta\) are at most \(1.001\) times their values at its upper endpoints.

On the lattice, \(\theta\sum_{i=0}^{K}w(i\theta)p_c(i\theta)<12\). Split at \(c/2\) and dominate the two halves by \(2^{3/2} w(i\theta)\) or \(2^{3/2}w(c-i\theta)\). On either shifted nonnegative grid the sum of the decreasing \(w\) multiplied by \(\theta\) is at most \(2+\theta\). The same split at \(k/2\) gives \(\theta\sum_{j=1}^{k-1}w(j\theta)w((k-j)\theta)<12w(k\theta)\). Consequently
\[
               \theta^2\sum_{j\le H,\ j<k\le K} W(j\theta,k\theta)
                          <24Y+144\le456Y .
\]
The omitted diagonal half-cells and at most two initial rows have total area below \(3\theta Y\), with continuum integrand bounded by 1300 as in the paired-edge proof. Also \(Y<1.001\cdot10^6\) in the unresolved frequency window, giving \(2u^2Y^2<3\theta Y\). The signed lower comparison of the entire finite quotient against its continuum primitive now costs less than
\[
                               4\cdot10^8\,\theta Y.                \tag{3}
\]

## A continuum lower bound linear in the second frequency

Write \(X=H\theta\). For \(X\ge10^{-5},\ Y\ge1/3\), both primitives exceed \(2\cdot10^{-17}Y\), at every actual positive Bessel zero. For \(Y\le400\) use the [common \(10^{-14}\) margin](paired-edge-cutoff.md). Otherwise \(c\ge Y>400\), so the [large-node estimates](fifty-interior-nodes.md) apply. In the reflected half \(Y\ge c/2\) their explicit bounds give \(E_0>0.1Y\) at \(X\ge1\) and \(E_0>0.3X^2Y\) at \(X\le1\); use \(Y-76\), \(0.37(Y-X)-7.55X\), and \([35(Y-X)/96-15]X^2\) on their respective ranges. Likewise \(E_1>0.1Y\) at \(X\ge20\) and \(E_1>0.1XY\) below, by \(Y(X/2-6.5)-200\) and \(X[(Y-X)/4-9.9]\).

In the forward half \(Y\le c/2\), \(|q|\le3,\ \int|g|,\int|g'|<5\). At \(X\ge1\) the empty singles \((Y-X)S(X)+XS(Y)\) are at least \(0.37Y\), and the absolute double convolution is at most \(3\cdot5^2=75\). At \(X\le1\), keep the first \(\int_0^X(Y-s)g(s)q(s)\,ds\ge(Y-X)S(X)\) by positivity of \(S\). In the other term telescope \(g(t)-g(t-s)\), then use \(|1-g(s)|\le s^2/8\). Its total absolute cost is below \(9 X^2\) by the two integrals bounded by 5. Here \(S(X)\ge35X^2/96\), giving \(E_0>0.3X^2Y\). Finally for decorated the sum of the constant and first marked term integrates to \((Y-X)L(X)+\int_0^X L(s)\,ds\ge XY/8\) since \(L(s)\ge s/4\) at these nodes. The other two terms cost less than \(15X+(3/8)15X<21X\), whence \(E_1>0.07XY\). Together these imply the stated common linear margin. At \(\theta\le10^{-26}\) it exceeds (3).

If \(X<10^{-5}\), retain the original first-row normalization. The first-row estimate (4) of the [paired-edge proof](paired-edge-cutoff.md) improves to \(2000X+50000\theta\). Indeed the telescoped empty first differences divided by \(u\) are bounded by \(17w(t-s)\) by (1), the derivative envelope, and \((1-r)/u\le\theta\). The extra \((1-A_j)A_{k-j}/(ju)\) is bounded by \(17Xw(t-s)\). Since \(s<10^{-5}\), the full coefficient is bounded by \(18w(t)\). Its replacement of \(\widehat q_k\) by \(q(t)\) costs at most \(39600\theta\) by (2). The local derivative-approximation errors are at most \(120\theta w(t-s)\) before multiplication by \(|q(t)|\le16p_c(t)\). The phase variation and the extra \(1-A_j\) term have the previously proved total \(1451X\) bound, and the first early term costs at most \(10X\). For a decorated pair, \(|\widehat q_j|\le17\) and \(|A_{k-j}\widehat q_k|<291\); multiply by \(|F_j|/(m_Su)\le X/4\). The remaining single costs less than \(37000\theta\) by the preceding product estimate, and its drift is within \(5\theta\). This proves the improved row estimate. Summing against the same Bessel prefix lower bound \(0.11Y\) establishes all the remaining signs.

This proves the asserted fixed angular region. When \(K\ge2\cdot10^{32}\) and \(Ku<10^6\), necessarily \(\theta<10^{-26}\); the other frequencies have their established true signs. Taking the endpoint and parity count proves the whole-board conclusions.
