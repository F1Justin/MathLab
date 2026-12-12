# Counting the real intervals and locating the first nonreal shape

Use the Gamma diagonal with row index tending to infinity at
each fixed integer \(j\) and fixed shape. In the log shape
\(\rho=\log(1+\kappa)>0\) let
\[
 \mathcal R_j=\{\rho:F_j(e^\rho-1)=0\},\qquad
 \rho_*(j)=\inf\{\rho>0:\rho\notin\mathcal R_j\}.
\]
Write
\[
 J=\sqrt j,\quad \epsilon=1/J,\quad q=j/\rho,\quad
 c=\rho/J,\quad B=2\pi^2/c^2,\quad \psi=2\pi(q-\lfloor q\rfloor).
\]
The [finite-cutoff fold test](gamma-log-window.md) identifies
\(\mathcal R_j\) throughout each range \(0<\rho\le C J\), for
large \(j\), with the region of eventual full strict windows.
It includes the boundary. The complementary open intervals
have a positive limiting fraction of nonreal roots. No order
of growth for a common row floor as \(j\) varies is asserted.

## Results

**Theorem 1.** Fix \(C>\pi\). The number of connected components
of either region on \(0<\rho\le C J\) is
\[
                  (1/\pi-1/C)\sqrt j+O_C(1).                       \tag{1}
\]
In particular, on the entire shape axis the lower limit of each
component count divided by \(\sqrt j\) is at least \(1/\pi\).
The same lower bound holds for the region of eventual strict
windows and its complement. Moreover for every sufficiently large
\(j\), in **each** row \(n\ge N(j,C)\) the real-rooted region
and its complement each have at least
\((1/\pi-1/C)\sqrt j-O_C(1)\) components within this log-shape
range. This lower bound applies also to the strict window starting
at that row and its complement. Each full unit interval
\(m\le q\le m+1\) in the displayed range has at most one open
nonreal interval. For every cell lying entirely within a fixed compact range
of \(c\) in \((\pi,\infty)\) there is exactly one. At its two endpoints,
with \(B_m=2\pi^2 m^2/j,\ \cos\nu_m=1-B_m,\ 0<\nu_m<\pi\),
\[
        q=m+\frac{\nu_m-\sin\nu_m}{2\pi}+O_C(J^{-1}),\qquad
        q=m+1-\frac{\nu_m-\sin\nu_m}{2\pi}+O_C(J^{-1}).             \tag{2}
\]
The constants in (2) may also depend on the separation from \(\pi\).
Both endpoints are genuine contacts of the positive double root
with a further simple conjugate pair. Thus for each sufficiently
large cutoff there are shapes where the
[exponent-one transition](gamma-endpoint-contact.md) occurs.

**Theorem 2.** Put
\[
        A_*=\frac{7\pi^2}{12}+\frac43,\qquad M=J/\pi .
\]
For all large \(j\) the first nonreal interval as \(\rho\)
increases lies in the cell \(m_j\le q\le m_j+1\) with
\[
               m_j\in\{\lfloor M\rfloor,\lceil M\rceil\}.
\]
For \(m=\lceil M\rceil\) the cell is nonreal somewhere if
\(j>\pi^2m^2-A_*+K_0/m\), and wholly real if
\(j<\pi^2m^2-A_*-K_0/m\), with an absolute constant \(K_0\).
In the intervening band one can use the exact one-variable
minimum in the proof. Uniformly, with \(y_+=\max(y,0)\),
\[
 \begin{split}
 \frac j{\rho_*(j)}
   &=m_j+\tfrac12+
       \sqrt{\frac{8(M-m_j)_+}{\pi J}}+O(J^{-1}),\\
 \rho_*(j)
   &=\pi J+\pi^2(M-m_j-\tfrac12)
         -\pi^2\sqrt{\frac{8(M-m_j)_+}{\pi J}}+O(J^{-1}).          \tag{3}
 \end{split}
\]
The upper cell occurs on a sparse but infinite set with
\[
  \#\{j\le N:m_j=\lceil\sqrt j/\pi\rceil\}
               \sim \frac{A_*}{\pi}\sqrt N .                       \tag{4}
\]
One may ignore finitely many initial cutoffs in this count.
Over integer cutoffs, \(\rho_*(j)-\pi\sqrt j\) has limiting
uniform distribution on \([-\pi^2/2,\pi^2/2]\). The exceptional
upper cells tend to the left endpoint \(-\pi^2/2\), a displacement
of \(-\pi^2+o(1)\) from the prediction using the lower cell.
On the exceptional subsequence there is a different second-order
law. With \(U\) uniform on \([0,A_*]\),
\[
 J(\rho_*(j)-\pi J+\pi^2/2)
 \ \Longrightarrow\
 \pi\left(\frac{(\sqrt{A_*-U}-2)^2}{2}-1-\frac{\pi^2}{24}\right)
\]
under uniform counting on that subsequence through \(N\).
These are row-limit boundaries. The location of the first
nonreal root in a particular finite row is a different question.

