# Splitting the two saddle points at a half-integer block slope

Let \(r=W(n)\), \(Q=e^r/r\), and use \(P_{n,j},B\) and \(t=1+uQ/B(r)\) as in the [simple nonreal zero theorem](nonreal_zero_spacing.md). Suppose \(c=m+1/2>1\) is a fixed half-integer, \(j/r\to c\), and
\[
              \liminf_{n\to\infty}\left| j-cr-c+\frac1{c-1}\right|>0 .          \tag{1}
\]
Then at least \(b_c Q\) distinct simple nonreal zeros occur for all sufficiently large \(n\), with a positive absolute choice of \(b_c\) possible for each fixed \(c\). Their limiting line in the \(u\)-plane is \(\Re u=-\pi^2\), with density \(Q/\pi\) per unit length on a short segment around \(-\pi^2+i\). This includes \(j=\lfloor cr\rfloor\) for every half-integer \(c\ge5/2\), and \(j=\lfloor3r/2\rfloor-2\) for \(c=3/2\).

**Proof.** Put \(c_n=j/r\), \(\delta=j-cr\), \(\tau=2\pi\), \(\nu_n=1/(c_n-1)\) and \(V_h=i\tau h\). For \(c_n\) in a compact subinterval of \((1,\infty)\), the coefficient-contour action in the companion proof has the uniform expansion on every fixed complex disk
\[
 S(v,u)=\mu(e^v-v-1)+Q C(v,u)+(Q/r)E(v,u)+O(Q/r^2),\quad \mu=e^r,
\]
\[
 C=e^v v^2/2+u e^{c_n v},\qquad E=e^v(v^3/6+v^4/8)+u e^{c_n v}\nu_n v .
\]
For the extra marked term, give the excess \(k\ge0\) the weights \(p_k\) proportional to \(r^k j!/(j+k)!\). Its mean is \(\nu_n+O(1/r)\): relative to the unnormalized weights \(c_n^{-k}\), the product correction \(\prod_{a=1}^k(1+a/j)^{-1}\) differs from one in absolute value by at most \(k(k+1)/(2j)\). All fixed moments and a small exponential moment are uniformly bounded by a geometric series. Thus \(\sum p_k e^{kv/r}=1+\nu_n v/r+O(r^{-2})\) uniformly on each fixed disk. Multiplication by \(e^{c_n v}\) gives the asserted expansion. The Bell terms follow by expanding \(\exp(r e^{v/r})\); Cauchy's inequalities give the expansions of derivatives on smaller disks.

The true action at the saddle near \(V_h\), by the implicit function theorem and \(e^{V_h}=1\), equals
\[
 -\mu V_h+Q C(V_h,u)+(Q/r)\{E(V_h,u)-C_v(V_h,u)^2/2\}+O(Q/r^2).          \tag{2}
\]
In the correction term \(E-C_v^2/2\) one may pass to \(c_n\to c\) and \(\nu_n\to\nu=1/(c-1)\) with error \(o(1)\). Since \(e^{cV_{\pm1}}=-1\), the difference of these two limiting corrections for \(h=1,-1\), respectively, is
\[
              2i\tau\bigl[\tau^2/3+(c-\nu)u\bigr].
\]
Meanwhile the leading \(C\)-difference is exactly \(2iu\sin(\tau c_n)\). The logarithms of the Gaussian curvature factors differ in real part by \(O(1/r)\), negligible on the \(Q/r\) scale. For the resulting amplitudes \(a_+,a_-\), (2) therefore gives
\[
 \log|a_+/a_-|=-2(Q/r)\Im(u)\,[r\sin(\tau c_n)+\tau(c-\nu)]+o(Q/r).     \tag{3}
\]
If \(\delta\) stays bounded, the bracket is \(\tau(c-\nu-\delta)+o(1)\). If \(|\delta|\to\infty\), then \(\delta=o(r)\) and the bracket is \(-\tau\delta(1+o(1))\). Consequently on a fixed small disk with center \(-\pi^2+i\), (1) makes one of \(a_+,a_-\) exponentially smaller than the other by a factor tending to zero, uniformly on the disk. The winning sign \(s\in\{1,-1\}\) can depend on \(n\) and is the same throughout that disk. These bounds use \(Q/r\to\infty\).

The modes \(h=0,1,-1\) agree in leading real height on \(\Re u=-\pi^2\). All \(|h|\ge2\) have a uniform strict gap there and on a smaller disk: nonzero even indices have the same linear term as \(h=0\), and other odd indices have the same linear term as \(h=1\). Applying the contour bound and single-saddle Gaussian estimate of the companion theorem to all three intervals, then using (3), gives \(a_0+a_s+o(|a_0|+|a_s|)\) uniformly. With the same choices of logarithms,
\[
       (\log a_s-\log a_0+i s\tau\mu)/Q\longrightarrow -2u-2\pi^2
\]
locally uniformly with derivatives, whatever the winning sign. This coordinate maps a smaller disk onto a neighborhood of \(-2i\), and the odd imaginary lattice in it has spacing \(2\pi/Q\). The disk-by-disk Rouché argument of the companion proof gives a distinct simple zero at each lattice point up to \(o(1/Q)\), and no other nearby zeros. Dividing by the limiting slope of modulus two proves the stated spacing, density, and lower bound. \(\square\)
