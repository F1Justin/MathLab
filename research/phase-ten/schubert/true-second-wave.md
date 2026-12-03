# Both true half-waves for the two long Schubert columns

For every rank, every pair \(1\le H\le K<n\), and every positive Jacobi node \(r=\cos\theta\) with
\[
                              K\theta\le2\pi,
\]
all present mixed groups of \(1^p,2^q,H,K\) have their strict outward signs. This holds for arbitrary short columns and independent finite nonnegative weights. The spectral window includes the entire second half-wave without a restriction on the relative heights or on \(n/K\).

Put \(A_m=P_m^{(1,1)}/(m+1),\ u=\sin\theta,\ V_j=A_{n-j}/A_{n-1}\). The empty increment has the analytic proof below through \(k\theta\le124/25=4.96\). For \(\pi\le k\theta\le2\pi\), \(\theta\le1/4\), and node index at least four, the original raw marked pairs are all individually positive. The smallest of the three certified numerator lower bounds, after division by its mask multiplicity, is \(284423/1048576>0.2712\). For \(317/64\le k\theta\le2\pi\) the full empty increment is strictly positive at every \(1\le H<k\) under the same hypotheses. These deductions use the [integer enclosure proof and its actual lower bounds](../verification/true-second-wave-certificate.md).

To pass to entire groups, the [true first half-wave](true-first-half-wave.md) handles \(K\theta\le\pi\); the first three nodes and heights \(K\le25\) already have every full-group sign. At \(K\ge26\) we have \(\theta\le2\pi/26<1/4\). For all remaining second indices the two empty increment ranges overlap. Each marked increment is a sum of its admissible original pairs, with the first short mask beginning one row earlier than the other two. Induct on \(K\): for \(H<K\) add the positive increment to the prefix at \(K-1\); at \(H=K\) use \(Q_{K,K}=Q_{K-1,K}\). Groups without placements contribute zero. Single-column and short-column signs are inherited. The stated result gives a true node sign throughout the window; the whole-board root count in a fixed rank also uses the remaining nodes.

## A signed covariance at the true reverse wave

For fixed \(r\), if
\[
            A_k(r)\le A_{k-2}(r)\le A_{k-4}(r)\le\cdots ,
\]
then \(A_k-A_j A_{k-j}\le0\) at every \(0\le j\le k\). Indeed the normalized Gegenbauer product \(A_j A_{k-j}\) is a convex combination of the \(A_\ell\) with \(\ell\le k\) and \(\ell\equiv k\bmod 2\). To recall the positivity argument, realize these polynomials as the normalized zonal harmonics of the unit sphere in \(\mathbb R^5\). By the spherical harmonic addition formula each kernel \(A_m(v\cdot w)\) is a sum of products \(c f(v)\overline{f(w)}\) with positive constant \(c\). The product of the two kernels has this same form, using products of the two basis functions, so its integral operator has nonnegative quadratic form. Expand its univariate polynomial in the Gegenbauer basis. By orthogonality and the addition formula its eigenvalue on the degree-\(\ell\) harmonics equals its \(\ell\)-th expansion coefficient divided by the dimension of that space, for probability surface measure. Thus every coefficient is nonnegative. Evaluation at one gives sum one, while degree and parity give the indicated support.

