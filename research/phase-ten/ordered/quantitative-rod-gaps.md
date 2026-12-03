# Quantitative separation in the hard-rod flow

**Theorem.** Set \(d=\lfloor n/j\rfloor\ge2,\ B=d+2\). If
\[
                         j\ge B^{32d^3},                             \tag{1}
\]
then for every \(0<\kappa\le1\) the entire Gamma row \(R_{n,j}^{(\kappa)}\) has \(d\) simple negative zeros. In particular, \(d^3\log(d+2)=o(\log j)\) suffices even when \(d\to\infty\). An example is \(j=\lceil n/(\log n)^{1/4}\rceil\).

An [integrated reciprocal proof](reciprocal-rod-gaps.md) gives the stronger sufficient bound \(j\ge B^{40d^2}\) for the same shape interval.

The argument quantifies the repeated-root propagation in the [continuum hard-rod theorem](../../phase-nine/ordered/proportional-cutoffs.md). For every \(0\le a\le1\), every \(x\in[d,d+1]\), write
\[
 Y_a(x,s)=1+\sum_{1\le k<x}x^{1-a}(x-k)^{a+k-1}\frac{s^k}{k!}
         =\prod_{i=1}^d(1+\lambda_i s),\qquad
 \lambda_1\ge\cdots\ge\lambda_d\ge0 .
\]
At \(x=d\), include \(\lambda_d=0\) to represent the one lost degree. The continuum theorem gives the factorization and simplicity. We prove the uniform gap
\[
                      \lambda_i-\lambda_{i+1}\ge B^{-12d^2}
                      \qquad(1\le i<d).                             \tag{2}
\]

## Size and propagation

For all \(1<v\le d+1\), the \(k\)-th coefficient of \(Y_a(v,s)\) is at most \(v^k/k!\), since \(k+a-1\ge0\) for \(k\ge1\). Thus \(\lambda_1\le [s]Y_a(x,s)\le d+1\). On the closed strip the coefficient of \(s^{d-1}\) is at least \(1/(d-1)!\), since \(x-d+1\ge1,\ x^{1-a}\ge1\). Each product of \(d-1\) factors in the \((d-1)\)-st elementary symmetric function of the \(\lambda_i\)'s is at most \((d+1)^{d-2}\lambda_{d-1}\). It follows that \(\lambda_{d-1}\ge1/T\) where \(T=B^{2d}\).

Suppose the gap \(\eta=\lambda_i-\lambda_{i+1}\) is smaller than \(1/(2T)\). Then \(\lambda_{i+1}\ge1/(2T)\), and the two corresponding finite zeros lie in \([-2T,-1/(d+1)]\) at distance at most \(2T^2\eta\). Take \(s_0=-1/\lambda_i\). At each \(1<v<x\) with \(x-v\le1\) the continuum interlacing theorem places a zero of \(Y_a(v,\cdot)\) between those two roots. The coefficient estimate gives
\[
  |\partial_sY_a(v,s)|\le d^2(2T(d+1))^d\le B^{4d^2}
  \quad (|s|\le2T).
\]
Consequently
\[
         |Y_a(v,s_0)|\le2T^2\eta B^{4d^2}
         \quad(1<v<x,\ x-v\le1).                                  \tag{3}
\]

There is a closed interval \(I\subset(x-1,x)\) of length \(1/4\) in one integer band \(z+[1/8,7/8]\), \(z\in\{d-1,d\}\). For \(x-d\ge1/2\) take \(I=d+[1/8,3/8]\). Otherwise take \(I=d-1+[5/8,7/8]\). Put \(F_i(v)=Y_a(v-i,s_0)\) on \(I\). For \(i=0,\ldots,z-1\) the delay equation gives
\[
 F_i'(v)= s_0 w_a(v-i) F_{i+1}(v),\qquad
 w_a(y)=\frac{y+a-1}{y}\left(\frac{y-1}{y}\right)^{a-1}\ge1/9
 \quad(y\ge1+1/8).
\]
All these intervals avoid the integer boundaries, including the initial jump at \(a=0\). The terminal function \(F_z\) is identically 1, since its lengths lie strictly between zero and one.

Start with \(2^z\) equally spaced points in \(I\), with separation at least \(\Delta=2^{-d-2}\). If the values of \(F_i\) at the current even number of points have magnitude at most \(M_i\), apply the mean value theorem between consecutively paired points. It produces half as many points, with \(|F_{i+1}|\le18M_i/(|s_0|\Delta)\). The new points are again separated by at least \(\Delta\), because one old gap was left between each two pairs. After \(z\) steps the surviving value is 1. Since \(|s_0|\ge1/(d+1)\),
\[
 \sup_{v\in I}|Y_a(v,s_0)|\ge [72(d+1)2^d]^{-z}
                         \ge B^{-4d^2}.                             \tag{4}
\]
Here \(72(d+1)2^d\le B^{d+5}\) and \(z(d+5)\le4d^2\). Combining (3) and (4) yields (2). A gap at least \(1/(2T)\) already exceeds the bound. This proves (2), also for the gap to the zero inverse root at \(x=d\).

## Uniform separators for the finite polynomial

Consider the monic reciprocal polynomial \(P(v)=v^dY_a(x,-1/v)=\prod_i(v-\lambda_i)\). At every midpoint \(v_i=(\lambda_i+\lambda_{i+1})/2\) we have \(0<v_i\le d+1\) and
\[
             |P(v_i)|\ge (B^{-12d^2}/2)^d\ge B^{-13d^3}.
\]
Let \(c_k\) be the translated normalized finite coefficients in the [phase-nine transfer inequality (1)](../../phase-nine/ordered/proportional-onset.md), and set \(a=\kappa,\ x=n/j\). Because \(x<d+1\), that inequality with \(D=d+1\) gives
\[
    \max_k |x^{1-a}c_k-[s^k]Y_a(x,s)|\le B^{36d}/j.
\]
Indeed \(L_{d+1}=10^5(1000(d+3)^2)^{d+3}\le B^{35d}\) and \(x^{1-a}\le B\). At the \(d-1\) midpoints the resulting error of the finite reciprocal polynomial is bounded by \(B^{38d}/j\), strictly less than the displayed margin under (1). All signs between consecutive roots therefore persist. The leading coefficient of the finite reciprocal polynomial is positive, so the two exterior signs at infinity agree as well. These \(d\) sign changes give \(d\) distinct finite real roots. Its constant coefficient is nonzero because the finite row has degree \(d\), including when \(n=jd\). Reciprocation and the real affine change of mark yield \(d\) simple real roots of the original Gamma row, all negative by positivity of its coefficients and constant term.
