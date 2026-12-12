# The first bad row at a typical integer threshold

Use \(X_j\) for either the first failed strict window \(N_{\rm win}\)
or the first nonreal row \(N_{\rm nr}\) at ordinary weight one, as
defined [here](ordinary-first-window.md). Write
\[
 z=(2j)^{1/3},\quad R=z^2,\quad
 p=\text{largest odd integer below }z,\quad a=z-p,\quad
 d_*=\sqrt{3az},\quad r_c=\frac{z^3}{p},\quad
 r_*=r_c-d_*+\frac32+\log(z/d_*).
\]
The [earlier growth result, Corollary 7](https://hexagonmath.org/pdf/2612.00873v1#page=8)
gives the leading logarithmic scale for the first nonreal row.
We locate both indices to relative error tending to zero at typical
cutoffs, and count the exceptions for each fixed error.
There is no equality of \(z\) to an odd integer. The reference
radius \(r_c\) solves \(j/r_c=p/2\).

**Theorem.** As \(j\to\infty\), if
\[
                      za\to\infty,\qquad z(2-a)\to\infty,
\]
then simultaneously
\[
               W(X_j)=r_*+o(1),\qquad X_j\sim r_*e^{r_*}.         \tag{1}
\]
In fact the second condition may be replaced by
\[
 \limsup D(T_+)<0,\qquad T_+=\frac{2j-(p+2)^3}{6(p+2)},\qquad
 D(T)=\frac{\pi^2}6+\frac5{16}+\frac32T.                          \tag{2}
\]
For the other side of this transition, or when \(za\) stays
bounded, see the [odd-cube law](ordinary-resonance.md). In
particular that law locates \(X_j\) to the same relative accuracy
along sequences with a finite limiting \(T_+\) and \(D(T_+)\)
bounded away from zero on the positive side. At \(D(T_+)\to0\)
we do not assert (1).

For each fixed relative tolerance, (1) fails that tolerance for
at most \(O(J^{2/3})\) integers \(j\le J\). For a uniform random
integer \(j\) between 2 and \(J\), the two indices have ratio
tending to 1 in probability. For either one,
\[
 \left(\frac{W(X_j)-R}{z},\ \frac{r_c-W(X_j)}{\sqrt z},\
 W(X_j)-r_c+d_*-\tfrac12\log z\right)
 \ \Rightarrow\
 \left(U,\sqrt{3U},\frac32-\tfrac12\log(3U)\right),              \tag{3}
\]
where \(U\) is uniform on \([0,2]\). The limits hold jointly with
the same \(U\) for both choices. Finitely many undefined
expressions at small \(j\) may be assigned arbitrary values.

Along **all** integer thresholds, the first coordinate has
precisely the cluster set \([0,2]\). When \(a\to0\) only 0 occurs. When \(a\to2\)
only the endpoints can occur and both are attained. The two indices can be treated
separately in this assertion.

## A comparison in the residual radius

The changing fractional part in this problem is most easily
handled before replacing \(s\) by the row radius \(r=W(n)\).
Use the notation and contour bounds of the
[moving-phase lemma](ordinary-moving-half.md), with \(d\) the
coefficient curvature, distinct from \(d_*\). We work on sequences
with
\[
       R+\log z-O(1)\le r\le R+2z+O(\log z),\qquad
       b=j/r^{3/2}=\tfrac12+O(1/z).
\]
A limit of \(j/r\bmod1\) away from \(1/2\) gives strict windows
by the [local theorem](ordinary-critical-window.md). Near \(1/2\)
the end regions, compact inner ranks and \(v=r-s>(9/4)\log r\)
are already covered by the same estimates used in the moving-phase
lemma. Only the outer ranks at \(0<v\le(9/4)\log r\) require a
comparison. For an odd integer \(q\) with \(j/r-q/2\to0\), write
\[
    a_q=z-q,\quad t=z^3/q-s,\quad
    \Delta_s=j/s-q/2=\frac{qt}{2s}.
\]
Here \(q=p\) or \(p+2\) in the range just given if
\(r\le r_*+O(1)\) and \(d_*\to\infty\). Indeed \(2j/r\) then
lies between \(p-o(1)\) and \(z+o(1)\).

Let \(M_k\) denote the scaled real action of the central term
minus the first competitor at angle \(\pi\), normalized as before
(7) in the moving-phase lemma. It is important to keep the variance
loss \(D_H\ge0\). The comparison before (7) gives
\[
\begin{split}
 M_k={}& b_s^2-\tfrac14+\Delta_s^2-2B\Delta_s
        +(1+o(1))(\rho b_s^2+D_H)+O(1/r),\\
 b_s^2={}&j^2/s^3,\qquad B=1/(2\sqrt r)+O(1/r),\qquad
 4z^2\rho b_s^2=(1+o(1))\frac{2z}{e^v-1}.
\end{split}                                                       \tag{4}
\]
The errors are uniform over the two endpoint tilts, the intervening
tilts and zero. The factors \(1+o(1)\) can be different for the two
nonnegative terms. Since \(s=R+O(z)\) and \(t=o(z)\), when
\(|t|/\sqrt z\to\infty\) the square \(\Delta_s^2\) dominates
\(O(1/z)+O(|\Delta_s|/z)\) and \(z^2 M_k\to+\infty\).
For \(|t|=O(\sqrt z)\) we have
\[
\begin{aligned}
 4z^2(b_s^2-1/4)&=-3(s-R)+O(1)=-3za_q+3t+O(1),\\
 4z^2\Delta_s^2&=t^2+O(1),&
 8z^2 B\Delta_s&=2t+O(1).
\end{aligned}
\]
Thus
\[
 4z^2 M_k=t^2+t-3za_q
        +(1+o(1))\frac{2z}{e^v-1}
        +(1+o(1))4z^2 D_H+O(1).                                 \tag{5}
\]
All lower bounds away from zero on the right give the strict
window conclusion. In fact \(1/(z^2d)\) dominates every fixed
multiple of \(\log n\) on these sequences, and the two weighted
insertions use the same action comparison. The angle derivative,
circle count and passage from an old zero to both displaced rows
are those of the moving-phase lemma. In the applications below
changing the base row by \(O(j)\) changes \(r\) by \(o(1)\) and
leaves every strict slack intact.

## Passing an earlier half-integer

If \(q=p+2\) and \(z(2-a)\to\infty\), (5) is positive with
diverging margin since \(t^2+t\ge-1/4\). Suppose next that
\(z(2-a)\) is bounded and (2) holds. A possible loss now requires
\(t,\ z^2\rho,\ z^2 D_H\) bounded, by (4)–(5). Hence
\(s-R=O(1)\), \(\Delta_s=O(1/z)\). In this smaller region the
constant in (5) can be retained. We claim
\[
 4z^2 M_k=(t+1/2)^2-4D(T_+)
                  +z^2\rho+4z^2D_H+o(1).                        \tag{6}
\]

Here are details of the precision in (6). Use the
[fourth-order calculation](../../row-cones-and-runner-thresholds/threshold/upper-envelope-next-constant.md),
equations (2)–(6), at \(s\). We check the changes since \(v\)
need not be \(\log z+O(1)\). We have \(a_H=O(z^{-4})\) by (1)
of the moving-phase lemma, and \(\nu(s)/j=O(z^{-4})\). Thus
\(de^s=b_s^2 s(1-1/s+O(z^{-4}))\).
The normalized cubic and quartic cumulants obey \(z A_3\to2\)
and \(z^2 A_4\to4\) by the same differentiation, since \(s/R\to1\).
The fifth-order error is \(O(z^{-3})\), the gamma remainder
\(O(\rho^2)=O(z^{-4})\). The scaled real \(H_j\) increment at
the first secondary period now contributes
\(-2\pi^2D_H+o(z^{-2})\) to its constant. Its remaining
increments are \(O(D_H/\sqrt r+1/j)=o(z^{-2})\), by the estimates
after (4) of the moving-phase lemma. Nothing else in the
stationary value changes at order \(z^{-2}\).
In particular the two terms linear in tilt in the real difference
cancel to \(o(z^{-2})\) as \(zB\to1/2\). With \(P=1+\rho\),
the multiplier \(P\) in \(M_k\) changes a difference of size
\(O(z^{-2})\) by \(o(z^{-2})\). The resulting expression is
\[
 z^2 M_k=z^2(b_s^2-1/4)+z^2\rho/4+z^2D_H
     +(z\Delta_s-z B)^2-\tfrac12-\pi^2/6+o(1).
\]
Here \(z^2(b_s^2-1/4)=-3(s-R)/4+o(1)\),
\(s-R=2T_+-t+o(1)\), and \(z\Delta_s=t/2+o(1)\).
This proves (6), and hence a strict margin under (2).

## First loss at the next half-integer

Take \(q=p\), \(d_*^2=3za\to\infty\). For any fixed \(\eta>0\)
we show that no prefix ending at \(r\le r_*-\eta\) fails under
the hypotheses of (1) or (2). If a first window failed, it would
be an adjacent comparison by the [Pascal reduction](ordinary-new.md).
At its lower row we have \(r\ge R+\log z-O(1)\) by the
[uniform lower envelope](ordinary-resonance.md). Thus all the
preceding comparisons apply, including those around \(p+2\).
Near \(p\) let \(v_0=\log(z/d_*)\), \(w=v-v_0\). Then
\[
     t\ge d_*-\tfrac32+\eta+w,\qquad
     \frac{2z}{e^v-1}\ge 2d_*e^{-w}.
\]
By writing \(t^2+t=(t+1/2)^2-1/4\) and taking the tangent of
the square at \(d_*\), the right side of (5) is at least
\[
       2d_*\{\eta-1+w+(1-o(1))e^{-w}\}-O(1).
\]
For \(A>0\) the minimum of \(w+Ae^{-w}\) is \(1+\log A\).
The bound thus tends to positive infinity, a contradiction.
This argument also works when \(d_*\) diverges more slowly than
\(\log z\) and the phase at the row radius has already crossed
the half-integer.

For the opposite bound take \(r=r_*+\eta+o(1)\), rounding the
row \((r_*+\eta)\exp(r_*+\eta)\) to an integer. Take \(q=p\). Use \(v=v_0\) to choose the coefficient
index as in the nonreal part of the moving-phase lemma, rounding
\((n-se^s)/(j+\nu(s))\) at \(s=r-v_0\). Since
\(\exp(-v_0)=d_*/z\), the derivative in \(s\) of the saddle
equation is comparable to \(nd_*/z\). The actual \(s\) differs
by an exponentially small amount. In particular
\[
 k\sim n/j,\quad \lfloor n/j\rfloor-k\sim n d_* /(zj),\quad
 \sigma^2\sim nz d_*,\quad d\sim z^5/(4nd_*),\quad
 D_H=O(1/(z^3d_*)).
\]
Both scaled distances to the ends diverge. Now
\(t=d_*-3/2-\eta+o(1)\), so (5) at tilt zero gives
\[
             4z^2 M_k=-2\eta d_*+o(d_*).
\]
The phase at the coefficient saddle is
\(\Delta_s\sim d_* /(2z)\gg 1/z\), and \(\rho=O(d_*/z^2)\).
Consequently the secondary derivative difference in the
[crossing proof](ordinary-moving-half.md#the-crossing-on-the-nonreal-side)
is \(-(4\pi+o(1))\Delta_s\). The angle distance from \(\pi\)
of the crossing is of order \(d_*/z^2\), and the secondary
separation on its disk divided by \(d\) is of order
\(d_*^2/(z^3d)\to\infty\). That proof therefore gives
\(\gg_\eta n d_*^2/z^7\) simple nonreal roots.
For \(q=p\), squeezing the two first indices and letting
\(\eta\downarrow0\) proves (1).

## Distribution and exceptional cutoffs

For each fixed tolerance, a violation of (1) requires
\(z\min(a,2-a)\) bounded in terms of the tolerance, since an
unbounded sequence would have a subsequence tending to infinity.
This puts \(j\) within \(O(p)\) of half an odd cube. Summing
over odd \(p\le (2J)^{1/3}+2\) proves the claimed bound.

For \(0\le A<B\le2\), the count of integers with \(a\in[A,B)\)
in the block of odd \(p\) is
\[
   \frac{(p+B)^3-(p+A)^3}{2}+O(1)
      =\tfrac32(B-A)p^2+O(p).
\]
Thus \(a\) tends in law to \(U\), with error \(O(J^{-1/3})\)
on intervals, by comparison with the whole blocks and bounding
the last block by \(O(J^{2/3})\). On compact subintervals of
\(0<a<2\), (1) is uniform and \(r_c-R=az+O(1)\). Substitution
gives (3), first on these intervals, then by discarding arbitrarily
short end intervals. In particular \(N_{\rm nr}/N_{\rm win}\to1\)
in natural density.

The lower envelope gives \(\liminf(W(X_j)-R)/z\ge0\). Along a
sequence with \(a\to a_0>0\) the nonreal construction for \(q=p\)
gives upper limit at most \(a_0\). For \(a\to0\), (1) gives limit 0 when \(za\to\infty\).
On subsequences with \(za\) bounded one can take a further limit
of \(T_p=(2j-p^3)/(6p)=za/2+o(1)\), necessarily nonnegative.
The odd-cube law again gives limit 0. If \(a\to2\) and
the normalized location tended to \(u\in(0,2)\), then at the
first bad row \(2j/W(X_j)=z-u+o(1)\) would stay a fixed distance
from every odd integer. The same holds one row earlier. The local
theorem gives a strict good window there, contradicting the
definition of either index. The full interval of limits follows
from (3) and closedness of the cluster set. Both endpoint limits
with \(a\to2\) are realized by taking fixed negative limits of
\(T_+\) on the two sides of \(D=0\), rounding half the upper
odd cube plus three times that odd integer times the chosen limit.

## Counting exceptions at relative precision

Write \(T_j\) for the parameter formed with the **nearest** odd
integer as in the odd-cube law. Set
\[
 T_c=-\frac23\left(\frac{\pi^2}6+\frac5{16}\right),\qquad
 C=\frac94+\frac{2\pi^2}3,\qquad
 h(x)=\sqrt{x^2+C},\qquad L(x)=\frac{x\exp(x-h(x))}{h(x)-1}.
\]
For \(0<\epsilon<1\) let \(x_\epsilon>0\) solve
\(L(x_\epsilon)=1-\epsilon\). Then
\[
 \#\left\{2\le j\le J:
 \left|\frac{X_j}{r_*e^{r_*}}-1\right|>\epsilon\right\}
 \sim\frac34\left(\frac{x_\epsilon^2}{6}-T_c\right)(2J)^{2/3}.    \tag{7}
\]
In contrast the count with \(N_{\rm nr}/N_{\rm win}>1+\epsilon\)
is \(o(J^{2/3})\).

To prove this, \(L(0)=0,\ L(+\infty)=1\) by rationalizing
\(h(x)-x\). The logarithmic derivative
\(1+1/x-x/(h(x)-1)\) is positive since
\(h(x)>x+1/(x+1)\), using \(C>2\).
If \(T_j\to T>0\) is finite, the nearest odd number is \(p\)
and \(d_*\to x=\sqrt{6T}\), \(r_c-R\to2T\). Thus
\[
 \frac{r_*e^{r_*}}{z^3 e^R}\longrightarrow
                   \frac{\exp(2T-x+3/2)}x .
\]
The odd-cube limit for \(X_j/(z^3 e^R)\) uses
\(w=h(x)-1\), giving ratio \(L(x)\). At \(T=0\) approached
with nearest odd number \(p\), the denominator on this scale
diverges as \(d_*\to0\), while the numerator stays bounded.
For \(T_c<T\le0\) and nearest odd number \(p+2\), the denominator
also diverges, now because \(a\to2\). Thus the limit ratio is
zero throughout \(T_c<T\le0\). For \(T<T_c\) it is 1 by (2),
and the same holds when \(|T_j|\to\infty\) by (1).

Consequently only bounded \(T_j\) can occur in (7) for large \(j\).
Except in arbitrarily small neighborhoods of \(T_c\) and
\(x_\epsilon^2/6\), membership in that set is precisely membership
of \(T_j\) in the interval between them, by taking subsequences.
The interval count in the [odd-cube proof](ordinary-resonance.md)
gives (7) on shrinking these neighborhoods after taking the limit.
The ratio of the two first indices tends to 1 in every case above,
using the odd-cube law directly where the ratio to the prediction
tends to zero. Only an arbitrarily short interval about \(T_c\)
is left for its exceptions. \(\square\)
