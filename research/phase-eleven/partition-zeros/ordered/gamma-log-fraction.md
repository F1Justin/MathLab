# The birth of a positive fraction at finite cutoff

Use the [fold test](gamma-log-window.md) and the
[cell comparison](gamma-log-bands.md). At a limiting boundary
\(B=h(\beta)>0\), work in the chart where the additional simple
upper root is \(w_1\). Write
\[
 g=g_j(q)=j\log(|w_1|/x_c),\qquad
 v=\log(u/u_c),
\]
using \(q=j/\rho\) for the cell variable and \(u\) for the
positive marking coordinate. The shape varies, and \(g<0\)
means preemption.

**Theorem.** Along every sequence converging to such a boundary
with \(j\to\infty,\ g<0\), the only real-mark switches of the
principal minimum with the competing pair occur at
\[
                 v_-\sim -g^2/2,\qquad v_+\sim -6g .
\]
The limiting nonreal fraction of the actual rows at that cutoff is
\[
                       F_j(\kappa)\sim \frac{\sqrt{-12g}}{\pi}.     \tag{1}
\]
There is no restriction on the speed at which \(g\to0\).
In particular the displacement here is from the **actual**
finite-cutoff contact. The [earlier square-root law](phase-mass.md)
uses the distance from the limiting Lambert boundary.

For a fixed sufficiently large \(j\), at a contact in these
charts approached from \(g<0\), let \(b_j>0\) denote the
coefficient of \(\sqrt v\) in \(j\arg w_+(v)\) for the principal
upper branch to the right of its fold. Let \(d_j\) denote the
right derivative at \(v=0\) of the scaled log-radius difference
of competitor minus principal. Then
\[
          F_j(\kappa)\sim\frac{b_j}{\pi\sqrt{d_j}}\sqrt{-g}.       \tag{2}
\]
Here \(b_j,d_j\) are evaluated at the contact. At simple cell
crossings the fraction therefore has a square-root onset in the
shape coordinate as well.

**Proof.** The local expansions in the
[one-sided comparison](gamma-log-window.md#why-the-fold-alone-decides)
apply to the current parameters on both sides of the contact.
Denote their current coefficients by \(b,d\). The scaled
log-radius difference is
\[
 \begin{cases}
  g+b\sqrt{-v}+O(|v|),&v<0,\\
  g+dv+O(v^2),&v>0 .
 \end{cases}
\]
The first square-root coefficient equals the angular coefficient
on the other side by analytic continuation. These estimates hold
with convergent local expansions of uniform radius,
\(b\to\sqrt2,\ d\to1/6\) as \(j\to\infty\) towards the limiting
boundary. Strict one-sided derivative signs give exactly two
switches at \(v_-=-g^2/b^2+O(|g|^3)\) and
\(v_+=-g/d+O(g^2)\). The compact and exterior exclusions of
the fold test give strict principal dominance elsewhere.

On the segment after the second switch the upper principal angle
is strictly increasing to \(\pi/j\). Near the fold this follows
from the square-root expansion, on compact intervals away from
it from the strict Lambert angular derivative and convergence
in the principal chart, and in the exterior from the tail
comparison. Before the first switch the unique principal minimum
is real. On the intervening interval the competing simple pair
has bounded derivative of its **scaled** argument by compact
analytic inversion in its chart. Its total scaled variation is
therefore \(O(|g|)\), including when the derivative changes sign.
More precisely use the current derivative
\(e=\partial_v(j\arg w_1(v))|_{v=0}\) of the upper competitor,
and write \(r=-g>0\). Its total scaled variation on the switch
interval is \(|e|r/d+O(r^2)\), since the derivative is
\(e+O(|v|)\) there and taking absolute values is Lipschitz.
The principal angle has only odd powers of \(\sqrt v\) by
reflection of the two sheets. The
[actual angle formula](gamma-physical.md) now gives
\[
 \pi F_j(\kappa)
   =j\arg w_+(v_+)-|e|r/d+O(r^2)
   =b\sqrt{r/d}-|e|r/d+O(r^{3/2}).
\]
The coefficients in this sharper expression refer to the current
shape. At a fixed simple crossing they can be replaced with
their contact values because the shape displacement is \(O(r)\).
In the limit \(|e|\to\tfrac12\cot(\nu/2)\) by (4) of the
fold test, with \(\nu-\sin\nu=\beta\), since the logarithmic
derivative of the simple inverse is \(z_*/(1-z_*)\).
At fixed sufficiently large \(j\) the same strict comparisons
away from the fold persist locally in the shape and \(b,d\)
are continuous there. This proves both assertions. \(\square\)
