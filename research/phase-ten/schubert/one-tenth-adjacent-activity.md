# Adjacent Schubert ranks interlace through total cell activity one tenth

Fix any board supported on rows \(1,\ldots,n-2\), with finite nonnegative weights on its cells. If \(T=\sum_e w_e/(1+w_e)\le1/10\), then appending the empty last row gives strict interlacing of all the negative roots at ranks \(n-1,n\). The same board can be extended indefinitely. The proof controls the moving outside roots as well as every interior gap.

Use \(x=\cos\phi,\ u=\sin\phi,\ M_m=m+3/2,\ z_m=M_m u\), and \(v_m=(A_m,uA_m'/m)\), with \(v_0=(1,0)\). Write \(F_m\) for the normalized full weighted row. The [one-third theorem](one-third-cell-activity.md) gives all simple roots and their strict interlacing with the corresponding ordinary Jacobi critical points. The placement law and its factorial-moment bounds are the same at the two adjacent ranks. The previous [two-rank argument](adjacent-small-cell-activity.md) gives the rotation and contraction formula \(\|v_m\|\le1\).

## Excluding the outside interval

If \(n\ge3,\ z_n\le7/3\), then \(x\ne0\) and
\[
 b=\frac{nu}{2|x|}=\frac{nz_n}{2\sqrt{M_n^2-z_n^2}}
      \le z_n/2\le7/6,
\]
since \(M_n^2-n^2=3n+9/4>(7/3)^2\). Divide the excursion sum by \(x^n\). Its constant term is the empty placement probability, at least \(1-\mathbb E D\ge.9\). For \(k\ge1\) the total coefficient of \((-u^2/(4x^2))^k\) is at most the unconstrained path count \(\binom n{2k}\mathrm{Cat}_k\). The absolute sum of those terms is bounded by
\[
          \sum_{k\ge1}\frac{b^{2k}}{k!(k+1)!}
                    \le\frac{b^2/2}{1-b^2/6}<.881 .
\]
Thus every root of \(F_n\) satisfies \(z_n>7/3\).

## The norm of a Jacobi row and its derivative

Write \(v_m=(A,d)\), \(\ell=m/M_m\), \(a=1-3/(4z_m^2)\), and \(c=3\cot\phi/(2M_m)\). The energy form is
\[
                Q_m=(\ell d-cA)^2+aA^2=E_m(\phi)/(u^3M_m^2).
\]
The [central energy](../../priority-frontier/schubert/single_cut.md) gives \(Q_m\le(8/\pi)z_m^{-3}\) on the positive quadrant, and parity gives the same estimate on the other half. At the actual roots of \(F_n\), energy comparison gives \(Q_n\ge(9/4)a z_n^{-3}\), since \(q(\pi/2)\le M_n^2\). Here \(a>169/196\), \(|c|<9/14\). As \(a,\ell\le1\), the operator norm upper bound on this quadratic form is the squared norm of the shear of coefficient \(|c|\),
\[
 \frac{Q_n}{\|v_n\|^2}
  \le\big(\sqrt{1+c^2/4}+|c|/2\big)^2
  \le1+|c|+c^2/2+|c|^3/8<1.9.
\]
Indeed replacing \(\ell\) by one in the absolute triangular map increases its positive-coordinate majorant. Since \((9/4)(169/196)>1.9\), this proves \(\|v_n\|>z_n^{-3/2}\) at every root.

For every \(m\ge2\) and every angle, we also have
\[
                    \|v_m\|\le(16/5)z_m^{-3/2}.                    \tag{1}
\]
Use contraction when \(z_m\le(16/5)^{2/3}\). Beyond this point \(z_m>43/20\), so \(a>.83\) and \(c^2<.49\). For \(m\ge4\), \(\ell^2\ge(8/11)^2>.52\). The determinant of the matrix of \(Q_m\) less \(I/4\) is \((a-1/4)(\ell^2-1/4)-c^2/4>0\), using these bounds. Its second diagonal is positive. For \(m=3\), \(\ell^2=4/9>.44\), and \(c^2=9/(4z_m^2)-9/(4M_m^2)<.49-1/9<.379\); the same determinant is positive. Thus \(Q_m\ge\|v_m\|^2/4\), giving (1) by \(32/\pi<(16/5)^2\). Finally at \(m=2\) direct substitution gives \(\|v_2\|^2=1-15u^2/16\). The maximum of \((7u/2)^3(1-15u^2/16)\) on the unit interval is \(5488/625\), at \(u=4/5\), also below \((16/5)^2\).

## The complete signed vector at each actual root

The vector of a nonempty inclusion–exclusion subset of \(h\) cuts has the first \(h\) scalar gap factors and the final factor \(v_{n-i_h}\). This last gap has length at least two by the support assumption. A largest gap \(m\) satisfies \(M_n/M_m\le h+1\). If this is the last gap, apply (1); otherwise use the scalar bound \(|A_m|\le 2z_m^{-3/2}\). Every other factor has norm at most one. Thus the contribution \(V_I\) of that subset has magnitude at most \((16/5)(h+1)^{3/2}z_n^{-3/2}\). At any root of \(F_n\), this is at most \((16/5)(h+1)^{3/2}\|v_n\|\).

Take the scalar product of the complete two-rank vector \((F_n,(F_{n-1}-xF_n)/u)\) with \(v_n\) itself. Its unrestricted term contributes precisely \(\|v_n\|^2\). By the factorial-moment estimate and Cauchy–Schwarz, the other terms have total absolute cost relative to this at most
\[
       (16/5)\sum_{h\ge1}(h+1)^{3/2}\frac{T^h}{h!}<.994 .
\]
Indeed at \(T=1/10\) the first three terms of the sum before the prefactor are \(2\sqrt2/10,3\sqrt3/200,8/6000\). The remaining tail is below \((3/10)^4/[24(1-3/50)]\) since \((h+1)^{3/2}\le3^h\). Rational bounds \(\sqrt2<99/70,\sqrt3<26/15\) give the displayed comparison.

The scalar product is therefore positive. At a root of \(F_n\) it equals \((uA_n'/n)F_{n-1}/u\), so the sign of \(F_{n-1}\) there equals the sign of \(A_n'\). These signs alternate by the ordinary critical-point interlacer. Each consecutive pair of roots of \(F_n\) thus contains one simple root of \(F_{n-1}\), exhausting its degree. The case \(n=2\) is the unweighted pair. The increasing fractional transformation gives the same strict interlacing on the negative \(Z\)-axis.
