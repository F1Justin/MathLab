# Real powers of the terminal disk kernel

The [terminal disk integral](all-cardinality-disk.md) defines \(L_\kappa(X)\) for real \(\kappa\ge0\), by replacing the power \(k\) of the squared disk radius by \(\kappa\). At the integers this agrees with the Schubert cardinality primitive. More generally, substituting \(\binom{\kappa}{m}\) in the signed simplex expansion gives this same integral. Indeed for \(\kappa>0\) the generalized binomial coefficients are absolutely summable: past \(m>\kappa\) their successive absolute ratio is \((m-\kappa)/(m+1)\), giving \(O_\kappa(m^{-1-\kappa})\) by the logarithm of the product. In the proof of the disk representation each scalar factor \((4up)^m\) is at most one. Absolute convergence justifies summing to \((1-4up)^\kappa\) in the same nonnegative integrable base measure.

For every \(X>0\) and every real \(\kappa\ge0\) one has \(0<\Im L_\kappa(X)<4\). If \(\kappa=0\) or \(\kappa\ge1/2\), one also has \(\Re L_\kappa(X)>0\) and \(\Im L_\kappa(X)\le 3+2/\pi\). The threshold \(1/2\) is sharp for the radial real-part test used in this proof.

For a nonnegative symmetric profile \(P(s)=P(1-s)\) on \([0,1]\) which is decreasing on \([0,1/2]\), its level sets are the two end intervals \([0,b]\cup[1-b,1]\), allowing \(b=1/2\) for a full layer. Put \(z=yb,\ w=y(1-b)\). Direct integration on these intervals gives
\[
 y^2\!\int_{[0,b]\cup[1-b,1]} (1-s)\sin(ys)\,ds
    =(1-\cos z)(w+\sin w)+(1+\cos w)(z-\sin z).                 \tag{1}
\]
For example, write the left weight \(1-s=(1-b)+(b-s)\); the weight on the right is a translate of \(b-s\). The rectangle contributes \(w(1-\cos z)\), and the pair of triangles contributes the other three terms. Both products in (1) are nonnegative at every \(y>0,\ 0<b\le1/2\). When \(b=1/2\) the right side simplifies to \(y-\sin y>0\). Thus every nonzero constant layer gives a strictly positive integral. For any fixed \(y>0\), the exceptional \(b\in(0,1/2)\) at which both products vanish are isolated. With \(P(s)=[1-4a s(1-s)]^\kappa\), \(0\le a\le1\), either \(P=1\) or \(P\) is continuous and strictly decreasing on the left open half. In the latter case its layer measure assigns a positive mass to an open range where (1) is positive. Hence \(\Im T_{a,\kappa}(y)>0\) in every case. The angular disk average proves the full assertion about the imaginary sign and also replaces the Fourier-block argument for integer \(k\).

For the real part, put \(v=1-2s\), \(B=1-a+av^2\). On \(0<s<1/2\),
\[
 (B^\kappa)''=8a\kappa B^{\kappa-2}
           [1-a+(2\kappa-1)a v^2].
\]
It is nonnegative at \(\kappa\ge1/2\). At \(a=1,\kappa=1/2\) the function is linear on each half. For every such convex profile, \(-P'\) is nonnegative and decreasing on \((0,1/2)\), with finite one-sided endpoint values. The nonconstant Fourier coefficients satisfy
\[
 p_m=\frac1{\pi m}\int_0^{1/2}(-P'(s))\sin(2\pi m s)\,ds\ge0
              \qquad(m\ge1).
\]
This follows by decomposing \(-P'\) into initial-interval layers: each layer's sine integral is nonnegative. The same representation bounds the integral by \(2|P'(0+)|/(2\pi m)\), so the Fourier series is absolutely convergent. The constant coefficient is positive. The nonnegative shifted Fejér real parts \(\Re T(y+2\pi m)=(1-\cos(y+2\pi m))/(y+2\pi m)^2\) give \(\Re T_{a,\kappa}(y)>0\) off the discrete resonances, with the removable value of the summand at zero. Integration in the disk angle yields strict \(\Re L_\kappa(X)>0\). The bound on the imaginary part uses only this convexity: \(-[(1-s)P(s)]'\) is nonnegative decreasing on the left half, and \(P\) is below its endpoint chord on the right half. The [one-dimensional variation bound](all-cardinality-disk.md) applies without a change in its constants. At exponent zero use \(P=1\).

For \(0<\kappa<1/2\) the radial real expression is actually negative for \(a=1\) and every \(y=4\pi j,\ j\ge1\). Its doubled value, by symmetry and \(v=|1-2s|\), is
\[
 2\Re T_{1,\kappa}(4\pi j)=\int_0^1 v^{2\kappa}\cos(2\pi jv)\,dv
  =-\frac{2\kappa}{2\pi j}\int_0^1 v^{2\kappa-1}\sin(2\pi jv)\,dv<0.
\]
On each positive half-period the decreasing weight strictly exceeds its translate to the following negative half-period. Angular integration in the actual \(L_\kappa\) retains a separate sign question in this open parameter interval.

For \(0<\kappa\le1/2\), put \(Q=1-P\), \(p=P(1/2)\). Since \(Q\) is symmetric and increases from zero to \(1-p\) on the left half, \(\int_0^1(1-s)|Q'|=1-p\), also when its derivative has an integrable cusp. Thus the total variation of \((1-s)Q\) is at most \(\int Q+1-p\). Concavity of the square root gives
\[
 P(s)\ge\sqrt{1-a+a(1-2s)^2}\ge1-a+a|1-2s|,
              \qquad \int_0^1Q\,ds\le a/2.
\]
Integration by parts subtracting the unweighted triangle yields
\[
 y\Im T_{a,\kappa}(y)\le 1-\sin(y)/y +a/2+1-(1-a)^\kappa .
\]
Here \(\sin y/y\ge-1/4\): up to \(\pi\) it is nonnegative, from \(\pi\) to \(4\) use \(\sin y\ge\pi-y\ge-y/4\), and beyond 4 use \(\sin y\ge-1\). In the disk integral \(a=\cos^2\theta\), the angular averages of \(a\) and \(|\sin\theta|\) are \(1/2\) and \(2/\pi\), and \((1-a)^\kappa\ge|\sin\theta|\). Cancelling the factor \(a\) against \(y=2Xa\) therefore gives the uniform complementary inequality
\[
                \Im L_\kappa(X)\le5-4/\pi<4 .
\]
