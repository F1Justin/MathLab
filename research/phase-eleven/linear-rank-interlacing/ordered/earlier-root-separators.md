# Earlier-root separators for Gamma rows of growing degree

**Theorem.** Put \(d=\lfloor n/j\rfloor\ge2\) and \(B=d+2\). If \(j\ge B^{64d}\), every \(0<\kappa\le1\), including the ordered point \(\kappa=1\), gives \(d\) simple negative zeros. There is also an absolute \(C\) such that \(j\ge B^{C(d+\kappa)}\) suffices for \(1\le\kappa\le d^2\). Along any sequence with \(n\to\infty\) and \(d^2\log(d+2)=o(\log j)\), the conclusion holds eventually for every \(0<\kappa\le\infty\) simultaneously. Here \(\kappa=\infty\) denotes ordinary partitions.

For example, the first assertion covers every sufficiently large \(n\) with \(j\ge128n\log\log n/\log n\). The second covers \(j=\lceil n/(\log n)^{1/3}\rceil\) over the entire shape axis. The earlier sufficient bounds were \(B^{40d^2}\) through shape one and \(d^3\log(d+2)=o(\log j)\) over all shapes. [Previous reciprocal-gap transfer](../../../phase-ten/ordered/reciprocal-rod-gaps.md)

## Separating at an earlier length

