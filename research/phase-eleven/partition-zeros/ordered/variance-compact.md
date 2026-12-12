# A uniform strict Gamma window at bounded degree and bounded shape

Use the [Gamma rows](unit-theorem.md) \(R_{n,j}^{(\kappa)}(t)\).
Write \(d_n=\lfloor n/j\rfloor\) and \(x_{n,i}\) for the increasing
root moduli in \(y=t-1\), with the empty list for a constant.
Keep \(j,\kappa\) fixed across compared rows.

**Theorem.** Given finite \(A,D\ge1\), there exist \(J\ge2\)
and \(c>0\), depending only on \(A,D\), such that for
\[
 j\ge J,\qquad 0<\kappa\le A,\qquad 0\le n\le Dj,\qquad 1\le e\le j
\]
both rows \(n,n+e\) have their full numbers of simple negative roots
and strictly interlace. In fact
\[
 \log\frac{x_{n,i}}{x_{n+e,i}}\ge c\,\frac ej
 \quad(1\le i\le d_n),\qquad
 \log\frac{x_{n+e,i+1}}{x_{n,i}}\ge c
 \quad(1\le i<d_{n+e}).                                             \tag{1}
\]
Both bounds hold also for the original root moduli \(x_{n,i}-1\).

For the ordered point see [Schubr, Theorem 1.3](https://doi.org/10.5281/zenodo.24575152)
and [Zuo's bounded window](https://github.com/AlexZander-666/ordered-partition-large-blocks/blob/69edf9c331d7f73a16e5b61c1e949685f5baf1a3/bounded-window/README.md),
including the treatment of roots escaping at integer lengths.
The [bounded-shape proportional theorem](../../../phase-nine/ordered/proportional-cutoffs.md)
and its [all-shape extension](../../../phase-ten/ordered/all-shapes-proportional.md)
give the individual rows. The [independent exponent strip](../../../phase-ten/ordered/rod-exponent-strip.md)
gives full windows for a sufficiently small scale at each fixed
cutoff. The [bounded-mark comparison](gamma-finite-delay.md)
uses a length difference in the continuum model. The
[unit theorem](unit-theorem.md) gives all windows through shape one,
and the [extension beyond one](above-unit.md) includes all sufficiently
large cutoffs up to shape \(101/100\) on the diagonal. Here the
translated coefficients also control the last root at the moment a
new degree appears, through the whole bounded shape range.

## Coefficients and one-step ratios

Put
\[
 R=\log(1+\kappa),\qquad H(z)=1-(e^z-1)/\kappa,\qquad
 U(z)=\sum_{l\ge0}j!z^l/(j+l)!,
\]
\[
 h=(1+\kappa)R/\kappa,\qquad L=\frac{(1+\kappa)R\,j!}{j R^j}.
\]
For \(p=\kappa+k\) and integer \(m\), write
\[
 \begin{aligned}
 B_{m,k}&=R^m[z^m]H(z)^{-p}U(z)^k
        =[w^m]J_k(w)(1-w)^{-p},\\
 J_k(w)&=U(Rw)^k\left(\frac{H(Rw)}{1-w}\right)^{-p},
 \end{aligned}
\]
with negative indices zero. Expanding in \(t-1\) gives
\[
 \begin{aligned}
 P_n(s)&=\frac{\Gamma(\kappa)h^\kappa R^n}{n!j^{\kappa-1}}
           R_{n,j}^{(\kappa)}(1+Ls)
       =\sum_k \alpha_{n,k}s^k,\\
 \alpha_{n,k}&=\frac{\Gamma(p)h^p B_{n-jk,k}}{k!j^{p-1}} .
 \end{aligned}                                                         \tag{2}
\]
Thus the positive moduli in the \(s\) coordinate are
\(\xi_{n,i}=x_{n,i}/L\).

Throughout, \(k\) ranges over a fixed finite set, say \(0\le k\le D+3\).
As \(m\to\infty\), uniformly in these indices, \(j\ge2\) and
\(0<\kappa\le A\),
\[
 \begin{aligned}
 \Gamma(p) B_{m,k}&=J_k(1)m^{p-1}(1+O(1/m)),\\
 v_{m,k}:=\frac{B_{m+1,k}}{B_{m,k}}
     &=1+\frac{p-1}{m+1}+O((m+1)^{-2}).
 \end{aligned}                                                         \tag{3}
\]
Indeed \(J_k\) is uniformly analytic and bounded on a fixed closed
disk of radius \(r>1\). The other zeros of \(H(Rw)\) are
\(1+2\pi i l/R\) for nonzero integers \(l\), and \(H(Rw)/(1-w)\)
tends to one on that disk as \(\kappa\downarrow0\). Take the logarithm
vanishing at zero. In particular \(J_k(1)=U(R)^k h^{-p}\) stays
bounded away from zero. For \(k=0\) the coefficients of positive
index \(l\) are \(O(\kappa r^{-l})\).

Let \(b_m(p)=(p)_m/m!\). In \(B_{m,k}/b_m(p)\) the factor
\(b_{m-l}(p)/b_m(p)\) for \(l\le m/2\) equals \(1+O(l/m)\) and
changes by \(O(l/m^2)\) at the next step by the exact binomial ratio.
The tail in either sum is exponentially small. In fact for \(q\ge1\),
\(\Gamma(p)b_q(p)=q^{p-1}(1+O(1/q))\) by uniform Stirling estimates,
and at \(q=0\) the possible pole of \(\Gamma(p)\) is canceled by
the extra \(\kappa\) in the coefficient of \(J_0\).
Thus the quotient is \(J_k(1)+O(1/m)\) with first difference
\(O(1/m^2)\), giving (3).

For \(k\ge1\) and every \(m\ge0\) we have
\[
 B_{m,k}\asymp (m+1)^{p-1},\qquad
 1\le v_{m,k}\le 1+\frac{C}{m+1},
\]
\[
 v_{m,k}\ge1+\frac{c_0}{m+1}\quad\text{if }p-1\ge1/2.                \tag{4}
\]
For bounded \(m\) the first estimate follows from uniform boundedness
and the contribution \(b_m(p)(R/\kappa)^m\) of singleton terms.
By [log-concavity in the residual](variance-tail.md#an-exact-monotonicity),
\(v_{m,k}\) is nonincreasing in \(m\) and by (3) tends to one.
When \(p-1\ge1/2\), (3) gives the last bound for all \(m\) beyond a
fixed index. Monotonicity propagates a positive lower bound on
\(v_{m,k}-1\) back over the finite initial interval.

## Roots at finite continuum positions

It suffices to prove a uniform positive lower bound on
\(j\log(\xi_{n,i}/\xi_{n+1,i})\) for \(j\le n\le(D+1)j\) and on
\(\log(\xi_{n+j,i+1}/\xi_{n,i})\) for \(j\le n\le Dj\).
We work along arbitrary sequences with \(j\to\infty\), passing to
\(\kappa\to a\in[0,A]\), \(n/j\to x\ge1\), and a fixed rank.
The individual-row theorem cited above applies throughout these
bounded length ranges, including all intermediate rows.

For \(x>1\), (2)–(4) give coefficientwise convergence
\[
 P_n(s)\longrightarrow E_a(x,s)
     =\sum_{0\le k<x}\frac{(x-k)^{a+k-1}}{k!}s^k .
\]
Indeed \(U(R)\to1\), and the possible term \(k=x\ge2\) is
\(O(((m+1)/j)^{p-1})=o(1)\) for \(m=n-jk\ge0\).
The [continuum theorem](../../../phase-nine/ordered/proportional-cutoffs.md#a-weighted-interval-of-hard-rods)
gives simple negative zeros, strict directed interlacing from \(x\)
to \(x+1\), and for \(Y_a(x,s)=x^{1-a}E_a(x,s)\) the identity
\[
 \partial_xY_a(x,s)=s w_a(x)Y_a(x-1,s),\qquad
 w_a(x)=\frac{(x+a-1)(x-1)^{a-1}}{x^a},
\]
with \(Y_a=1\) through length one. The identity at an integer
\(x\ge2\) uses the common one-sided derivative when it exists.
For every \(1\le i<x\), \(-\xi_{n,i}\) therefore converges to
the \(i\)-th zero \(r_i\) of \(E_a(x,\cdot)\) from the right.
This follows by taking small disjoint disks around the simple
zeros and using coefficient convergence on every compact disk.
The zero of rank \(i+1\) at \(n+j\) likewise has a finite limit
at length \(x+1\). Strict continuum interlacing makes the limiting
full-shift log gap positive.

For the adjacent step, except at \((x,a)=(2,0)\),
\[
              j(P_{n+1}-P_n)\longrightarrow\partial_xE_a(x,\cdot).
                                                                         \tag{5}
\]
For \(k<x\) multiply the coefficient in (2) by \(j(v_{m,k}-1)\)
and use (3). For \(k=x\ge2\), (4) bounds the scaled difference
by \(O(((m+1)/j)^{p-2})\) when \(m\ge0\), and at \(m=-1\) the
bound is \(O(j^{2-p})\). Both tend to zero outside the exception.
By the real mean value theorem at the two converging roots,
\[
 j(\xi_{n+1,i}-\xi_{n,i})\longrightarrow
 \frac{\partial_x E_a(x,r_i)}{\partial_s E_a(x,r_i)}
 =r_i w_a(x)\frac{Y_a(x-1,r_i)}{\partial_sY_a(x,r_i)}<0 .             \tag{6}
\]
The last quotient is positive by directed interlacing, or by
linearity when \(1<x\le2\).

At \((2,0)\) the limiting polynomial is \(1/2+s\).
In (5) the constant and linear coefficients tend to \(-1/4\)
and zero. With \(m=n-2j\) the quadratic coefficient is
\[
 \frac{\Gamma(\kappa+2)h^{\kappa+2}}{2j^\kappa}
       [w^{m+1}]J_2(w)(1-w)^{-1-\kappa}.
\]
It is bounded with limsup at most \(1/2\). For \(m+1\to\infty\)
use the same binomial transfer as in (3) and
\(((m+1)/j)^\kappa\le1\) eventually. For bounded nonnegative
\(m+1\), use \(J_2\to1\) and \(j^{-\kappa}\le1\).
Negative indices give zero. At the converging root the scaled
difference thus has limsup at most \(-1/4+1/8=-1/8\), and the
limiting derivative in \(s\) is one. In every case \(i<x\),
\[
 |\xi_{n+1,i}-\xi_{n,i}|=O(1/j),\qquad
 \liminf j\log(\xi_{n,i}/\xi_{n+1,i})>0.                            \tag{7}
\]

## The root entering at an integer length

The remaining rank is \(i=x=k\ge1\), so \(n=kj+m\)
with \(0\le m=o(j)\). Define
\[
 T_n=\frac{\alpha_{n,k-1}}{\alpha_{n,k}},\qquad
 S_n=\sum_{1\le i<k}\xi_{n,i}.
\]
Here \(k\) is the top degree, also in row \(n+1\).
By Viète's formula and (2)–(4),
\[
 \xi_{n,k}=T_n-S_n,\qquad
 T_n\asymp\left(\frac{j}{m+1}\right)^{\kappa+k-1},\qquad
 \frac{T_{n+1}}{T_n}=\frac{v_{m+j,k-1}}{v_{m,k}}.                    \tag{8}
\]
In fact \(\alpha_{n,k-1}\to1/(k-1)!\), including \(k=1\).
For \(k\ge2\), \(T_n\to\infty\), \(S_n=O(1)\), and by (7)
\(S_{n+1}-S_n=O(1/j)\). For \(k=1\) the sum is empty and
\(\xi_{n,1}=T_n\) even if \(\kappa\downarrow0\) so fast that
\(T_n\) stays bounded. Applying (8) at the next integer length
with the same residual \(m\) gives
\[
       \frac{\xi_{n+j,k+1}}{\xi_{n,k}}\asymp\frac{j}{m+1}
            \longrightarrow\infty.                                \tag{9}
\]

For \(k\ge2\) put \(q=T_{n+1}/T_n=1+O(1/(m+1))\). Then
\[
 \frac{\xi_{n+1,k}}{\xi_{n,k}}-q
     =\frac{(q-1)S_n-(S_{n+1}-S_n)}{T_n-S_n}
     =O\!\left(\frac{1}{(m+1)T_n}\right)=O(1/j).
\]
For \(k=1\) the difference is zero. As \(v_{m+j,k-1}=1+O(1/j)\),
if \(\kappa+k-1\ge1/2\) then
\[
 \log\frac{\xi_{n,k}}{\xi_{n+1,k}}
 =\log v_{m,k}+O(1/j)\ \gtrsim\ \frac{1}{m+1}
\]
by (4) and \(m=o(j)\). In the remaining case \(k=1,\ \kappa<1/2\),
(3) gives \(v_{m+j,0}\le1-1/(3j)\) eventually, whereas
\(v_{m,1}\ge1\). The exact ratio in (8) supplies the required
strict bound even at this corner.

Every sequence of ranks thus has a subsequence on which both
required lower limits are positive. This proves uniform positive
bounds by contradiction. Summing the one-step logarithms gives the
first inequality in (1). When rank \(i+1\) exists at \(n+e\), its
modulus decreases from there through \(n+j\), so the full-shift
bound gives the second. Rows \(n<j\) have no old ranks.
The scale \(L\) cancels from each ratio. Finally, subtracting one
from two ordered moduli greater than one increases the larger-to-smaller
ratio, proving the assertion in the original mark. \(\square\)
