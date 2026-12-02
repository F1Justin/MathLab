# Two arbitrary weighted columns through one five-hundred-twelfth of the rank

For every \(1\le H\le K<n\) with \(n\ge512K\), every choice of the short-column counts and all finite independent nonnegative weights, the board \(1^p,2^q,H,K\) has exactly \(n\) simple negative zeros. The new rank range uses the archived free groups on three angular bands. The estimates below reduce both their weighted transfer error and the central-spectrum error without additional height tests.

Absorb heights one and two into the short groups. The [all-rank bounded theorem](bounded-height-convolutions.md) covers \(K\le33\), so take \(K\ge34\). Put \(r=\cos\theta,\ u=\sin\theta\), and let \(V_j=A_{n-j}/A_{n-1}\) at a positive ordinary Jacobi zero. The [outer theorem](outer-true-proportion.md) already proves all required signs at \(r\ge63/64\) for \(n\ge64K\).

## The three intermediate bands

On \(1/2\le r\le63/64\) we have \(u>1/6\). For every \(k\le K,\ j\le k\), the monic reverse comparison gives
\[
           |uV_j-\sin(j\theta)|<0.00295\,j/k.                         \tag{1}
\]
In fact the amplitude error is bounded by \((j/k)[(512/511)^{3/2}-1]\). The monic residual before multiplication by this amplitude is at most \(\epsilon_j/(1-\epsilon_j)\), with \(\epsilon_j=3j/[4u(n-j)^2]\le(j/k)\epsilon_k\). Even when \(k<34\), \(\epsilon_k\le3K/[4u(n-K)^2]<0.00000051\). These inequalities give (1). The [monic comparison](outer-true-proportion.md) follows directly from the tridiagonal recurrence and applies throughout this interval.

Two summable forward estimates will be used. For \(d\ge34\) the empty forward factor has
\[
 u\sum_{i=1}^d(i/d)|A_i|<1.21,\qquad
 \sum_{i\ge1}|A_i|<5.2/u.                                             \tag{2}
\]
For the first bound set \(T=(9/4)^{2/3}<1.72,\ Y=du\) and \(f(s)=s\min(1,(9/4)s^{-3/2})\). The Jacobi envelope bounds the left side by \(u\sum_{i\le d}f(iu)/Y\). Since \(f\) increases and then decreases, the excess of this right-endpoint sum over the integral is at most \(uT/Y=T/d\). For \(Y\le T\) the integral divided by \(Y\) is \(Y/2\). Above \(T\) it is \(2T^{3/2}/\sqrt Y-3T^2/(2Y)\), with maximum \(2T/3\). This proves (2). [Jacobi energy and absolute sum](free-frequency-cutoff.md)

Let \(E_i\) be the sum of the absolute admitted raw factors of any decorated group at row \(i\), retaining the actual row-two exception. Then
\[
                     \sum_i E_i<18,\qquad E_i<1.6u.                   \tag{3}
\]
For the first raw mask \(D_{i,1}\), its modulus is below \(3u/7\). If \(iu\ge6\), the differentiated energy estimate
\[
 |D_{i,1}|/u
 \le [\sqrt3+3/((i-1)u)]\,((i-1)u)^{-3/2}
 <3.1(iu)^{-3/2}
\]
uses \((i-1)u\ge5\). Sum the former bound to \(6/u\) and the latter by its integral starting at \(u\lfloor6/u\rfloor\ge5\). Their total is at most \(18/7+6.2/\sqrt5<5.35\). The shifted mask formulas give \(\sum_i E_i\le3(5.35)+(u^2/4)(1+5.2/u)<18\), with the same pointwise bound as in the earlier finite-frequency proof. [Derivative estimate](free-frequency-cutoff.md) · [Admitted shifted masks](finite-upper-frequency.md)

For the empty whole group, the two single terms count each forward index at most \(K-1\) times. The absolute coefficient of its triple change, including the \(k/K\) in (1), is bounded by
\[
 \sum_{j<k\le K}(k/K)|A_jA_{k-j}|
 \le\min\!\left(2(1.21)(5.2)/u^2,\ K^2/3\right)<2.06 K/u .
\]
Indeed \(k=j+(k-j)\), and the sum of \(k/K\) over the full unweighted triangle is \((K^2-1)/3\). For decorated groups use (3) and the unweighted bound \(\min(18(5.2)/u,1.6uK^2/2)\) on the triple. The respective downward losses per unit \(K\) are therefore at most
\[
 \frac{0.00295(1.21+2.06)}{ru^2},\qquad
 \frac{0.00295[18+\sqrt{18(5.2)(1.6)/2}]}{ru}
                     +\frac{3K}{8(n-1)}.                              \tag{4}
\]
The last term comes only from the two-short drift. The first raw drift is fixed and the second is increasing here. The original free bands have endpoints \(32/64,48/64,60/64,63/64\) and certified respective margins per \(K\) exceeding \(0.332,0.383,0.509\). For (4), lower-bound \(r\) by each band's left endpoint and \(u\) by its right-endpoint value. The empty losses are respectively below \(0.045,0.107,0.333\) and the decorated losses below \(0.241,0.304,0.480\). Each preserves its archived strict margin. [Exact free certificate comparisons](../verification/free-band-proportion.log) · [Band coverage](free-all-to-finite.md)

