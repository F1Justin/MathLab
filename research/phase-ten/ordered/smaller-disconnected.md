# Four disconnected Gamma shape loci below the first ordinary failure

Let \(\mathcal H_{n,9}=\{\kappa>0:R_{n,9}^{(\kappa)}\text{ has only real zeros}\}\). **Each of \(\mathcal H_{14712,9}\), \(\mathcal H_{15105,9}\), \(\mathcal H_{15733,9}\), and \(\mathcal H_{16769,9}\) is disconnected.** All four rows have simple negative roots at every sufficiently small positive shape and at every sufficiently large shape. Each row has a nonreal conjugate pair throughout the closed interval shown below.

| Row \(n\) | Degree | Excluded shape interval | Certified upper bound for the centered Laguerre ratio |
|---:|---:|---:|---:|
| 14712 | 1634 | \(2333\pm10^{-8}\) | \(2/3\) |
| 15105 | 1678 | \(4107\pm10^{-8}\) | \(3/5\) |
| 15733 | 1748 | \(7138\pm10^{-8}\) | \(1/10\) |
| 16769 | 1863 | \(16384\pm10^{-8}\) | \(4/5\) |

For each row the open component of nonreal shapes containing the certified interval has two distinct finite positive boundaries. At both boundaries the entire row is real-rooted and a negative zero is multiple. All four ordinary rows are simple and real-rooted.

## Finite excluded shapes

For \(n=14712\), the certified ratio is \(0.6\pm0.0364\) throughout \(\kappa=2333\pm10^{-8}\) at \(t=-798807/10^6\). With radii \(202/25,\ 3357/400\), the 144-bit run retained 1216 upper-half nodes of a 32768-point Fourier grid. The outer coefficient product was strictly positive. [Kanako record for row 14712](../verification/gamma-14712.json)

For \(n=15105\), the certificate at \(t=-35747/50000\), with Fourier radius \(167/20\), bounds the centered Laguerre ratio by \(0.5\pm0.0357\) uniformly over \(\kappa=4107\pm10^{-8}\). The product in the denominator is strictly positive. [Kanako record for row 15105](../verification/gamma-15105.json)

For \(n=15733\), the certified centered Laguerre ratio over \(\kappa=7138\pm10^{-8}\) at \(t=-125713/200000\) lies in \(0.08\pm0.00286\), with strictly positive denominator. The sufficient ratio bound is \(1/10\). The 144-bit calculation used radii \(212/25,\ 7109/800\), 16384 Fourier points and 880 retained half-nodes. With shift 1697 and center \(-706\), the unmultiplied alias bound was below \(3\cdot10^{-180}\). [Kanako record for row 15733](../verification/gamma-15733.json)

For \(n=16769\), at the rational mark \(t=-11/20\), the [streamed Fourier checker](check_smaller_fourier.py) evaluates the common positive multiple of \(R,\ R_t-cR,\ R_{tt}-2cR_t+c^2R\), for a fixed integer \(c\). Over the entire shape interval, the two outer factors have strictly positive product, and the certified upper bound for the squared middle factor divided by their product is below \(4/5\). Subtracting the product from the square leaves the sign of the original \(R_t^2-RR_{tt}\). Every real-rooted polynomial satisfies \(R_t^2-RR_{tt}\ge0\), as follows from its logarithmic derivative away from its zeros and by continuity at them. Hence the strict negative sign excludes every shape in the interval.

The computation used inner radius \(44/5\), outer radius \(769/80\), and \(262144\) Fourier grid points at 144-bit precision. It retained 5024 upper-half nodes, with shift \(2095\) and center \(c=-1302\). The directed ratio ball was \(0.77\pm0.00624\); the absolute unmultiplied alias bound was below \(2\cdot10^{-3992}\). Each discarded arc has its own enclosure below \(2^{-84}\) in the base normalization. The [Fourier proof](finite-shape-test.md) gives both remainders, and the [Kanako run](../verification/gamma-16769.json) records the three coefficient balls.

## The two real-rooted regions