Use the [weighted hard-rod polynomial](../../../phase-nine/ordered/proportional-cutoffs.md#a-weighted-interval-of-hard-rods)
\[
 Y_a(x,s)=x^{1-a}\sum_{0\le k<x}\frac{(x-k)^{a+k-1}}{k!}s^k,
 \qquad
 \partial_xY_a(x,s)=s\,w_a(x)Y_a(x-1,s),
 \qquad
 w_a(y)=\frac{y+a-1}{y}\left(\frac{y-1}{y}\right)^{a-1}.
\]
Here \(a\ge0\), the initial polynomial is \(1\) on \(0<x\le1\), and the delay identity holds off the integer endpoints. The continuum theorem gives simple negative roots and directed strict interlacing for lengths separated by at most one.

Take \(x\in[d,d+1)\), \(x_* = x-1/2\) and \(\Pi_x(v)=v^dY_a(x,-1/v)\). At \(x=d\) the additional reciprocal root is zero. Take as separators the \(d-1\) largest reciprocal roots \(v>0\) of \(Y_a(x_*,s)\). By directed interlacing they lie in the successive gaps of \(\Pi_x\), including its last gap at \(x=d\). At \(x_*\) the row has degree \(d-1\) or \(d\).

At such a separator put \(s=-1/v\). Integrating the delay identity yields
\[
 \Pi_x(v)=-\int_{x_*}^{x} w_a(y)\,v^{d-1}Y_a(y-1,s)\,dy.             \tag{1}
\]
The integrand has a constant sign. Indeed the length \(y-1\) lies at or before \(x_*\) and differs from it by at most one, so its value at \(s\) has the sign of the derivative of \(Y_a(x_*,\cdot)\) there. If \(y-1\le1\), the earlier value is one and the polynomial at \(x_*\) is linear with positive derivative. Equation (1) is therefore also an identity for the integral of the absolute magnitude. This avoids multiplying \(d\) lower bounds for individual root gaps.

## A lower bound for the absolute integral

Choose an interval \(I\) of length \(1/8\) in \((x_*-1,x-1)\) lying at distance at least \(1/16\) from the integers. The containing interval has length \(1/2\), so one of its pieces between consecutive integers has length at least \(1/4\), which suffices. Put \(z=\lfloor y\rfloor\) on \(I\). Thus \(z=d-2\) or \(d-1\).

For \(i=0,\ldots,z\) put \(F_i(y)=v^{z-i}Y_a(y-i,-1/v)\) on \(I\). Then \(F_z=1\) and \(F_i'=-w_a(y-i)F_{i+1}\) for \(i<z\). If \(I=[b,c]\), set \(\psi(y)=[(y-b)(c-y)]^z\). Let \(\chi_z=\psi\) and \(\chi_i=(\chi_{i+1}/w_a(\cdot-i))'\) for \(i<z\). The endpoint vanishing orders justify \(z\) integrations by parts, giving
\[
                \int_I\psi=\int_I F_0\chi_0 .
\]
On the middle third \(\psi\ge576^{-z}\), so the left side is at least \(576^{-z}/24\).

On the complex \(1/64\)-neighborhood of \(I\), \(|\psi|\le1\) and the inverse weight is analytic. With \(A=\max(1,a-1)\), the product of the supremum bounds for the inverse weights is at most \((24B)^A\). Indeed, writing \(m=z-i\), their respective bounds are \(((m+3/64)/(m-1+3/64))^A\). These follow from the ratio form of \(w_a\) and telescope over \(i\). Use Cauchy's estimate on nested neighborhoods whose radii differ by \(1/[64(z+1)]\), with estimation circles of half that clearance. Each derivative costs at most \(128(z+1)\). This gives
\[
 \int_I |F_0(y)|\,dy
 \ge \frac{1}{24[73728(z+1)]^z(24B)^A}
 \ge B^{-(10z+4A+3)}.                                               \tag{2}
\]

For completeness, the separators satisfy \(B^{-(2a+3d)}\le v\le d+1\). The upper bound follows from the coefficient of \(s\) at \(x_*\). For the lower bound use \(x_*-d+1\ge1/2\). The coefficient of \(s^{d-1}\) at \(x_*\) is at least \(B^{-(2a+2d-1)}\) by its explicit formula. In its elementary symmetric expansion each of at most \(d\) terms has one factor no greater than the \((d-1)\)-st reciprocal root, and all other factors at most \(B\). This gives the stated bound at every chosen separator.

Restrict (1) to \(y-1\in I\) and use \(w_a(y)\ge B^{-(a+1)}\) for \(y\ge3/2\). The remaining factor in addition to \(F_0(y-1)\) is \(v^{d-1-z}\), with exponent zero or one. Equations (1)–(2) give the uniform margin
\[
                      |\Pi_x(v)|\ge B^{-[14d+8(a+1)]}.              \tag{3}
\]
The two exterior signs of this monic reciprocal polynomial are fixed, and the \(d-1\) values in (3) have alternating signs because they are in its successive root gaps.

## The finite rows and the shape ranges

For \(0<a=\kappa\le1\), the [normalized coefficient transfer](../../../phase-ten/ordered/quantitative-rod-gaps.md#uniform-separators-for-the-finite-polynomial) bounds the error of the finite reciprocal polynomial by \(B^{38d}/j\) at all \(0\le v\le d+1\). The estimate uses the powers of \(v\) only, so applies at the earlier-root separators. For this shape interval the exponent in (3) is at most \(22d\), and \(j\ge B^{64d}\) makes the error strictly smaller. The \(d-1\) alternating finite values and the signs at infinity give \(d\) simple real reciprocal roots. The finite row has degree \(d\), so the reciprocal roots are nonzero. Reciprocation and the affine normalization give real original roots, all negative by positivity of the mark coefficients.

For \(1\le a=\kappa\le d^2\), retain the singularity order \(p=a+k\) in the [moderate-shape coefficient transfer](../../../phase-ten/ordered/all-shapes-growing-degrees.md#transfer-with-a-growing-singularity-order). On its disk of radius \(1+\eta\), one has \(\eta^{-1}=O((1+\log B)^2)\). The Cauchy numerator for \(J=U_j(\rho w)^k h_\kappa^{-p}\) is at most \(B^{O(p)}\), since \(\rho=O(\log B)\), \(|U_j|\le e^{2\rho}\), and \(|h_\kappa|^{-1}=O(1+\rho)\). The gamma-ratio estimate and \(\Gamma(p)\) also cost \(B^{O(p)}\), as \(p\le B^2\). Summing the geometric coefficient tails costs \(O(\eta^{-2})\), which remains within \(B^{O(p)}\). These are the constants in the unnormalized convolution error.

The normalization factors \(h^p\) and \((m/j)^{p-2}\) cost at most \(B^{O(p)}\) as well. In the latter estimate \(p<2\) is only possible when \(k=0\), so \(m/j=x\ge2\) there. The positive shift factor \(U_j(\rho)^k-1=O(k\rho/j)\) holds whenever \(j\gg k\rho\), as is guaranteed by the asserted cutoff. At \(m=0\) the coefficient has the factor \(j^{1-p}\le1/j\). Thus the finite reciprocal error at \(v\le d+1\) is at most \(B^{O(d+a)}/j\), including the cost of the powers of \(v\). Combining with (3) gives an absolute \(C\) for the stated cutoff. In particular, \(d\log(d+2)=o(\log j)\) covers every positive shape up to any fixed multiple of \(d\) simultaneously.

The same estimates for \(a\le C_0d^2\) use constants depending only on a fixed \(C_0\), and give \(B^{O_{C_0}(d^2)}/j\) for the error and \(B^{-O_{C_0}(d^2)}\) for the margin. Bounded degrees are already covered by the [uniform proportional theorem](../../../phase-ten/ordered/all-shapes-proportional.md). Along any remaining failing sequence, if \(\kappa/d^2\) is bounded the preceding estimates apply. Otherwise a subsequence has \(\kappa/d^2\to\infty\). It satisfies \(n/(j\sqrt\kappa)\to0\) because \(n<(d+1)j\), and \(j/\sqrt{n\log(2n)}\to\infty\) by the cutoff hypothesis. The [large-shape concentration theorem](../../../phase-ten/ordered/growing-degrees.md) rules out this case and handles the ordinary endpoint. This proves the simultaneous assertion.
