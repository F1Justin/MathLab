# Nonreal zeros through the Poisson center of a growing block threshold

Let \(P_{n,j}(t)\) count unordered set partitions by their number of blocks of size at least \(j\). Set \(r=W(n)\), so \(r e^r=n\), and let \(X\) have Poisson mean \(r\). Put \(p=\Pr(X\ge j)\), \(p_{j-1}=\Pr(X=j-1)\) and \(Q=n/r^2\).

**Theorem.** Suppose \(j/r\to1\) and \(r p_{j-1}/p\to\infty\). In the coordinate \(u=r p_{j-1}(t-1)\), at least \(c Q\) distinct simple nonreal zeros of \(P_{n,j}\) lie in a fixed neighborhood of \(u=-i\pi\) for every sufficiently large pair. They approach a segment of the line \(\Im u=-\pi\), with consecutive complex differences \(1/Q+o(Q^{-1})\) under increasing horizontal ordering on closed interior subsegments. Here \(c>0\) can be chosen absolute after fixing a sufficiently small neighborhood. The conjugate neighborhood gives another such segment. In particular this covers every sequence \((j-r)/\sqrt r\to a\in\mathbb R\), including \(j=\lfloor r\rfloor\). In the coordinate \(\sqrt r(t-1)\) the limiting line for such a sequence has height \(-\pi/\phi(a)\), with \(\phi(a)=e^{-a^2/2}/\sqrt{2\pi}\).

This fills a central range between the fixed nonresonant logarithmic slopes of the [existing two-saddle theorem](../../../papers/editions/growing-blocks/growing-blocks.tex). The condition still allows sequences outside the central Gaussian band.

## Conditional Poisson moments

Write \(\mu=e^r\), \(Z=(X-r)/r\), \(\delta=\mathbb E(Z\mid X\ge j)=p_{j-1}/p\), and \(\varepsilon=(r\delta)^{-1}\). The formula for the mean follows from \(\mathbb E[X\mathbf1_{X\ge j}]=r\Pr(X\ge j-1)\). Thus \(\varepsilon\to0\), and \(\mu\varepsilon\delta=Q\). For every fixed \(C>0\),
\[
 \mathbb E[Z^2e^{C|Z|}]+\mathbb E[Z^2e^{C|Z|}\mid X\ge j]=o(\delta),
 \qquad \delta=o(1).                                                 \tag{1}
\]
The unconditioned term is \(O_C(1/r)\) by two derivatives of \(\mathbb E e^{s(X-r)}=\exp(r(e^s-1-s))\) at \(s=\pm C/r\). The condition \(r\delta\to\infty\) makes this \(o(\delta)\). For \(j\le r+\sqrt r\) the Poisson central limit theorem bounds \(p\) away from zero, so the same estimate holds after conditioning. For \(j>r+\sqrt r\), put \(b=j-r\). Given \(X\ge j\), the excess \(X-j\) is stochastically bounded by a geometric variable with tail \((r/(j+1))^m\). Indeed for every \(k\ge j\), the Poisson mass at \(k+m\) is at most \((r/(j+1))^m\) times that at \(k\), and the bound survives summation and normalization. As \(b\ge\sqrt r\) and \(b=o(r)\), geometric summation gives \(\mathbb E[(b+X-j)^2e^{C(b+X-j)/r}\mid X\ge j]=O_C(b^2)\). To see the order, the geometric mean scale is \(O(r/b)\le O(b)\) and the exponential weight changes its decay ratio by \(1+O_C(1/r)\), smaller than half the gap to one for late pairs. Since \(\delta\ge b/r\), its contribution in (1) is \(O((b/r)^2)=o(\delta)\). Both cases also give \(\delta=o(1)\) by Cauchy–Schwarz.

## A centered contour and its two dominant saddles

Let \(B_j(z)=\sum_{k\ge j}z^k/k!\). Use \(z=r e^{v/r}\) in the coefficient integral of \(\exp(e^z-1+(t-1)B_j(z))\). Since \(t-1=\varepsilon u/p\), after a common normalization the exponent is
\[
 S(v,u)=\mu\left[e^{z-r}-1-v+\varepsilon u\,\frac{B_j(z)}{B_j(r)}\right].
\]
Here \(e^{z-r}=\mathbb E e^{vX/r}\) and \(B_j(z)/B_j(r)=\mathbb E(e^{vX/r}\mid X\ge j)\). For complex \(v\) with bounded real part, expansion of the centered difference and (1) give
\[
 \frac{B_j(z)}{B_j(r)}-e^{z-r}
      =e^v[\delta v+o(\delta)|v|^2],                                   \tag{2}
\]
with a uniform absolute bound on the error for every imaginary part. Use the integral Taylor remainder and \(|e^{vZ}-1-vZ|\le |vZ|^2 e^{\max(0,\Re(vZ))}/2\). Equation (2) is a bound, with the analytic difference having its indicated leading term on compact disks.

