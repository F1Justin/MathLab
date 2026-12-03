# The sign of the canonical factor at the unit translate

For the ramp \(w(t)=2(1-t)\mathbf1_{[0,1]}(t)\), put \(F=\widehat w\), \(g=|F|\), and \(W=g^\vee\), with Fourier kernel \(e^{-it\xi}\). Then
\[
                 W(1)=W(-1)<-1/(64\pi).
\]
In particular the negative sign extends to an open neighborhood of both unit translates. We give the quadrature error bounds and the recorded directed-arithmetic certificate.

For \(x>0\), integration by parts yields
\[
 g(x)=\frac2{x^2}\sqrt{(x-\sin x)^2+(1-\cos x)^2},\qquad g(0)=1.
\]
The expression is positive on the real line. At positive \(x\) it differs from \(2/x\) by at most \(4/x^2\), using the reverse triangle inequality for the complex ramp transform. The cosine integral defining \(\pi W(1)\) converges. Its portion above \(X>0\) is bounded in absolute value by \(8/X\), since integration by parts bounds the tail of \(2\cos x/x\) by \(4/X\). The same decomposition shows that \(W\) is continuous away from zero.

We use the trapezoid rule on \([0,112]\) with step \(h=1/32\). Since \(g\le 1\), \(|g'|\le|F'|\le1/3\), it suffices to bound \(g''\). The differentiated norm gives \(|g''|\le |F''|+|F'|^2/g\), and \(|F''|\le1/6\). On \(0\le x\le4\), multiplying \(F(x)\) by \(e^{ix/3}\) and taking real parts bounds \(g(x)\ge1-x^2/36\ge5/9\), since the ramp variance is \(1/18\). On \(x\ge4\), \(g(x)\ge(2/x)(1-2/x)\ge1/x\), and integration by parts gives \(|F'(x)|\le1/x\) from the total variation one of \(t w(t)\). Hence \(|(g\cos)''|\le3\) everywhere. The sum of the elementary trapezoid error bounds is at most \(112h^2/4\).

The [certificate program](check_canonical_value_one.py) uses exact dyadic abscissae, rotating the sine and cosine by the degree-seven and degree-eight Taylor polynomials of the step. The Taylor remainders of these step values are bounded by \(h^9/9!\) and \(h^{10}/10!\). Each Horner polynomial contains at most twelve rounded operations on quantities of magnitude at most two. Their propagated absolute rounding errors are each below \(16\cdot2^{-52}\), since every nested error is multiplied by a factor at most one. Each rounded planar rotation uses a further two products and one addition per coordinate, and both computed coordinates have magnitude below \(1.001\), as checked at each step. Thus the Euclidean error per rotation against the exact orthogonal step is below \(2^{-44}\). Orthogonality bounds the accumulated error by \(3584\cdot2^{-44}<2^{-30}\), the pad used in the certificate. The code propagates all subsequent bounds outwards using adjacent binary64 values. For square roots it also verifies the inequalities after squaring the proposed endpoints with outward rounding.

The [saved execution](../verification/canonical-value-one.log) reports the trapezoid upper bound `-0x1.ea7f2a89a5fd6p-4`. Adding both errors gives the integral upper bound `-0x1.57b385944ed07p-6`, which is strictly below \(-1/64\). Division by \(\pi\) proves the assertion.
