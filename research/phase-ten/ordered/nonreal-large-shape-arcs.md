# An explicit nonreal fraction at large finite Gamma shape for every threshold at least six

Fix \(j\ge6\), \(m=j-1\), \(X(w)=\sum_{h=1}^m w^h/h!\), and \(X(\eta)=\kappa\). Let \(\mu_{j,\kappa}\) be the limiting physical zero probability at fixed finite shape. Set
\[
             b=1-\cos(2\pi/m)<1,\qquad T=\sqrt{1-b^2}.
\]
Then
\[
 \liminf_{\kappa\to\infty}\eta\,\mu_{j,\kappa}(\mathbb C\setminus\mathbb R)
                                  \ \ge\ \frac{j}{\pi}\sqrt{1-b^2}>0.     \tag{1}
\]
In particular, for **each sufficiently large finite shape**, all sufficiently large rows at that shape have a positive fraction of nonreal roots. This includes threshold nine. Equivalently, for every \(0<c<jT/\pi\) and every sufficiently large \(\kappa\), all sufficiently large \(n\) have at least \(c\lfloor n/j\rfloor/\eta\) nonreal roots counting multiplicities; the starting row can depend on the shape. Together with the [all-order small-shape theorem](small-shape-all-fixed-cutoffs.md), this gives two different phases for every one of these fixed cutoffs. No particular finite row or numerical transition shape is asserted by this argument.

We prove a local limit near two explicit nonreal arcs. It uses only a contraction estimate for nearby scalar roots; no global ordering of Lambert branches is required.

## Which denominators can compete

Put \(s_\kappa=X'(\eta)e^{-\eta}\), and study physical markings \(x=s_\kappa\lambda\) with \(\lambda\) in a fixed bounded region. Write \(Y(w)=e^w-1-X(w)\) and \(r_\kappa(x)\) for the minimum root modulus of \(\kappa-X(w)-xY(w)\).

For \(w=\eta+z\) with \(z\) bounded, the denominator divided by \(-X'(\eta)\) tends locally uniformly to
\[
                                z+\lambda e^z .
\]
For each \(m\)th root of unity \(\zeta\ne1\), the equation \(X(w)=X(\eta)\) has one root
\[
                    w_\zeta=\eta\zeta+(\zeta-1)+O(1/\eta) .
\]
Indeed \(m!X(w)=(w+1)^m+O((1+|w|)^{m-2})\) and the limiting scaled roots are simple. In a neighborhood of \(w_\zeta\) of fixed radius, \(xY(w)/X'(\eta)=O(e^{-c_\zeta\eta})\) for some \(c_\zeta>0\), uniformly for bounded \(\lambda\). Rouché continues that one root with displacement \(o(1)\). Its radial offset is \(|w_\zeta|-\eta=1-\Re\zeta+o(1)\). The smallest of these offsets is \(b\).

These are all possible competitors of modulus at most \(\eta+b+o(1)\). More explicitly, consider a sequence with \(|w|\le\eta+b+1\), extracting a limit of \(w/\eta\). If its real part is below one, the exponential perturbation divided by \(\kappa\) vanishes, so the limit is an \(m\)th root of unity other than one. In its fixed relative disk the exponential is uniformly exponentially small; factor \(X(w)-X(\eta)\) by the corresponding simple polynomial root and use the distance \(\gg\eta\) to the other \(m-1\) roots. This gives \(w=w_\zeta+o(1)\). Otherwise \(w/\eta\to1\). Then \((X(w)-X(\eta))/(w-\eta)=X'(\eta)(1+o(1))\), whereas \(|xY(w)|/X'(\eta)\) is bounded since \(\Re w\le\eta+b+1\). It follows that \(w-\eta\) stays bounded. Every subsequential offset of this kind is therefore a solution of the scalar limiting equation.

## A transverse arc with determined density

For \(0<|t|<T\) take \(z=b+it\) and \(\lambda(t)=-z e^{-z}\). This is nonreal: for \(0<t<T<1\) one has \(t\cot t>\cos t\ge1-t^2/2>b\), and conjugation covers negative \(t\). At this marking the fixed-point equation \(w=-\lambda e^w\) has at most one root with \(\Re w\le b+\epsilon\) for sufficiently small \(\epsilon>0\). Its derivative in modulus is at most \(|z|e^\epsilon<1\) on that entire convex half-plane, so any two such fixed points coincide. The solution \(z\) is simple because \(z\ne1\). The strict derivative bound persists on a neighborhood of the marking and the implicit solution \(z(\lambda)\) stays inside the half-plane. This also proves the arc has no self-intersections. Its derivative never vanishes.

On a smaller neighborhood, the preceding classification, compactness and Rouché at the simple scalar solution give, locally uniformly,
\[
 \eta j\log\frac{\eta}{r_\kappa(s_\kappa\lambda)}
                  \longrightarrow -j\min\{\Re z(\lambda), b\}.         \tag{2}
\]
Indeed the nonreal polynomial-root branches supply the offset \(b+o(1)\); their radial splitting at fixed \(\kappa\) has no effect in this locally uniform limit. The scalar branch supplies \(\Re z(\lambda)+o(1)\), and the half-plane contraction excludes all smaller offsets from the remaining bounded scalar roots.

By the [fixed-shape potential formula](fixed-cutoff-zero-measure.md), the Riesz measure of the left side of (2) in \(\lambda\) is precisely \(\eta\) times the image of \(\mu_{j,\kappa}\) under \(x\mapsto x/s_\kappa\). The right side is the larger of a constant and a harmonic function; taking its distributional Laplacian gives on the level arc the density \(j|z'(\lambda)|\,|d\lambda|/(2\pi)=j|dt|/(2\pi)\). For example this follows immediately in the conformal coordinate \(z\), where the normal derivative jumps by \(j\) across the vertical line \(\Re z=b\). The measures consequently converge locally to this line density. Exhaust both arcs by compact subarcs a positive distance from the real axis and their endpoints; nonnegative compactly supported tests equal to one there give (1). The fixed-shape weak row limit and the open-set lower bound then give the stated assertion for actual rows.