Set \(c(u)=-\log(1+\varepsilon u)\) on the analytic branch near 1, and move the contour to \(v=c(u)+w\) with \(w\) imaginary between \(-\pi i r\) and \(\pi i r\). This uses Cauchy's theorem and the exact periodicity of \(\exp S\) with period \(2\pi i r\), since \(\mu r=n\). Opposite connector segments cancel. The shift absorbs the full large marked term. Expanding \(r e^{v/r}=r+v+v^2/(2r)+O(r^{-2})\) on compacts, and then using (2), yields
\[
 S(c(u)+w,u)+\mu c(u)
   =\mu(e^w-w-1)+Q e^w(w^2/2+uw)+o(Q) .                              \tag{3}
\]
This holds locally uniformly in \(w,u\). The analytic expansion and its derivatives hold on smaller compacts by Cauchy's formula.

Here is the needed bound on the recentered contour tail. Write \(w=i y\), \(|u|\le C\), and \(v=c(u)+i y\). After removing the common term, the unmarked part with multiplier \(1+\varepsilon u\) has real height at most
\[
       \mu\bigl(e^{\Re(z-r-v)}-1\bigr).
\]
For \(H\le |y|\le\pi r\), \(\Re(z-r-v)\le -c_1 y^2/r\) for an absolute \(c_1>0\) and late pairs. This follows from \(1-\cos((y+\Im c)/r)\ge c_2(y+\Im c)^2/r^2\) over the stated bounded angle range and \(r(e^{\Re c/r}-1)-\Re c=O(|c|^2/r)\). For \(|y|\le\sqrt r\) the loss is at least \(c_3Q y^2\), while the omitted marked difference in (2) costs at most \(O_C(Q|y|)+o_C(Q y^2)\). Thus for any sufficiently large fixed \(H\) the tail is bounded above by \(-c_4Q H^2\). For \(|y|\ge\sqrt r\) the unmarked loss is \(\gg\mu\); the marked difference is at most \(O_C(\mu\varepsilon)=o(\mu)\) using the moment bounds at \(\Re v=O_C(\varepsilon)\). This gives the required bound on the full moving contour.

At \(w_h=2\pi i h\) the secondary heights in (3) are
\[
             L_h(u)=-2\pi^2 h^2+\Re(2\pi i h u).
\]
At \(u=-i\pi\) only \(h=0,1\) tie for the highest height, with every other height below by at least \(4\pi^2\). On a sufficiently small fixed disk about \(-i\pi\), the same two terms dominate all others by a definite multiple of \(Q\). Take \(H\) large enough to enforce this for the distant tail as well.

## Counting the zeros

The local saddle argument from the [two-contribution proof](../../../papers/editions/growing-blocks/growing-blocks.tex) now applies to (3). In each of the finitely many periods in \(|y|<H\), the exact saddle is \(w_h+O(Q/\mu)\), by Rouché applied to the derivative, and its curvature is \(\mu(1+o(1))\). The saddle displacement changes the action by \(O(Q^2/\mu)=o(Q)\). Outside fixed neighborhoods of the periods on the bounded segment the real loss is \(\gg\mu\). Within each neighborhood move the contour to the vertical segment through its exact saddle. The endpoints and their connectors lose \(\gg\mu\), and there is a fixed positive lower bound on the real curvature in units of \(\mu\) on the shifted segment. Taylor expansion at the saddle and Gaussian rescaling give the nonzero contribution \(a_h\) times \(1+o(1)\), uniformly on the disk. All but \(h=0,1\) have an exponential loss \(\gg Q\), and the logarithm of the contour length and of the Gaussian normalization is \(O(r)=o(Q)\). This gives a uniform remainder \(o(|a_0|+|a_1|)\). In the analytic coordinate
\[
       D_n(u)=Q^{-1}\bigl(\log a_1(u)-\log a_0(u)+2\pi i\mu\bigr)
                \longrightarrow 2\pi i u-2\pi^2
\]
the two leading terms have one simple zero for each lattice site \(D_n=i[2\pi\mu+(2\ell+1)\pi]/Q\), with separation \(2\pi/Q\). On a smaller fixed disk \(D_n\) is one-to-one and its image contains a fixed disk about zero. Rouché on disks of radius \(\eta/Q\) about the lattice sites, for any fixed small \(\eta>0\), gives one simple zero per disk. The two-term ratio is bounded below there relative to the sum of term magnitudes, so the uniform error is admissible. Passing to arbitrarily small fixed \(\eta\) and using \(D_n'\to2\pi i\) gives the stated spacing and count. The original coordinate is \(u=(t-1)p/\varepsilon=r p_{j-1}(t-1)\). For \((j-r)/\sqrt r\to a\), Stirling's formula gives \(p_{j-1}\sqrt r\to\phi(a)\) and \(p\) stays bounded below, verifying the hypothesis and the last rescaling.
