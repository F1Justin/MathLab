# Two jumps of the second derivative in each large-shape half-period

For every fixed \(j\ge6\) the [limiting fraction of nonreal roots](gamma-physical.md)
is strictly decreasing and continuously differentiable at all sufficiently
large shapes. Its second derivative has infinitely many jumps. They occur
in pairs, bounding exponentially short intervals of strict concavity.

Write \(m=j-1\) and use the increasing coordinate
\[
 X(w)=\sum_{\ell=1}^m w^\ell/\ell!,\qquad Y(w)=e^w-1-X(w),\qquad
 \kappa=X(\eta),\qquad f(\eta)=F_j(X(\eta)).
\]
Set
\[
 \varphi=2\pi/m,\quad \zeta=e^{i\varphi},\quad s=\sin\varphi,\quad
 b=1-\cos\varphi,\quad E(\eta)=e^{-b(\eta+1)},\quad
 \lambda=X'(\eta)e^{-\eta}.
\]
Here \(0<b<1\). Let \(v\in(0,\pi/2)\) satisfy \(v\cot v=b\) and put
\[
 A_0=be^{-b},\qquad B_0=(v/\sin v)e^{-b}.
\]
Choose the root \(p=p(\eta)\) of \(X(p)=X(\eta)\) with
\(p=(\eta+1)\zeta-1+O(1/\eta)\). The phase used below is the continuous
argument
\[
 D=\frac{\lambda Y(p)}{pX'(p)},\qquad
 \Gamma(\eta)=\arg D=s(\eta+1)+O(1/\eta).
\]
This last asymptotic fixes the lift. All estimates are for fixed \(j\).

**Theorem.** For each sufficiently large integer \(k\), let \(\sigma_k\)
be the unique large solution of \(\Gamma(\sigma_k)=k\pi\). In the interval
\[
                (k-1/2)\pi\le\Gamma(\eta)\le(k+1/2)\pi
\]
there are exactly two points where \(f\) fails to be real analytic.
They lie in its interior and are given by
\[
 \eta_{L,k}=\sigma_k+(-1)^{k+1}2L_0 E(\sigma_k)
                   \bigl(1+O(1/\sigma_k)\bigr),\qquad L=A,B.       \tag{1}
\]
In increasing order denote them by \(\eta_-<\eta_+\). In particular
\[
 \eta_+-\eta_-\sim 2(B_0-A_0)E(\sigma_k),\qquad
 \sigma_k=k\pi/s-1+O(1/k).
\]
At both points \(f\) is \(C^1\) and has distinct finite one-sided
second derivatives. With the jump measured as right limit minus left
limit,
\[
 [f'']_{\eta_-}\sim-\frac{js}{\pi\sigma_k},\qquad
 [f'']_{\eta_+}\sim \frac{js}{\pi\sigma_k}.                        \tag{2}
\]
Uniformly on the large-shape tail,
\[
 f'(\eta)=-\frac{jv}{\pi\eta^2}+O(\eta^{-3}),\qquad
 f''(\eta)=
 \begin{cases}
 -\dfrac{js}{\pi\eta}+O(\eta^{-2}),& \eta_-<\eta<\eta_+,\\[4pt]
 \phantom{-}\dfrac{2jv}{\pi\eta^3}+O(\eta^{-4}),&
                     \eta\notin[\eta_-,\eta_+]
 \end{cases}                                                       \tag{3}
\]
with the endpoints taken from the corresponding half-period. The same
signs of the two derivatives hold in the original shape coordinate.
The jumps of \(F_j''\) at \(X(\eta_\pm)\) equal those in (2) divided by
\(X'(\eta_\pm)^2\).

The [earlier Gamma theorem](https://hexagonmath.org/pdf/2612.00306v1#page=4)
gives an approximation analytic in \(1/\eta\) to exponentially small
error. The [analysis of the polynomial pair](../../../phase-ten/ordered/oscillating-polynomial-pair.md)
locates stationary angles in the interior of the interval where that
pair is minimal. The [stationary-phase curves, equation (3)](../../../phase-ten/ordered/stationary-two-branch-folds.md#creation-of-stationary-phase-curves)
already give the exponential width on fixed interior marking
intervals. Here we track one stationary angle as it passes through
the two ends. The changing sign in an absolute value contributes the
entire jump.

## The two endpoints and their shape derivatives

Use the mark \(t=-\lambda u\). Write \(\psi(u,\eta)\) for the branch
through \(p\) at \(u=0\) of
\[
                  X(\psi)-X(\eta)=\lambda uY(\psi).
\]
By the [two-switch theorem, equation (4)](../../../phase-ten/ordered/finite-shape-nonreal-expansion.md#two-switches-of-the-true-smallest-roots-on-the-real-line),
for large \(\eta\) this branch and its conjugate alone minimize the
modulus between two switches \(A(\eta)<B(\eta)\), tending to \(A_0,B_0\).
Let \(\Theta(\eta)\) be the angle at \(B\) of the upper scalar branch
that takes over there. The exact identity is
\[
 f(\eta)=\frac j\pi\bigl(\Theta(\eta)-I(\eta)\bigr),\qquad
 I(\eta)=\int_{A(\eta)}^{B(\eta)} |g(u,\eta)|\,du,\qquad
 g=\partial_u\arg\psi.                                            \tag{4}
\]

We need estimates that can be differentiated in \(\eta\). We give
the uniformity argument for both types of roots. On complex disks
of a fixed small radius about every sufficiently large positive real
\(\eta\), write \(h=1/\eta\). The function \(hp\) is analytic in \(h\)
at zero by the simple root \(\zeta\) of the limiting polynomial
obtained from \(h^m(X(p)-X(1/h))\). Matching the next term gives
the stated expansion of \(p\). Since \(\cos\varphi>0\), on these disks
\[
 Y(p)=e^p(1+O(e^{-c\Re\eta})),\qquad
 \frac{X'(\eta)}{pX'(p)}=\frac1\eta(1+O(1/\eta))
\]
for some \(c>0\). In particular \(\lambda Y(p)/X'(p)=O(E(\Re\eta))\).
For \(u\) in any fixed bounded complex disk the branch \(\psi\)
therefore satisfies \(\psi=p+O(E(\Re\eta))\). Indeed \(\delta=\psi-p\)
solves
\[
 \delta=upD H(\delta),\qquad
 H(z)=\frac{Y(p+z)}{Y(p)}\,\frac{X'(p)z}{X(p+z)-X(p)} .
\]
Here \(H(0)=1\), and \(H\) is uniformly bounded and holomorphic on a
fixed disk about zero. Thus \(z/H(z)\) has a uniform analytic inverse
near zero.

Near either endpoint the scalar root is \(\eta+z\), with
\[
 u=e^{-z}\frac{X(\eta+z)-X(\eta)}{X'(\eta)}
                  \frac1{1-e^{-\eta-z}(1+X(\eta+z))}.
\]
Omit the final factor to get a map analytic in \((h,z)\) at \(h=0\),
with limit \(ze^{-z}\). The omitted effect is \(O(e^{-c\Re\eta})\)
on bounded \(z\)-disks, decreasing \(c>0\) if needed. The two relevant
inverse germs of the limiting map go through \(z=b\) and \(z=b+iv\).
Both are simple. The corresponding true inverse germs differ from
these analytic inverses by \(O(e^{-c\Re\eta})\) on fixed small
neighborhoods of \(A_0,B_0\), by uniform simple-root inversion.

In the switch equation compare squared radii using
\[
                    \frac{|1+hz|^2-|h\psi|^2}{2h}=0 .
\]
Replacing \(z\) by the approximate inverse and \(\psi\) by \(p\) gives
a real analytic left side at \(h=0\), with limit \(\Re z-b\).
Its \(u\)-derivative there is \(\Re(z/(u(1-z)))\), positive at \(b\)
and negative at \(b+iv\), since \(b^2+v^2=(v/\sin v)^2>1>b\).
Thus the approximate switches are analytic in \(h\) near zero.
The true equations differ by exponentially small errors, also after
complexification. In detail, each squared modulus is the product of
the holomorphic germ and its reflected germ
\(\overline{q(\bar\eta,\bar u)}\). The bounds above apply to both,
and the factor \(1/h\) costs at most a decrease in \(c\).
The simple zeros in \(u\) persist within \(O(e^{-c\Re\eta})\) of the
approximate switches on the same fixed-radius parameter disks after
shrinking them. This follows by Rouché on small circles about the
approximate zeros and the uniform lower bound on the linear term.
The angle \(\Theta=\Im\log(1+hz)\) at the second switch has the same
approximation property by reflection of the logarithm near 1.

Consequently \(A,B,\Theta\) are real analytic at every sufficiently
large finite \(\eta\). Their differences from analytic functions of
\(h\) are exponentially small with any fixed number of \(\eta\)-derivatives
by Cauchy's estimates. In particular \(L=L_0+O(1/\eta)\) for \(L=A,B\),
the first two derivatives of both switches are bounded, and
\[
 \Theta=v/\eta+O(\eta^{-2}),\quad
 \Theta'=-v/\eta^2+O(\eta^{-3}),\quad
 \Theta''=2v/\eta^3+O(\eta^{-4}).                                  \tag{5}
\]

## Locating the two crossings

As in [the moving-pair expansion, equations (1)–(3)](../../../phase-ten/ordered/oscillating-polynomial-pair.md#the-moving-pair),
put \(T=pH'(0)-1/2\). Expanding the inverse above to second order gives
\[
 \log(\psi/p)=uD+u^2 D^2 T+O(E^3/\eta),\qquad
 D=\frac{E}{\eta}e^{is(\eta+1)}(1+O(1/\eta)),\qquad
 T=\eta\zeta+O(1).
\]
Indeed \(H'(0)=Y'(p)/Y(p)-X''(p)/(2X'(p))=1+O(1/\eta)\).
The bounds hold on the fixed complex disks above with \(E=E(\Re\eta)\)
in error bounds. Cauchy's estimates on smaller disks preserve the
orders of the remainders under any fixed number of \(u,\eta\)
derivatives. Taking the logarithm of the factor \(1+O(1/\eta)\)
gives \(\Gamma'=s+O(1/\eta)>0\), proving the assertion about \(\sigma_k\).

On a fixed real \(u\)-interval containing both switches in its interior,
put \(G=g/|D|\). Then
\[
 G=\sin\Gamma+2u|D|\Im(e^{2i\Gamma}T)+O(E^2),\qquad
 G_\eta=\Gamma'\cos\Gamma+O(E).                                    \tag{6}
\]
The \(O(E^2)\) error retains this order under differentiation, since
\(|D|\asymp E/\eta\) and its logarithmic derivatives are bounded.
Also \(g\) and all its partial derivatives through order two are
\(O(E/\eta)\).

Within the indicated half-period, a zero of \(G\) requires
\(|\sin\Gamma|=O(E)\), hence \(|\eta-\sigma_k|\le C E(\sigma_k)\).
Here \(\Gamma'\) is bounded below and the half-period has bounded
length. On this short interval, for any sufficiently large fixed \(C\),
\[
   G_u=2E(s+O(1/\eta))>0,\qquad
   G_\eta=(-1)^k(s+O(1/\eta)).                                     \tag{7}
\]
The first estimate follows by differentiating (6) in \(u\), since
\(e^{2i\Gamma}=1+O(E)\) and \(\Im T=\eta s+O(1)\).

For \(L=A,B\), the function \(G(L(\eta),\eta)\) has derivative
\((-1)^k(s+O(1/\eta))\) throughout that interval. At its center
the value is \(2L_0 E(\sigma_k)(s+O(1/\sigma_k))\).
Increasing \(C\) if needed, each function changes sign exactly once
and the mean value theorem gives (1). The two crossings are distinct.
Between them \(g(A,\eta)<0<g(B,\eta)\). There is exactly one zero
\(q(\eta)\in(A,B)\), with \(g_u>0\), and it is real analytic up to
and through the endpoints by (7). Elsewhere in the half-period,
apart from the two crossing points, \(g\) has one strict sign
throughout \([A,B]\). These conclusions follow from strict increase
in \(u\) on the short interval and the exclusion of zeros outside it.

## The second derivative

Away from the two crossings, \(I\) is real analytic by integration
of \(g\) with analytic limits, splitting at \(q\) when it is inside.
The split integral is
\[
                I=-\int_A^q g\,du+\int_q^B g\,du .
\]
In the first derivative both terms involving \(q'\) vanish because
\(g(q,\eta)=0\). The derivative matches the unsplit formula at
either crossing and is \(O(E/\eta)\) everywhere. In the second
derivative all terms from the outer limits and the integrals of
\(g_{\eta\eta}\) are \(O(E/\eta)\). When the split is present the
additional term is exactly
\[
 -2g_\eta(q,\eta)q'(\eta)
     =\frac{2g_\eta(q,\eta)^2}{g_u(q,\eta)}
     = 2|D|\frac{G_\eta(q,\eta)^2}{G_u(q,\eta)}
     =\frac{s}{\eta}+O(\eta^{-2}).                                 \tag{8}
\]
Equations (4), (5) and (8) give (3).

For the exact jump one must also include the motion of the endpoint
\(L\) that \(q\) crosses. The difference of the split integral and the
analytic continuation of the adjacent unsplit formula is
\[
 -2\int_L^q g\,du=(q-L)^2\bigl(g_u(q,\eta)+O(|q-L|)\bigr).
\]
This holds for either endpoint, with the indicated orientation.
At \(q=L\), the excess of the split second derivative over the unsplit
one is therefore
\[
 2g_u(q,\eta)(q'-L')^2
    =2|D|\frac{(G_\eta+L'G_u)^2}{G_u}
    =\frac{s}{\eta}+O(\eta^{-2})
\]
by (7). The split begins at \(\eta_-\) and ends at \(\eta_+\), giving
the two signs in (2) by (4).

Finally,
\[
 F_j''(X(\eta))=
 \frac{f''(\eta)-f'(\eta)X''(\eta)/X'(\eta)}{X'(\eta)^2},\qquad
 \frac{X''(\eta)}{X'(\eta)}=\frac{m-1}{\eta}+O(\eta^{-2}).
\]
This proves the stated signs and jump conversion. The number of
nonanalytic shapes between any fixed positive lower bound and \(K\)
is \(2sX^{-1}(K)/\pi+O(1)\) as \(K\to\infty\), by the half-period
count and [compact-interval finiteness](gamma-physical.md).
All sufficiently large shapes here have positive nonreal fraction.
The infinitely many jumps are compatible with both a finite number
of components of the zero set and the all-orders expansion of the
fraction. \(\square\)