The original band certificates omit a short-first strip and the infinite frequency tail. If \(X=Hu\le17/20\), each empty pair is positive by \(A_jV_j\ge5j/8\) through the first quadrant and the covariance cost at most \(1.00295 j/2\). At \(j=1\) use \(A_1V_1=r>23/24\). For the raw decorated pairs the exact [short-first free estimates](free-scaled-polynomials.md) give margins *before division by* \(r\) exceeding \(0.009\) for each mask. Indeed at \(X=17/20,\ u=17/60,\ r=23/24\) subtract
\[
 (1+X)X/4+3/7,\quad (1+X)X/2+6/7+u/4,\quad
 (1+X)X/4+3/7+u/4
\]
from \(r,\ r(2-5u^2/2),\ r(1-u^2/2)\), respectively. The three reverse-factor changes cost at most \(3(0.93)(0.00295)\) in these units and the possible negative drift change is smaller than \(0.00001\). This proves the physical signs on the omitted strip.

For an increment at \(Y=ku\ge128,\ X>17/20\), the old free empty margins in units of \(ru^2\) exceed \(0.0023X,0.011,0.026,0.01\) on the consecutive \(X\)-ranges cut by \(4,16,22\). Below \(4\), the early weight \(j/k\le X/Y\) bounds the loss from (1) by \(0.00295X(4/128+1/330)\). The second term uses the original bound \(X/330\) on the absolute late coefficient. For \(4\le X\le22\) the normalized absolute loss is at most \(0.00295[5.2(22/128)+104/128^{3/2}]<0.003\). For \(X\ge22\), (2) and the original late-coefficient bound give \(0.00295(1.21+0.22)<0.005\). The free decorated increment exceeds \(0.087H\). The three reverse losses cost at most \(3(1.6)(0.00295)H/r\), and the adverse drift costs less than \(0.001H\). Thus the tail increments remain positive. The equal-height triangle equals the triangle with first height one less. Induction from the certified starting heights closes the three intermediate bands. [Frequency-tail estimates and induction](free-all-to-finite.md)

## The central spectrum

At \(0<r\le1/2\) the [central theorem](finite-central-cutoff.md) already suffices for \(n\ge220000\), leaving \(34\le K\le429\). We record the improved central transfer for any \(K\ge34,\ n\ge512K\):
\[
 |Q_n-Q^*|<
 \begin{cases}
 (139\sqrt H+124)K/n &\text{empty},\\
 (121H+410)K/n &\text{decorated}.
 \end{cases}                                                         \tag{5}
\]
Use the orthonormal normalization \(V_j=\gamma_j(U_{j-1}+e_j)\) of the central theorem. Through \(K\) we have \(\gamma_j<1.003,\ 0\le\gamma_{j+1}-\gamma_j<1.51/n,\ |e_j|\le2.4j/n^2,\ 1/r<1.001n\). The amplitude follows from \(\gamma_j\le(512/511)^{3/2}\). Its logarithmic derivative is bounded by \(3/[2(n-K+1)]\). The residual and true-node bound are precisely those of the [orthonormal recurrence](../../phase-nine/schubert/central-all-ranks.md) and [finite convolution](finite-central-convolution.md).

For the empty prefix, Abel summation of \(u^2 S^*_j-2\), of absolute value at most \(9/\sqrt j\), costs \(27(1.51)\sqrt D/n\) through \(D\). The residual costs at most \(1.003(2.4)(1.001)(4.32)\sqrt D/n\). The total is below \(52\sqrt D/n\). For each decorated correction the free partial sums lie in \([-7,10]\), so amplitude change costs at most \(17(1.51)D/n\). The residual costs at most \(1.003(2.4)(1.001)(14)\sqrt D/n\), since \(\sum_{i\le D}i|F_i|\le14\sqrt D\). The correction change is below \(60D/n\). Thus the two empty singles cost at most \((4/3)104 K\sqrt H/n\), and the decorated singles at most \(120HK/n\), including the exceptional second prefix. The raw drift changes by less than \(HK/n\).

In the [central triple estimate](finite-central-cutoff.md) every suffix in its amplitude expansion is bounded by \(71\) or \(242\) respectively. Its amplitude change therefore costs \(71(1.51)K/n\) or \(242(1.51)K/n\). Each unit forward shift costs at most \(1.003(2.4)(1.001)(33\sqrt K+29)/n<16K/n\) for its residual. The empty shift has weight one and the decorated absolute shift weights sum to at most \(2.75\). This proves (5).

Every individually tested central case has \(Q^*>K/4\), and through \(K=112\) even \(Q^*>K/3\). The empty loss in (5) is below \(K/4\) for \(K\ge34\). The decorated loss is below \(K/3\) for \(34\le K\le58\) and below \(K/4\) thereafter. For untested empty cases \(K\ge337\) the free value exceeds \(0.23(K-1)+1.27H-71\). This exceeds the empty loss already at \(K=337\) after replacing \(H\) by \(3\) on the lower side and by \(K\) on the loss side. The difference increases. For an untested decorated case reduce the diagonal to \(H<K\). The free value exceeds \(R+16\) with \(R=(H^2+(K-63)H)/8-257.5\ge0\). Through \(H=64\) the loss is below \(16\). Above it, \(R\ge H(H-31)/4-257.5\) already dominates (5) at \(65\) and increases faster. This proves the central strict signs. [Archived central minima](../verification/free-central-all.json) · [Coverage of untested groups](finite-central-cutoff.md)

Every present mixed group now has its strict outward sign. The all-height single-column theorem and the short-only signs give the ordinary alternating-node root count, with the zero-weight board provided by \(A_n\) itself. None of the argument bounds either long-column weight.
