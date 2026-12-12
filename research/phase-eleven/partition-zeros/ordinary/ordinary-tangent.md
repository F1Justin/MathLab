# The switch between the two odd cubes

At ordinary weight one let \(X_j\) denote either the
[first failed strict window or the first nonreal row](ordinary-first-window.md).
Use the [typical prediction](ordinary-typical.md)
\[
 z=(2j)^{1/3},\quad R=z^2,\quad p<z<p+2\quad(p\ {\rm odd}),\quad
 d_*=\sqrt{3z(z-p)},\qquad
 r_*=\frac{z^3}{p}-d_*+\frac32+\log(z/d_*).
\]
For an odd integer \(q\) write
\[
 T_q=\frac{2j-q^3}{6q},\quad T_+=T_{p+2},\quad
 D(T)=D_0+\frac32T,\quad D_0=\frac{\pi^2}{6}+\frac5{16},
 \quad T_c=-\frac23D_0 .
\]
Near \(T_c\) the earlier opportunity for a failure, at \(q=p+2\),
depends on a balance between factorial curvature and the variance
of the excess over the block threshold. If this opportunity passes,
the next one is at \(q=p\), about \(2z\) later in the Lambert
coordinate.

**Theorem 1.** Suppose \(T_+\to T_c\) as \(j\to\infty\). Put
\[
 D=D(T_+),\qquad A_z=1+4/z,\qquad
 D_c(z)=\sqrt{2A_z/z},\qquad \lambda=\sqrt z\,D .
\]
There is an absolute \(K>0\) such that the following hold for both
choices of \(X_j\).

If \(D<D_c(z)-K/z^2\), then \(W(X_j)=r_*+o(1)\).

If \(D>D_c(z)+K/z^2\), put
\(y_-=(\lambda+\sqrt{\lambda^2-2A_z})^{-1}\). Then
\[
 W(X_j)=R+2T_++\tfrac12+\tfrac32\log z+\log y_-+o(1).             \tag{1}
\]

If \(|D-D_c(z)|\le K/z^2\), the possibilities are
\[
 \begin{aligned}
 W(X_j)&=\frac{z^3}{p+2}+\frac12+\frac32\log z
                  -\frac12\log(2A_z)+O(z^{-3/4}),\\
 \text{or}\quad W(X_j)&=r_*+o(1).
 \end{aligned}
\]
Within this band the choice is left open for each \(j\) and
each index.

In particular \(z(D-\sqrt{2/z})\) bounded away from zero on
either side suffices to select the corresponding branch. In (1)
one can replace \(A_z\) by 1 inside the square root with an
\(o(1)\) change in the answer.

**Theorem 2.** For fixed \(0<\epsilon<1\), take
\[
 h(x)=\sqrt{x^2+9/4+2\pi^2/3},\qquad
 L(x)=\frac{x\exp(x-h(x))}{h(x)-1},\qquad
 L(x_\epsilon)=1-\epsilon,\qquad T_\epsilon=x_\epsilon^2/6 .
\]
The solution \(x_\epsilon>0\) is unique. For either index,
\[
 \#\left\{2\le j\le J:
    \left|\frac{X_j}{r_*e^{r_*}}-1\right|>\epsilon\right\}
 =\frac34(T_\epsilon-T_c)(2J)^{2/3}
       -\frac43\sqrt J+O_\epsilon(J^{1/3}).                       \tag{2}
\]
For every fixed \(\epsilon>0\),
\[
 \#\{2\le j\le J:N_{\rm nr}(j)>(1+\epsilon)N_{\rm win}(j)\}
             =O_\epsilon(J^{1/6}).                               \tag{3}
\]
As in the typical law, any undefined comparisons among the
finitely many initial indices may be omitted.

## The two losses at the coefficient saddle

