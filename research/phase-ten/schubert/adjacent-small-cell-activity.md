# Adjacent-rank interlacing for arbitrarily many weak Schubert columns

Fix a board supported in rows \(1,\ldots,n-2\). Its cells may carry independent nonnegative weights and its width and heights are arbitrary. If \(T=\sum_e w_e/(1+w_e)\le1/2000\), the roots at rank \(n-1\) **strictly interlace** those at rank \(n\), obtained by appending a unit part. Both complete rows have simple negative zeros. Repeating the result gives an infinite strictly interlacing sequence for each such board. The [arbitrary-weight single-column result](../../priority-frontier/schubert/discrete_cut_interlacing.md) introduced the two-dimensional transfer test used here; the proof below controls every cut subset and both extreme zeros.

Use \(x=\cos\phi,\ u=\sin\phi,\ M_m=m+3/2\), and the normalized unweighted polynomials \(A_m(x)\). Let \(F_m\) denote the average of \(F_{m,J}\) under the normalized placement law on this fixed board. Write \(D=|J|\), so \(\mathbb E\binom Dh\le T^h/h!\). Both \(F_n,F_{n-1}\) are strictly interlaced by their respective Jacobi derivatives by the [one-third theorem](one-third-cell-activity.md). We compare the two rows at the actual zeros of \(F_n\). The case \(n=2\) is unweighted.

## Keeping the extreme root inside the transfer region

For \(n\ge3\), each such zero satisfies \((n-1)u>(8/5)|x|\). By parity consider \(x>0\) violating this inequality. In the path expansion divided by \(x^n\), the coefficient of the constant term is the probability \(p_0\) of an empty placement, since the path with all horizontal steps visits no positive height. Every coefficient multiplying \((-u^2/(4x^2))^k\), \(k\ge1\), is nonnegative and at most \(\binom n{2k}\operatorname{Cat}_k\), the unconstrained path count. Hence the total absolute nonconstant part is at most
\[
  \sum_{k\ge1}\frac{b^{2k}}{k!(k+1)!}
     \le\frac{b^2/2}{1-b^2/6}\le\frac{18}{19},
 \qquad b=\frac{nu}{2x}\le\frac65 .
\]
But \(p_0\ge1-\mathbb ED\ge1-T>18/19\). This also covers the positive endpoint. Negative \(x\) follows by parity, and \(x=0\) already satisfies the required strict inequality.

## A vector bound on every cut product

Set \(v_m=(A_m,d_m)\), \(d_m=u A'_m/m=(A_{m-1}-xA_m)/u\) for \(m\ge1\), \(v_0=(1,0)\), \(z_m=M_m u\). The forward rank step is a rotation after the diagonal contraction with entries \(1,(m-1)/(m+2)\), hence \(\|v_m\|\le1\). Also on the whole open interval
\[
          \|v_m\|\le8 z_m^{-3/2}.
\]
For \(z_m\le4\) this follows by contraction. Otherwise \(m\ge3\). The center energy estimate \(M_m E_m(\pi/2)\le8/\pi\) and energy increase give
\[
 \left(\frac m{M_m}d_m-\frac{3\cot\phi}{2M_m}A_m\right)^2
     +\left(1-\frac3{4z_m^2}\right)A_m^2
       \le (8/\pi) z_m^{-3}.
\]
Use \(|A_m|\le2z_m^{-3/2}\), \(|3\cot\phi/(2M_m)|<3/8\), \(M_m/m\le3/2\) to get the claim. Parity allows the energy argument on the positive quadrant.

At any actual zero from the preceding section, \(z_n^{-2}=M_n^{-2}(1+\cot^2\phi)<1/2\), because \(|\cot\phi|<(5/8)(n-1)\). The lower central energy and its potential comparison give \(E_n(\phi)\ge(9/(4M_n))(1-3/(4z_n^2))\ge45/(32M_n)\). The displayed quadratic form for \(n\), which equals \(E_n(\phi)/(u^3 M_n^2)\), is at most \(3\|v_n\|^2\), using \(|3\cot\phi/(2M_n)|<15/16\). Consequently
\[
                     \|v_n\|\ge (2/3)z_n^{-3/2}.                       \tag{1}
\]

Set \(\theta=3x/((n-1)u)\), \(D_\theta(a,d)=(a-\theta d,d)\), and \(Q(v)=D_\theta(v)\cdot v\). At all zeros of \(F_n\) the preceding bounds give \(|\theta|<15/8,\ Q(v)>\|v\|^2/16\) for nonzero \(v\), and \(\|D_\theta(v)\|\le(23/8)\|v\|\).

For \(h\) cuts \(i_1<\cdots<i_h\) write \(i_0=0\) and \(i_{h+1}=n\). The vector contributed by that inclusion–exclusion product to the two-rank coordinates is
\[
       V_I=\left(\prod_{b=1}^{h}A_{i_b-i_{b-1}}\right)v_{n-i_h}.
\]
Indeed the adjacent rank changes just the last gap, using \(d_m=(A_{m-1}-xA_m)/u\). One of the \(h+1\) gaps has length at least \(n/(h+1)\). Use the decay bound in that gap and the contraction bound for all the others, obtaining \(\|V_I\|\le8(h+1)^{3/2} z_n^{-3/2}\). By (1) it follows that
\[
           |D_\theta(v_n)\cdot V_I|/Q(v_n)\le552(h+1)^{3/2}.
\]
The complete two-rank vector is \((F_n,(F_{n-1}-xF_n)/u)\). Its empty **cut** term is always \(v_n\), including for a nonempty placement. The absolute loss in its scalar product with \(D_\theta(v_n)\), divided by \(Q(v_n)\), is at most
\[
      552\sum_{h\ge1}(h+1)^{3/2}\frac{T^h}{h!}
       \le552(e^{3T}-1)\le 1656/1997 <1 .
\]
At each zero of \(F_n\) this scalar product is therefore \(d_nF_{n-1}/u>0\). The sign of \(d_n\) alternates on the \(n\) roots because the \(n-1\) ordinary critical points strictly interlace \(F_n\). Hence \(F_{n-1}\) has one root in each consecutive gap, exhausting its degree. The monotone fractional transformation takes this interlacing to the physical \(Z\)-roots.