## The analytic comparison in a cell

All estimates below that use the two competing charts are on
compact positive ranges of \(c\) near the limiting boundary.
Thus \(B\) is bounded away from zero. Let
\(\beta=\min(\psi,2\pi-\psi)\) and
\(h(\beta)=1-\cos\nu\) with \(\nu-\sin\nu=\beta\) on
\(0\le\nu\le\pi\). At \(B=h(\beta)\) only the charts \(k=\pm1\)
can compete with the principal chart \(k=0\) at the fold, by
the [compact comparison](gamma-log-window.md#compact-marks-and-the-only-possible-tie).
Use \(w=\rho+L+\delta z,\ \delta=c\epsilon,\ L=2\pi i k\).
In the chart \(k=1\) let \(w_1\) denote the simple root at the
actual fold continued from the limiting competitor. Put
\[
    g_j(q)=j\log(|w_1|/x_c),\qquad
    g(B,\psi)=B+\Re z-1,\qquad ze^{-z}=e^{B-1+i\psi}.               \tag{5}
\]
Select the germ \(z=e^{i\nu}\) at \(\psi=\beta\), its conjugate
at \(\psi=2\pi-\beta\). At \(\pi\) these are the same germ
through \(-1\). Throughout sufficiently small neighborhoods of
the limiting boundary, the exact test is \(g_j\ge0\) for real
and \(g_j<0\) for nonreal, by the root exclusions at the fold.
Uniformity follows by subsequences, including along the boundary.

Here is a second-order expansion of this comparison. Set
\[
 \ell=L/c,\qquad H(z)=-\ell z+\ell^3/3,\qquad
 R(z)=-z^2/2+\ell^2z-\ell^4/4 .
\]
For either \(k=0,1\) the scaled complex log radius is
\[
 j\log(w/\rho)=Lq+z-\ell^2/2+
                    \epsilon H(z)+\epsilon^2 R(z)+O(\epsilon^3).
                                                                    \tag{6}
\]
Use \(Y(w)=w^j V(w)/j!\) and the coordinate \(u\) of the fold
test. Put \(\tilde u=u+Y(\rho)/(e^\rho\delta)\). In (3) of
that test the analytic inverse relation becomes, modulo \(2\pi i\),
\[
 \begin{aligned}
 \log\tilde u+Lq-\ell^2/2
   =\log z-z
       &+\epsilon(cz/2-H(z))\\
       &+\epsilon^2(c^2z^2/24-R(z)-L)+O(\epsilon^3).
 \end{aligned}                                                      \tag{7}
\]
Indeed \(\log(V(w)/V(\rho))=\epsilon^2 L+O(\epsilon^3)\),
since \(V'/V=1/j+O(j^{-3/2})\) on these bounded charts by
the defining series. The other Taylor series is
\(\log((e^s-1)/s)=s/2+s^2/24+O(s^3)\).

The expansions and their errors hold with every fixed number
of derivatives in the fast coordinate \(\tau=q-m\) on closed
subcharts. To see this, complexify \(\tau\) in a fixed small
disk, so \(c=J/(m+\tau)\) varies holomorphically and
\(e^{Lq}=e^{L\tau}\). All Taylor bounds remain uniform there,
and (7) uses the corresponding local log branch. The principal
critical point and the competing simple inverse persist by
analytic inversion, with the same orders of error on smaller
disks by Cauchy's formula. For real parts one uses the sum of
each analytic germ and its reflection divided by two.

In the principal chart the critical point of (7) and its value
give
\[
 \begin{aligned}
 z_c&=1+c\epsilon/2+(1+c^2/3)\epsilon^2+O(\epsilon^3),\\
 \log\tilde u_c&=-1+c\epsilon/2+(1/2+c^2/6)\epsilon^2+O(\epsilon^3),\\
 j\log(x_c/\rho)&=1+c\epsilon/2+(1/2+c^2/3)\epsilon^2+O(\epsilon^3).
 \end{aligned}                                                      \tag{8}
\]
In the simple chart the first correction to \(z\) in (5) is
\(cz/2+zH(z)/(1-z)\), so
\[
 g_j=g(B,\psi)+\epsilon g_1(B,\psi)+O(\epsilon^2),\qquad
 g_1=\Re\left(\frac{c(z-1)}2+\frac{H(z)}{1-z}\right).             \tag{9}
\]

## Simple crossings and the double limiting minimum

At a boundary point \(z=e^{i\nu}\) with \(0<\nu<\pi\),
\[
 g_B=1/2,\qquad g_\psi=-\tfrac12\cot(\nu/2).
\]
The opposite crossing has the reversed phase derivative. These
formulas follow from \(z_B=z/(1-z),\ z_\psi=i z_B\).
At \((B,\psi)=(2,\pi)\) the phase derivative is zero and
\[
       g_B=1/2,\quad g_{\psi\psi}=1/8,\quad
       g_{BB}=-1/8,\quad g_{B\psi}=0 .                               \tag{10}
\]
Thus away from the degenerate point the two simple crossings
persist exactly once per cell, giving (2), since \(B=B_m+O_C(\epsilon)\)
on each cell. Near the degenerate point the exact function in
\(\tau\) is strictly convex on a fixed neighborhood of \(1/2\)
by (10) and the derivative bounds. Here \(B'=O(\epsilon)\)
and \(B''=O(\epsilon^2)\) in that coordinate. The gap is positive
at both ends of this neighborhood when \(B_m\) is sufficiently
close to 2. Its unique interior minimum decides whether an open
negative interval occurs, with equality giving a real cell
having an isolated contact. No other crossings can occur.
Indeed a putative sequence outside these neighborhoods has a
limiting strict phase, and the fold test fixes the sign in a
neighborhood of that limit. For \(c\to0\) only the real phase
occurs. At the integer endpoints the phase is zero and the
comparison always favors the principal root for large \(j\).

For \(B_m\) close to 2 the minimum is
\((B_m-2)/2+O((B_m-2)^2+\epsilon)\): one can minimize
\(g(B_m,2\pi\tau)\) at \(1/2\) by symmetry and use the uniform
\(O(\epsilon)\) perturbation. Consequently every full cell
with \(J/C\le m<M-K_1\) contains a unique open nonreal interval
and no cell with \(m>M+K_1\) contains one, for a sufficiently
large constant \(K_1\). This gives (1), allowing one partial
cell at \(J/C\) and at most a bounded number around \(M\).
For the partial cell apply the argument to the full cell
with cutoff \(C+1\), then intersect with the stated range.
The real points between consecutive open intervals also separate
them on the full line. Letting \(C\to\infty\) after taking the
lower limit gives the global lower bounds.

For the finite-row assertion take one negative-gap point in
each of the full cells counted above and the integer endpoints
of these cells. For fixed \(j,C\) there are only finitely many
such points. At their common row floor all integer endpoints
have strict windows and all the selected interior points have
nonreal roots, with the same assertions in every larger row.
The alternating samples prove the lower bounds.
[Fang, Theorem 4.2](https://hexagonmath.org/pdf/2612.00306v1#page=5)
previously gave disconnectedness at fixed \(j\ge6\). Counting
local collisions alone need not count components of a whole-row
region.

## Resolving the first cell to order \(1/j\)

Now \(m-M\) is bounded and \(d=m+1/2-M\). Put
\(x=q-m-1/2\). Near zero
\[
 \begin{split}
 g_j={}&2\pi(m-M)\epsilon+\frac{\pi^2 x^2}{4}
             +\frac{5\pi}6\epsilon x
           -\left(\frac{7\pi^2}{12}+\frac{23}{36}\right)\epsilon^2\\
       &\hspace{12mm}+O(x^4+\epsilon x^2+\epsilon^2|x|+\epsilon^3).
 \end{split}                                                       \tag{11}
\]
To check the constant, at \(c=\pi,\ \psi=\pi\) the limiting
simple root is \(-1\), \(H(-1)=-2i/3,\ R(-1)=-1/2\).
Writing the perturbed solution as \(-1+z_1\epsilon+z_2\epsilon^2+\cdots\)
in (7) gives
\[
 z_1=-\pi/2+i/3,\qquad \Re z_2=-\pi^2/4-11/36 .
\]
The real part of (6) minus (8) therefore has second coefficient
\(-7\pi^2/12-23/36\). In (9) at this point,
\(g_1=-\pi,\ (g_1)_B=0,\ (g_1)_\psi=-7/12\).
Use \(B-2=4\pi(d+x)\epsilon+2\pi^2(d+x)^2\epsilon^2\)
and \(\psi-\pi=2\pi x\). The quadratic term in \(B-2\)
in (10) cancels the second-order term of \((B-2)/2\).
The absence of a cubic term in \(x\) at order zero follows
from conjugation. This proves (11). The
[rational interpolation check](check_gamma_log_window.py)
independently substitutes \(x=y\epsilon\), keeping \(d,y\) free.

The expansion is a Taylor expansion with derivative bounds as
above. The unique minimum has
\[
 x=-\frac5{3\pi}\epsilon+O(\epsilon^2),\qquad
 \min g_j=2\pi(m-M)\epsilon-A_*\epsilon^2+O(\epsilon^3).            \tag{12}
\]
Thus the cell \(\lfloor M\rfloor\) contains nonreal shapes,
and among larger indices only \(\lceil M\rceil\) can do so.
For the latter, multiply (12) by \(j\). When \(m-M=O(1/J)\)
the result is \(\pi^2m^2-j-A_*+O(1/J)\); otherwise the
positive term dominates for \(J(m-M)\to\infty\).
More explicitly, outside a fixed large bound on \(J(m-M)\)
both expressions have positive sign, and within it the
error is bounded by a constant times \(1/J\).
This proves the two-sided decision. Inside its narrow uncertainty
band the exact minimum of (5) for the continued finite-\(j\)
root, over the fixed convex neighborhood of \(1/2\), decides
by strict negativity.

The first nonreal interval is reached at the larger \(q\)
endpoint of the last cell with negative minimum. By (11) both
endpoints have \(x=O(\sqrt\epsilon)\). At the larger endpoint
\(x\ge-O(\epsilon)\), and
\(x^2=8(M-m)\epsilon/\pi+O(\epsilon |x|+\epsilon^2)\).
If \(M<m\) this forces \(x=O(\epsilon)\). Otherwise taking
square roots gives the claimed \(O(\epsilon)\) error, using
the sum of the two nonnegative square roots in the denominator
when \(|x|>\epsilon\). Expanding \(j/q\) proves (3).

## Integer cutoffs

For a fixed sufficiently large integer \(m\), the cutoffs using
the upper cell are the integers of
\[
                    \pi^2m^2-A_*<j<\pi^2m^2
\]
up to a possible error within \(K_0/m\) of the lower endpoint.
They automatically have \(m=\lceil M\rceil\).
Since \(7<A_*<8\), with \(T_m=\lfloor\pi^2m^2\rfloor\)
the seven consecutive cutoffs \(T_m-6,\ldots,T_m\) always
occur for large \(m\). The only possible addition is \(T_m-7\):
it occurs if \(\{\pi^2m^2\}<A_*-7-K_0/m\) and is absent if the
fractional part exceeds \(A_*-7+K_0/m\). Thus blocks of eight
have natural density \(A_*-7\) among the indices \(m\). By [Weyl's equidistribution theorem](https://doi.org/10.1007/BF01475864) the fractional parts of \(\pi^2m^2\)
are uniformly distributed since \(\pi^2\) is irrational. The
average number of integers in the indicated interval is therefore
\(A_*\), by integrating the count over a uniform translate.
The shrinking endpoint errors affect only \(o(\sqrt N)\)
cutoffs, by first bounding their width by an arbitrary fixed
positive number. A final partial interval contributes \(O(1)\).
This gives (4).

Finally \(\{\sqrt j/\pi\}\) is uniformly distributed modulo one.
For a fixed subinterval of the unit interval count integers in
the corresponding translated intervals after squaring and
multiplying by \(\pi^2\). There are \(O(\sqrt N)\) rounding
and end-block errors through \(N\), and the sum of the lengths
is the interval length times \(N+O(\sqrt N)\).
Off the sparse exceptional set use (3) with the lower cell.
On that set \(m_j-M=O(1/J)\). To see its second-order law,
put \(\Delta=\pi^2m_j^2-j\). Writing \(j=T_m-r\), one has
\(\Delta=\{\pi^2m^2\}+r,\ 0\le r\le7\).
The interval-counting argument for (4), applied to every subinterval of \([0,A_*]\), shows
that \(\Delta\) converges in distribution there to \(U\).
At the first boundary \(x=O(1/J)\). With \(y=Jx\), (11) gives
\[
      \tfrac{\pi^2}4(y+5/(3\pi))^2=A_*-\Delta+O(J^{-1}).
\]
The minimum location in (12) selects the larger root up to
\(O(J^{-1/2})\), also when the right side is small. Using
\(m_j=M+\Delta/(2\pi J)+O(J^{-3})\) and expanding \(j/q\) gives
\[
 J(\rho_*(j)-\pi J+\pi^2/2)
 =\pi^3/4+5\pi/3-\pi\Delta/2-2\pi\sqrt{(A_*-\Delta)_+}
       +O(J^{-1/2}).
\]
Completion of the square proves the asserted law. \(\square\)