The following explicit bounds apply to any positive row \(n\le18419\) at cutoff nine with \(d=\lfloor n/9\rfloor\ge1\). Define
\[
 b_n=\frac{1}{64d n^2(2d)!(d\,2^n)^{2d}},\qquad
 B_n=2(2d)!\left(d\,2^n n!\right)^{2d}.
\]
For \(0<\kappa\le b_n\), the row has \(d\) simple negative roots. Indeed, the scaled polynomial
\[
 \kappa^{n-1}R_{n,9}^{(\kappa)}(9!x/\kappa^8)
\]
converges coefficientwise at zero shape to \((n-1)!C_n(x)\), with the same degree. The circular-rod recurrence gives \(d\) distinct negative roots for \(C_n\). The phase-nine perturbation bound gives the displayed uniform \(b_n\) on taking its window endpoint \(M=n\). The change of mark has positive scale at every positive shape. [Circle-limit proof](../../phase-nine/ordered/strong-mixing.md) [Quantitative bound for the circle window](../../phase-nine/ordered/disconnected-shapes.md)

For \(\kappa\ge B_n\), all \(d\) zeros are again simple and negative. The ordinary prefix certificate in the proof of Proposition 1, “The first failure at threshold nine,” of the large-blocks paper establishes simplicity separately at every \(0\le n\le18419\). Its signed Graeffe/Kurtz tests imply distinct negative roots of the original row, since any surviving nonreal conjugate pair would remain nonreal or turn into a repeated zero. [Ordinary threshold-nine prefix proof](../../../papers/editions/large-blocks/large-blocks.tex)

To transfer that result to finite large shapes, set \(u=1/\kappa\) and write
\[
 U(u,t)=\sum_{\pi}t^{k_9(\pi)}\prod_{i=1}^{|\pi|-1}(1+iu),\qquad
 D(u)=\operatorname{Res}_t(U,\partial_t U).
\]
Then \(U(0,t)\) is the ordinary row and \(D(0)\) a nonzero integer. Coefficients of \(U\) are nonnegative integers. Their 1-norm equals \(U(1,1)=\sum_\pi |\pi|!\le T=2^n n!\), since an ordered partition is specified by sorting its blocks internally, reading off the resulting permutation and recording its cuts. Thus \(\|\partial_t U\|_1\le dT\) and the Sylvester determinant gives \(\|D\|_1\le(2d)!(dT)^{2d}\). For \(0\le u\le1/B_n\) the perturbation \(|D(u)-D(0)|\le u\|D\|_1\le1/2\). The leading and constant row coefficients stay positive. Continuity therefore preserves all the distinct negative roots through this interval.

## The two boundaries

At positive shapes the coefficients vary continuously, with fixed degree and positive leading and constant coefficients. Real-rootedness is closed relative to the positive shape axis. Having \(d\) distinct real roots is open there, for instance using disjoint real isolating intervals with opposite endpoint signs. For each row, the connected component of the complement of \(\mathcal H_{n,9}\) containing its certified shape is an open interval whose lower endpoint exceeds \(b_n\) and whose upper endpoint is below \(B_n\). Both endpoints belong to \(\mathcal H_{n,9}\), and simplicity at either one would give a neighborhood disjoint from the open component. Each therefore has a multiple root. All coefficients are positive in the original mark, placing every real zero strictly to the left of zero. The ordering of the excluded and included regions already separates two components of \(\mathcal H_{n,9}\); the exact total number of its components remains open.

Both boundary shapes and their multiple marks are real algebraic numbers. Indeed the reciprocals of the boundary shapes are roots of the nonzero integer polynomial \(D(u)\) above, having degree at most \((2d-1)(n-1)\) by the Sylvester formula. At any such root \(u_0\), \(U(u_0,t)\) has algebraic coefficients, positive leading coefficient, and its multiple marks solve \(U=\partial_t U=0\).

In row 15733 a separate calculation proves four distinct transverse double-root parameters, all strictly inside the nonreal locus by additional marking tests on their entire shape intervals. Together with the two full-real boundary shapes above this forces at least six distinct positive critical shapes. The number of real-rooted components is at least two. [Certified folds, second markers and box proof](small-row-folds.md)