We sharpen (6) of the [typical law](ordinary-typical.md). Use
the coefficient saddle and Fourier actions of the
[moving-phase lemma](ordinary-moving-half.md). In the range
\[
 R+\log z-O(1)\le r=W(n)\le R+2z+O(\log z)
\]
the only ranks requiring a new estimate are the outer ranks
with \(0<v=r-s\le(9/4)\log r\) and \(j/r-q/2\to0\) for an odd
\(q\). We work here with bounded \(T=T_q\) and put
\[
 E=e^v,\quad t=z^3/q-s,\quad
 \Delta_s=j/s-q/2=\frac{qt}{2s},\quad b_s^2=j^2/s^3.
\]
Writing \(J_s=j+\nu(s)\) for the mean marked size, recall
\[
 \begin{aligned}
 se^s+kJ_s&=n,& \sigma^2&=s(1+s)e^s+kV(s),&
 d&=J_s^2/\sigma^2,\\
 \rho&=\psi'(k+1)/d,&D_H&=dkV(s)/s^2,&
 B&=de^s/J_s .
 \end{aligned}
\]
Here \(\nu,V\) result from applying \(s\partial_s\) once and
twice to \(\log H_j(s)\), where
\(H_j(s)=\sum_{m\ge0}j!s^m/(j+m)!\), and \(\psi'\) is the
trigamma function. For \(\ell=\pm1\), \(p_\ell=2\pi\ell\), define
\[
 M_k=\frac{1+\rho}{2\pi^2}
 \Re\{S_0(\gamma+\mathrm i\pi)
              -S_\ell(\gamma+\mathrm i p_\ell\Delta_s)\},
 \qquad G_k=4z^2M_k .
\]
We allow zero tilt, both endpoint tilts of the moving-phase
lemma and all intermediate tilts. Equations (4)–(5) of the
typical law show that an upper bound on \(G_k\) forces
\[
                 |t|+z^2\rho+z^2D_H=O(1).                        \tag{4}
\]
Indeed \(|t|/\sqrt z\to\infty\) gives a dominant
positive square. For \(|t|=O(\sqrt z)\) the term \(3z(z-q)\)
is bounded, and the remaining two losses have positive coefficients.
Thus we can assume (4) whenever testing for a possible loss.

We claim the uniform expansion
\[
 G_k=(t+1/2)^2-4D(T)+z^2\rho+4z^2D_H+O(z^{-2}).                 \tag{5}
\]
First \(q=z+O(z^{-1})\) and
\[
 s-R=2T-t+O(z^{-2}),\qquad
 \Delta_s=t/(2z)+O(z^{-3}).
\]
For the first identity use \(z^3/q= q^2+6T\) and
\(T=z(z-q)/2+(z-q)^3/(6q)\). Also
\[
 a_H=\frac{kV(s)}{s(1+s)e^s}=O(z^{-4}),\quad
 de^s=b_s^2s(1-1/s+O(z^{-4})),\quad B=1/(2z)+O(z^{-3}).
\]
Indeed \(D_H=(J_s/s)^2a_H/(1+a_H)\) and \(\nu(s)/j=O(z^{-4})\).

Use the scaled joint variables \(Z,u\) of the
[fourth-order calculation](../../row-cones-and-runner-thresholds/threshold/upper-envelope-next-constant.md),
with \(Z\) equal to \(J_s\) times the logarithmic angular
displacement and \(u\) equal to \(d\) times the index offset.
On fixed complex disks its centered action at period zero is
\[
 Q_0(Z,u)=f(Z)+uZ-\rho u^2/2+O(z^{-4}),\qquad
 f(Z)=Z^2/2+\sum_{m=3}^5 A_m Z^m/m!,
\]
where all \(A_m\) are real and
\[
 A_3=2/z+O(z^{-3}),\quad A_4=4/z^2+O(z^{-4}),\quad
 A_5=O(z^{-3}).
\]
In fact the \(m\)-th logarithmic derivative of the Bell term at
\(s\) is \(e^s(s^m+O_m(s^{m-1}))\). The marked term adds
\(O_m(k s/j)=O_m(a_H s(1+s)e^s)\). Division by
\(J_s^{m-2}\sigma^2\) gives the stated estimates, with a sixth
derivative bound \(O(z^{-4})\) throughout the disk since
\(s/J_s=O(1/z)\). The nonlinear increments from the index offset
cost \(O((s/j)J_s^{-2})\) and the log-gamma remainder is
\(O(\rho^2)\). The analytic Gaussian logarithms and the centering
change cost \(O(rd)\), exponentially small as in the moving-phase
lemma. All disk estimates allow differentiation on smaller disks.

Add \(u\zeta\). At \(\rho=0\) the displayed polynomial without
the error has stationary point
\[
 Z_0=-\zeta,\qquad u_0=-f'(-\zeta)
       =\zeta-A_3\zeta^2/2+O(z^{-2}).
\]
The Hessian has uniformly bounded inverse. Restoring the factorial
term gives \(S_0(\zeta)=f(-\zeta)-\rho u_0^2/2+O(z^{-4})\),
since the second-order cost is \(O(\rho^2)\).
At \(\zeta=\gamma+\mathrm i\pi\) we have \(\gamma=O(z^{-1})\)
by (5) of the moving-phase lemma. Both \(\Re\zeta^3\) and
\(\Re\zeta^5\) are \(O(z^{-1})\). In particular
\(\Re(u_0^2-\zeta^2)=O(z^{-2})\), so
\[
 \Re S_0(\zeta)=\frac{\gamma^2-\pi^2}{2}
       +\frac{A_3\gamma\pi^2}{2}+\frac{A_4\pi^4}{24}
       +\frac{\rho\pi^2}{2}+O(z^{-4}).                            \tag{6}
\]

At either first period set \(D_\ell=Q_\ell(0,0)\) and
\(C_\ell=\mathrm i p_\ell-p_\ell^2/2\). The corresponding expansion is
\[
 \begin{aligned}
 \Re D_\ell&=-2\pi^2(b_s^2+D_H)
              +(\pi^2/2+\pi^4/2)/z^2+O(z^{-4}),\\
 Q_\ell-Q_0-D_\ell
    &=B C_\ell Z+O\big(z^{-3}(|Z|+|u|)+z^{-2}|Z|^2\big).
 \end{aligned}                                                     \tag{7}
\]
The real Bell increment divided by \(e^s\) is
\(-p_\ell^2/(2s)+p_\ell^4/(8s^2)+O(s^{-3})\). For the marked
term the variance expansion gives \(-p_\ell^2 D_H/2+O(D_H/s^2)\)
after scaling, since the fourth logarithmic derivative of
\(\log H_j\) is \(O(V(s))\). For the second line, the error in
the Bell linear coefficient is \(O(B/s)\) and the second
derivative in \(Z\) costs \(O(de^s s/J_s^2)\). The marked
increments cost \(O((D_H/z)|Z|+|u|/j)\) by (4) and its proof
in the moving-phase lemma.

Now \(\zeta=\gamma+\mathrm i p_\ell\Delta_s=O(z^{-1})\).
The quadratic part \(Z^2/2+u(Z+\zeta)+B C_\ell Z\) has
stationary point \((-\zeta,\zeta-B C_\ell)\). On a disk of
radius a fixed large multiple of \(z^{-1}\) around zero, the
remaining nonconstant terms cost \(O(z^{-4})\) and their first
derivatives cost \(O(z^{-3})\). Hence
\[
 S_\ell(\zeta)=D_\ell+\zeta^2/2-B C_\ell\zeta+O(z^{-4}).
\]
The terms linear in \(\gamma\) in the real difference cancel
to \(O(z^{-4})\), since \(A_3-4B=O(z^{-3})\). Multiplication by
\(1+\rho\) also changes the difference by \(O(z^{-4})\). This gives
\[
 M_k=b_s^2-\tfrac14+\rho/4+D_H+(\Delta_s-B)^2
                  -(\tfrac12+\pi^2/6)/z^2+O(z^{-4}).
\]
Using \(4z^2(b_s^2-1/4)=-3(s-R)+O(z^{-2})\) proves (5).

## The tangency and the sign test

The first two nonconstant terms of \(H_j\) yield
\[
 V(s)=\frac{s}{j}\left(1+2s/j+O((s/j)^2+1/j)\right)
     =\frac{s}{j}\left(1+4/z+O(z^{-2})\right).
\]
Indeed the coefficient of \(s^2\) in \(\log H_j(s)\) is
\(1/((j+1)(j+2))-1/(2(j+1)^2)\), and the tail after two
logarithmic derivatives is \(O((s/j)^3)\).
Since \(n-se^s=e^s(r(E-1)+v)\), the definitions give
\[
 \begin{aligned}
 \rho&=\frac{s(1+s)(1+a_H)}{J_s(r(E-1)+v)}(1+O(1/k)),\\
 D_H&=\frac{J_s V(s)(r(E-1)+v)}{s^3(1+s)(1+a_H)} .
 \end{aligned}
\]
Here \(r=s+O(\log z)\) and \(v/(E-1)\le1\). Thus (4) forces
\(z\ll E\ll z^2\), and
\[
 z^2\rho=\frac{2z}{E-1}\left(1+O(\log z/z^2)\right),\qquad
 4z^2D_H=\frac{4(E-1)}{z^2}
                  \left(A_z+O(\log z/z^2)\right).                \tag{8}
\]
Set \(y=E/z^{3/2}\) and \(g_z(y)=A_z y+1/(2y)\). We obtain
\[
 G_k=(t+1/2)^2-4D(T)+\frac4{\sqrt z}g_z(y)
       +\begin{cases}
          O(z^{-2})&\text{if } y\asymp1,\\
          O(z^{-1})&\text{throughout (4)} .
        \end{cases}                                               \tag{9}
\]
For example, replacing \(E-1\) by \(E\) in the reciprocal
costs \(O(z/E^2)\), which is \(O(z^{-2})\) for \(y\asymp1\).
The minimum of \(g_z\) is \(\sqrt{2A_z}\), attained at
\(y_0=(2A_z)^{-1/2}\). In fact
\[
 g_z(y)-g_z(y_0)=A_z(y-y_0)^2/y .
\]

We specify how a small sign in (9) yields a row statement.
For the real side \(G_k\gg z^{-2}\) suffices at all relevant
ranks and tilts. The derivative of the real action of a first
competitor minus the primary with respect to angle is
\(\pi+o(1)\) near \(\pi\). Elsewhere on the upper semicircle
the gap is fixed, as it is for the other periods. The loss in
the unscaled logarithm is at least a constant times \(z^{-4}/d\),
which dominates every fixed multiple of \(\log n\). Thus the
[two row insertions](ordinary-critical-window.md#locating-the-two-new-roots)
and the circle counts apply also at the old zero. The omitted
end regions, inner ranks and \(v>(9/4)\log r\) are covered by the
same estimates as in the moving-phase lemma. Shifts by \(O(j)\)
rows change \(r\) by \(O(j/n)\), harmless in the strict estimates
below. At a first failed prefix it suffices to test the adjacent
pair at the top, by the [Pascal reduction](ordinary-new.md).
The [uniform lower envelope](ordinary-resonance.md) puts its
lower row at \(r\ge R+\log z-O(1)\).

For the nonreal side choose \(r\) and \(E\) with \(z\ll E\ll z^2\)
and \(s=r-\log E=R+O(1)\). Round \(r e^r\) and then
\((n-se^s)/J_s\) to integers \(n,k\). Near the proposed \(s\)
the saddle equation has derivative \(\sigma^2/s\asymp n/E\),
so the changes in \(r,s\) are exponentially small. Indeed
\[
 k\sim n/j,\quad \lfloor n/j\rfloor-k\sim n/(jE),\quad
 \sigma^2\sim nz^2/E,\quad d\sim z^4 E/(4n).
\]
The term \(k\nu(s)=O(n/z^4)\) is negligible compared with
\(se^s\), and both end distances times \(d\) diverge. These
estimates also give (4) when \(T\) is bounded.

Suppose \(G_k\le-c z^{-2}\) at zero tilt and
\(|t-1|\ge c\) for a fixed \(c>0\). Near angle \(\pi\) take the
primary at frequency \(\omega\) and the first competitors at
\(\omega-\pi\pm2\pi\Delta_s\). By differentiation of (5) of the
moving-phase lemma, on \(|\omega-\pi|=O(z^{-2})\),
\[
 \partial_{\Re\omega}\Re(S_+-S_-)
   =-4\pi(\Delta_s-B)+O(z^{-2})
   =-2\pi(t-1)/z+O(z^{-2}).
\]
Their real actions agree along \(\Re\omega=\pi\).
The negative period therefore wins to the left when \(t<1\),
and the positive period wins when \(t>1\). The winning action
minus the primary has complex derivative \(\pi+o(1)\) and
crosses in real part at a deficit \(a\asymp |G_k|/z^2\) from
\(\pi\). On a disk of radius \(a/4\) about that crossing the
other competitor loses \(\gg a/z\) by horizontal integration,
and the primary neighbor loses \(\gg a\). Both losses divided
by \(d\) diverge. The
[two-term Rouché argument](ordinary-moving-half.md#the-crossing-on-the-nonreal-side)
then gives \(\gg a/d\) simple nonreal roots in this row.

## Which odd cube gives the first failure?

Suppose \(T_+\to T_c\). Then \(z-p\to2\), \(d_*\to\infty\).
Up to \(r_*+O(1)\) the only odd integers that can have
\(j/r-q/2\to0\) are \(p,p+2\). Other limiting phases give a
strict window by the [local theorem](ordinary-critical-window.md).
At \(q=p\) the
[comparison for the next half-integer](ordinary-typical.md#first-loss-at-the-next-half-integer)
is unchanged. For each fixed \(\eta>0\) it gives strict windows
there up to \(r_*-\eta\), and a nonreal row at \(r_*+\eta+o(1)\).
The latter construction concerns just that row and uses no
condition on the earlier half-integer.

Take \(q=p+2\). Write \(b_q=z^3/q+1/2\), so that exactly
\[
                 t+1/2=b_q-r+\tfrac32\log z+\log y .            \tag{10}
\]
In (9) restrict first to \(|t|\le2\) and \(1/4\le y\le2\),
with \(|T-T_c|\le1\). The error there is at most \(C/z^2\)
for an absolute \(C\), by (8) and the proof of (5). Fix \(K\)
with \(4K>C+2\). Throughout the cases under consideration a
sequence with \(G_k\le z^{-2}\) must have \(t+1/2=o(1)\) by
(4), (9) and \(D\to0\). If \(D\le D_c(z)+K/z^2\), the coarse
error in (9) forces \(g_z(y)-g_z(y_0)=o(1)\) as well, hence
\(y-y_0=o(1)\). We may now use the sharper error.

For \(D<D_c(z)-K/z^2\) this would give
\(G_k\ge(4K-C)/z^2\), a contradiction. Thus all earlier
windows are strict up to \(r_*-\eta\), proving the late branch.
In the band \(|D-D_c(z)|\le K/z^2\) it gives
\[
 |t+1/2|=O(z^{-1}),\qquad |y-y_0|=O(z^{-3/4}).
\]
Equation (10) places the only possible earlier failure within
\(O(z^{-3/4})\) of \(b_q+\tfrac32\log z+\log y_0\).
This applies both to a failing adjacent comparison and to a
nonreal row itself. Taking \(\eta\) arbitrarily small in the
comparison at \(p\) gives the asserted dichotomy.

Finally let \(D>D_c(z)+K/z^2\). The smaller solution of
\(g_z(y)=\lambda\) is \(y_-\). Put
\(r_e=b_q+\tfrac32\log z+\log y_-\). Since
\(y_-\ge1/(2\lambda)\) and \(D\to0\), we have
\(z^{3/2}y_-/z\to\infty\). For \(r\le r_e-\eta\) a possible
\(G_k\le z^{-2}\) would imply by (10) that
\(y\le e^{-\eta/2}y_-\). But then
\[
 g_z(y)-g_z(y_-)\ge
       g_z(e^{-\eta/2}y_0)-g_z(y_0)\gg_\eta1 .
\]
Indeed the increase \(g_z(e^{-\eta/2}x)-g_z(x)\) decreases
with \(x\), and \(g_z\) decreases up to \(y_0\). This contradicts
(9) with its coarse error.

For a nonreal row take
\[
 y=\min(y_0,e^{\eta/2}y_-),\qquad
 r=b_q+\tfrac32\log z+\log y,\qquad E=z^{3/2}y .
\]
Then \(t=-1/2\) before rounding. If \(y=y_0\), (9) gives
\(G_k\le-(4K-C-o(1))/z^2\). Otherwise
\(g_z(y_-)-g_z(y)\gg_\eta1\) by the same inequality, and
\(G_k\le-c_\eta z^{-1/2}\). The negative period wins in both
cases. This constructs a nonreal row by \(r_e+\eta+o(1)\).
Letting \(\eta\downarrow0\) and using \(b_q=R+2T_++1/2+O(z^{-2})\)
proves (1). The two square roots with \(A_z\) and 1 differ by
at most \(\sqrt{2(A_z-1)}=o(1)\), while \(\lambda\) is bounded
below. This proves Theorem 1.

## Precision at the positive endpoint

For \(T=T_p\) in any compact subinterval of \((0,\infty)\), put
\[
 w_T=\sqrt{1+4D(T)}-1,\qquad
 u_T=2T+1/2-w_T-\log w_T=\log F(T)
\]
with \(F\) from the [odd-cube law](ordinary-resonance.md).
Uniformly on that interval we have
\[
 W(X_j)=R+\log z+u_T+
             \frac{w_T+2/w_T^2}{z}+O(\log z/z^2).                \tag{11}
\]

Write \(u=r-R-\log z\) here, and \(Y=E/z\).
For a possible first failure up to \(u_T+1\) the lower envelope
makes \(u\) bounded. The only relevant odd integer is \(p\).
Under (4) we have \(Y\asymp1\) by (10), which holds for any
bounded \(T_q\). Substitution of (8) into (5) now gives
\[
 G_k=(2T-u+1/2+\log Y)^2+2/Y-4D(T)
              +\frac{2/Y^2+4Y}{z}+O(\log z/z^2).                 \tag{12}
\]
The leading expression is strictly convex in \(\log Y\), with
second derivative at least 2. Its minimum is
\(w^2+2w-4D(T)\), attained at \(Y=1/w\), where
\[
                    w+\log w=2T-u+1/2,\qquad w>0 .
\]
The correction \(2/Y^2+4Y\) has bounded first derivative in
\(\log Y\) on the compact range containing the possible ranks
and the minimizers. Completing a square therefore gives the
lower bound
\[
 G_k\ge m(u,T)-O(\log z/z^2),\qquad
 m(u,T)=w^2+2w-4D(T)+(2w^2+4/w)/z .
\]
The same precision in both directions holds at \(Y=1/w\)
after rounding the row and coefficient index.

The leading minimum vanishes at \(u_T\) with derivative
\(-2w_T\). Throughout this compact range
\(\partial_u m=-2w+O(1/z)\le-c<0\). Consequently \(m\) vanishes at
\(u_T+(w_T+2/w_T^2)/z+O(z^{-2})\). Below the proposed location
in (11) by a sufficiently large multiple of \(\log z/z^2\) all
required signs are positive with \(G_k\gg z^{-2}\). Above it by
the same amount take \(Y=1/w\). Then \(G_k\le-c z^{-2}\) and
\(t-1=w_T-3/2+o(1)\), uniformly positive since
\(w_T\ge\sqrt{9/4+2\pi^2/3}-1>3/2\). Thus the positive period
gives a nonreal row. This proves (11).

## Counting prediction errors

Let \(q\) now be the nearest odd integer to \(z\), with the
smaller chosen at a tie, and take \(T=T_q\). The proof of
[(7) of the typical law](ordinary-typical.md#counting-exceptions-at-relative-precision)
gives the following limits for \(X_j/(r_*e^{r_*})\) as \(T\)
converges in the extended real line. The limit is 1 below
\(T_c\) or at either infinity, zero for a limit in \((T_c,0]\),
and \(L(\sqrt{6T})\) at a finite positive limit \(T\).
The function \(L\) increases from 0 to 1 with positive derivative
on \((0,\infty)\), as shown there. Thus outside fixed
neighborhoods of \(T_c,T_\epsilon\), membership in (2) agrees
eventually with \(T_c<T<T_\epsilon\), by taking subsequences.

For \(T\to T_c\) the late branch gives limiting ratio 1. The
early branch gives 0 since its Lambert coordinate is
\(R+O(\log z)\), whereas \(r_*=R+(2+o(1))z\).
The transition band in Theorem 1 is contained in
\[
 |j-\mu_q|\ll q^{-1},\qquad
           \mu_q=q^3/2-2qD_0+2\sqrt{2q+8}.                      \tag{13}
\]
Indeed \(D(T)=D_0+(j-q^3/2)/(2q)\),
\(2qD_c(q)=2\sqrt{2q+8}\), and replacing \(D_c(z)\) by
\(D_c(q)\) costs \(O(q^{-5/2})\) since \(z-q=O(1/q)\).
The early branch is the side \(j>\mu_q\) outside this error.

At the positive endpoint put \(x=\sqrt{6T}\). Uniformly near
\(T_\epsilon\) we have \(d_*=x+O(z^{-4})\) and
\(z^3/p=R+2T+O(z^{-2})\). Since \(X_j=W(X_j)e^{W(X_j)}\),
(11) gives
\[
 \log\frac{X_j}{r_*e^{r_*}}
     =\log L(x)+\frac{w_T+2/w_T^2}{z}+O_\epsilon(\log z/z^2).
\]
Here the logarithm of the ratio of Lambert coordinates costs
\(O_\epsilon(z^{-2})\). The derivative of \(\log L(\sqrt{6T})\)
at \(T_\epsilon\) is positive, so the upper endpoint in \(j\)
is \(q^3/2+3qT_\epsilon+O_\epsilon(1)\). More precisely, the
test in (2) holds below that center and fails above it once
outside an interval of bounded length about the center.

It follows that each full block at a large odd \(q\) contributes
\[
           3q(T_\epsilon-T_c)-2\sqrt{2q+8}+O_\epsilon(1).
\]
This statement allows arbitrary membership in the two short
endpoint intervals. Uniformity follows by taking a convergent
subsequence of \(T\) from any putative exceptions. With
\(Q=(2J)^{1/3}\), truncation at \(J\) costs \(O_\epsilon(Q)\),
since only bounded \(T\) contribute and only blocks at \(Q+O(1)\)
can be cut. Summing over odd \(q\le Q\) uses
\[
 \sum q=Q^2/4+O(Q),\qquad
 \sum 2\sqrt{2q+8}=(2\sqrt2/3)Q^{3/2}+O(\sqrt Q).
\]
The latter estimate follows by integral comparison with step 2.
This proves (2).

## Comparing the first two indices

If their ratio exceeds \(1+\epsilon\) along an infinite sequence,
the typical and odd-cube laws force \(T\to T_c\). Indeed for any
other subsequential limit they give the same relative asymptotic
for both indices, using the odd-cube normalization when the ratio
to the typical prediction tends to zero. Theorem 1 then forces
(13) for every sufficiently late member of the sequence.

We give the short exponential-sum argument bounding the number
of possible integers in (13). On a dyadic interval \(B<q\le2B\)
there is at most one such integer per large odd \(q\), and it
requires \(\|\mu_q\|_{\mathbb R/\mathbb Z}\le C/B\). Write
\(e(x)=\exp(2\pi\mathrm i x)\), \(q=2m+1\). For integers
\(1\le h\le\sqrt B\),
\[
 \left|\sum_{\substack{B<q\le2B\\q\ {\rm odd}}}e(h\mu_q)\right|
       \ll \sqrt h\,B^{1/4}+B^{3/4}/\sqrt h .                    \tag{14}
\]
In fact \(q^3/2\) is constant modulo 1. The remaining phase as
a function \(f(m)\) has \(|f''|\asymp \Lambda=hB^{-3/2}\) of
constant sign. For completeness put \(\delta=\sqrt\Lambda\).
The derivative passes within \(\delta\) of at most
\(O(1+B\Lambda)\) integers, each on an interval of length
\(O(\delta/\Lambda)\). On each intervening interval it stays
between \(l+\delta\) and \(l+1-\delta\) for an integer \(l\).
The sum there is \(O(1/\delta)\). To see this, discard at most
two endpoints and telescope
\[
 e(f(m))=\frac{e(f(m+1))-e(f(m))}
                   {e(f(m+1)-f(m))-1}.
\]
The increments are monotone in the same interval, and the
reciprocal denominator has supremum and total variation
\(O(1/\delta)\), by the cotangent formula. Counting the discarded
intervals trivially gives \(O((1+B\Lambda)/\sqrt\Lambda)\)
in all, proving (14).

For \(H=\lfloor\sqrt B\rfloor\) the nonnegative Fejér kernel
\[
 K_H(x)=H^{-1}\left|\sum_{a=0}^{H-1}e(ax)\right|^2
       =\sum_{|h|<H}(1-|h|/H)e(hx)
\]
is \(\gg H\) when \(\|x\|_{\mathbb R/\mathbb Z}\le C/B\) for
large \(B\). Thus the number of possible \(q\) in this block is
\[
 \ll \frac{B}{H}+
 \frac1H\sum_{h=1}^{H-1}
      \left(\sqrt h\,B^{1/4}+B^{3/4}/\sqrt h\right)
       \ll\sqrt B .
\]
Summing the geometric series up to \(Q+O(1)\) gives (3).
\(\square\)