The descending chain holds whenever \((k+1/2)\theta\le 51/10\). In fact the three-term recurrence and the [short-mask derivative identity](free-scaled-polynomials.md) give, for \(m\ge2\),
\[
 A_m-A_{m-2}=\frac{2m+1}{m-1}(A_m-r A_{m-1})
            =-\frac{2m+1}{4}u^2 B_{m-2},\qquad
 B_l=P_l^{(2,2)}(r)/P_l^{(2,2)}(1).
\]
The [positive dilation formula](positive-bessel-dilations.md) for \(B_{m-2}\) involves \(g_{3/2}(x)=-4g'(x)/x\) only at \(0\le x\le(m+1/2)\theta\), with \(g=2J_1(x)/x\). The identity follows by differentiating the semicircle Fourier integral and integrating by parts. This function is positive through \(51/10\) by the explicit alternating lower bound on \(B(v)\) in the [first Bessel-derivative sign proof](free-outer-decorated-pairs.md). The endpoint at zero has value one.

The numerator of the true empty increment is
\[
 r\Delta_{H,k}
    =\sum_{j=1}^{H}A_j V_j+
       V_k\sum_{j=1}^{H}(A_k-A_j A_{k-j}).
\]
The first sum is strictly positive by the [all-height single-column theorem](../../phase-nine/schubert/all-heights.md). Consequently a descending chain and \(V_k\le0\) suffice for the strict increment at every first height. This sign criterion applies at any node and any angular scale at which its two hypotheses hold.

## Locating the finite sign change

For index at least four and \(\theta\le1/4\), the [angular bracket](positive-bessel-dilations.md) gives \(n\theta\ge\sqrt{(17\pi/4)^2-1.101}-3\theta/2>12.9\). Write \(t=k\theta\). The [variation bound](true-first-half-wave.md) gives
\[
 u V_j=\gamma_j(\sin s+e_j),\qquad
 1\le\gamma_j\le(1-s/12.9)^{-3/2},\qquad
 |e_j|\le{\eta(s)\over1-\eta(s)},\qquad
 \eta(s)={0.759s\over(12.9-s)^2},
 \quad s=j\theta.
\]
Here \(3\theta/(4u)<0.759\). For \(3.2\le t\le3.5\), \(\sin t<-0.05\) and \(|e_k|<0.032\). For \(3.5\le t\le4.96\), \(\sin t<-0.35\) and \(|e_k|<0.064\). Both intervals give \(V_k<0\). Since \(t+\theta/2<5.1\), the descending chain proves the increment.

It remains to cross \(\pi\le t\le3.2\). Throughout this range \(uV_k\le0.042\) and every \(\pi\le s\le3.2\) has \(uV_j>-0.14\), since \(\gamma_j<1.54,\ |e_j|<0.027\). Every \(s\le3.2\) has \(0<A_j\le1\): in its dilation all arguments are at most \(3.2+3/8=3.575\), and the alternating lower bound \(1-x^2/8+x^4/192-x^6/9216\) decreases and is positive there. On \(s\le\pi\) the positive matching proof gives \(uV_j\ge\sin s\). The descending covariance has adverse contribution only when \(V_k>0\); the [semicircle bound](angular-two-cut.md) puts its absolute value after multiplication by \(u\) below \(0.021s\). For \(s\le1\) the retained first term is at least \([1-(1+3/8)^2/8](5/6)s>0.635s\). Hence every row is strictly positive if \(H\theta\le1\).

For \(H\theta>1\), multiply the whole numerator by \(u\theta\). Keeping just the positive first terms through \(\lfloor1/\theta\rfloor\) gives at least \(0.635(1-\theta)^2/2>0.178\). The covariance loss over every row up to \(H\) is at most \(0.021(3.2)(3.2+1/4)/2<0.116\), by summing the arithmetic progression. Adverse first terms can occur only on \(\pi<s\le3.2\); their loss is at most \(0.14(3.2-\pi+1/4)<0.044\). These leave a strict margin. The exact mixed diagonal identity and the [true first half-wave](true-first-half-wave.md) complete the full empty-group assertion.

## A convex combination of raised Jacobi polynomials

For arbitrary degrees \(j,d\ge1,\ k=j+d\) the covariance itself has the exact representation
\[
 {4(A_j A_d-A_k)\over jd(1-r^2)}
    =\sum_{q=0}^{\min(j,d)-1} w_q B_{k-2q-2}(r),
 \qquad w_q\ge0,\quad \sum_q w_q=1.                         \tag{1}
\]
The weights depend on the two degrees alone. In particular the normalized covariance lies between the minimum and maximum of the raised Jacobi entries of the indicated parity from \(|j-d|\) through \(k-2\). Its sign and size admit this local degree test even when the full sequence from degree zero is oscillatory.

Indeed write the original linearization as \(A_j A_d=\mathbb E A_L\). Orthogonality also gives \(L\ge |j-d|\), since \(A_{\min(j,d)}A_\ell\) has degree less than \(\max(j,d)\) for \(\ell<|j-d|\). Telescope \(A_L-A_k\) in steps of two using the exact adjacent difference. This proves (1) with
\[
                 w_q={2(k-2q)+1\over jd}\Pr(L\le k-2q-2).
\]
To check normalization differentiate the polynomial identity at one. From \(A_m'(1)=m(m+3)/4\) the derivative of \(A_k-A_j A_d\) at one is \(jd/2\). Each \(B_\ell(1)=1\), giving exactly \(\sum w_q=1\). Both sides of (1) take their continuous values at \(r=\pm1\).

The identity extends to **every real \(\lambda>0\)**. For integer or half-integer \(\lambda\) use the sphere in \(\mathbb R^{2\lambda+2}\) as above. For general positive \(\lambda\), the classical Gegenbauer product formula has strictly positive coefficients on precisely the same degree interval, and normalization at one again turns them into probabilities. [NIST Digital Library of Mathematical Functions, equation 18.18.22](https://dlmf.nist.gov/18.18.E22)

With \(A_m^{[\lambda]}=C_m^\lambda/C_m^\lambda(1)\), replace 4 by \(2\lambda+1\) and \(B_\ell\) by \(A_\ell^{[\lambda+1]}\) in (1). The degree-step identity used here follows from the Gegenbauer recurrence and derivative, or by matching their power series:
\[
 A_m^{[\lambda]}-A_{m-2}^{[\lambda]}
   =-{2(m+\lambda-1)\over2\lambda+1}(1-r^2) A_{m-2}^{[\lambda+1]} .
\]
The resulting weights are \(2(k-2q+\lambda-1)\Pr(L\le k-2q-2)/(jd)\). Since \((A_m^{[\lambda]})'(1)=m(m+2\lambda)/(2\lambda+1)\), they again sum to one.
