# An explicit growing-degree range at the ordered point

Let \(d=\lfloor n/j\rfloor\ge2\) and \(B=d+2\). If
\[
         j\ge B^{100d^4},\qquad 0<\kappa\le1,\qquad
         \min(\kappa,1-\kappa)\le B^{-100d^4},                         \tag{1}
\]
then \(R_{n,j}^{(\kappa)}\) has \(d\) simple negative roots. In particular the conclusion holds at the ordered point \(\kappa=1\) along all sequences with \(d^4\log(d+2)=o(\log j)\). This includes \(j=\lceil n/(\log n)^{1/5}\rceil\), where both \(j\) and \(n/j\) tend to infinity. Schubr's two ordered asymptotic theorems apply to fixed \(j\) and to \(j\ge\delta n\), respectively. [Phase-nine audit of Schubr's edition](../../phase-nine/ordered/schubr-audit.md)

## A uniform discriminant on the closed strip

Set \(x=n/j\). On \(x\in[d,d+1]\), take the continuum polynomial from the [weighted-rod theorem](../../phase-nine/ordered/proportional-cutoffs.md) in the normalization
\[
   G_{a,x}(s)=d!\,x E_a(x,s)
      =d!\,x\sum_{k=0}^d (x-k)^{k+a-1}\frac{s^k}{k!},
   \qquad 0\le a\le1 .
\]
The entering term at \(x=d\) is zero since \(d\ge2\). The two endpoint shapes \(a=b\in\{0,1\}\) have integer polynomial coefficients in \(x\). At \(b=0,\ k=0\), the prefactor \(x\) cancels the power \(x^{-1}\). At either endpoint shape each coefficient has degree at most \(d+1\) and polynomial coefficient 1-norm at most \(B^{2d}\), from \(d!(1+k)^k\le B^{2d}\).

Write \(\mathfrak D_d\) for the integer degree-\(d\) polynomial discriminant as a polynomial in its coefficients. It is homogeneous of degree \(2d-2\), with coefficient 1-norm at most \((2d)!\,d^{2d}\le B^{6d}\). Indeed the Sylvester determinant of a polynomial and its derivative has at most \((2d-1)!\) signed products with scalar multipliers at most \(d^{2d-1}\). Dividing by the leading coefficient as a formal variable preserves the coefficient 1-norm. Let
\[
             D_b(x)=\mathfrak D_d(G_{b,x}).
\]
By the continuum theorem, \(D_b(x)>0\) for \(d<x\le d+1\). The degree at \(x=d\) drops by exactly one, with all \(d-1\) finite zeros simple. At a polynomial of degree \(d-1\) with leading coefficient \(A\ne0\), the degree-\(d\) discriminant specializes to \(A^2\mathfrak D_{d-1}\). This follows by adding \(\eta s^d\) and observing that the additional zero is asymptotic to \(-A/\eta\) in the Vandermonde formula. In degree one take \(\mathfrak D_1=1\). Thus \(D_b(d)>0\) as well.

We claim the completely numerical lower bound
\[
                 D_b(x)\ge B^{-60d^4}\quad (d\le x\le d+1).           \tag{2}
\]
The integer polynomial \(D_b\) has degree \(M\le(d+1)(2d-2)\le2d^2\), with coefficient 1-norm at most \(B^{10d^2}\) by substitution. Its endpoint values are positive integers. If \(D_b\) is constant there is nothing further to check. Otherwise each interior minimum is a positive root of the integer critical-value polynomial
\[
            A(y)=\operatorname{Res}_x(D_b(x)-y,D_b'(x)).
\]
This resultant is nonzero, since \(D_b'\) has only finitely many roots and none can solve the first polynomial for an indeterminate \(y\). The case of constant nonzero derivative has no interior minimum. The Sylvester determinant gives
\[
 \|A\|_1\le(2M)!\,(M B^{10d^2}+1)^{2M}\le B^{60d^4}.
\]
For the last inequality use \(2M\le4d^2\le B^4\) and \(M B^{10d^2}+1\le B^{11d^2}\). Remove any power of \(y\) from \(A\). At a root \(0<y\le1\) the nonzero integer constant coefficient then has magnitude at most \(y\|A\|_1\). This proves (2).

## Returning to finite rows

On the closed strip all coefficients of \(G_{a,x}\) and their first \(a\)-derivatives have absolute value at most \(B^{4d}\). For bases \(0<x-k\le1\) only the entering terms can occur and the exponent is at least one, so \(y^\gamma|\log y|\le1\) there for \(\gamma\ge1\). At base zero the derivative is zero. On the other terms use \(1\le x-k\le d+1\). The mean value theorem therefore bounds the coefficientwise displacement from \(G_{b,x}\) by \(B^{4d}|a-b|\).

Let \(c_k\) be the normalized, translated finite Gamma coefficients in the [phase-nine transfer inequality (1)](../../phase-nine/ordered/proportional-onset.md). Since \(2\le x<d+1\), that inequality gives
\[
   \max_k|d!\,x c_k-[s^k]G_{\kappa,x}|\le B^{40d}/j.
\]
Indeed its constant is \(L_{d+1}=10^5(1000(d+3)^2)^{d+3}\le B^{35d}\), and \(d!\,x\le B^{d+1}\). Under (1), choose the closer \(b=0\) or 1. Every coordinate of the straight segment joining \(G_{b,x}\) to the polynomial with coefficients \(d!\,x c_k\) stays within
\[
                    2B^{40d-100d^4}
\]
of its initial value and has magnitude at most \(B^{5d}\). On this box the sum of absolute first derivatives of \(\mathfrak D_d\) is bounded by
\[
        (2d-2) B^{6d}(B^{5d})^{2d-3}\le B^{20d^2},
\]
by the universal polynomial coefficient bound. The discriminant displacement is therefore less than \(\tfrac12 B^{-60d^4}\) for \(d\ge2\). By (2) no polynomial on the segment has a repeated projective root.

For \(x>d\), the segment starts with \(d\) finite simple real zeros and the leading coefficient is positive throughout. The number of real zeros stays \(d\). When \(x=d\), the start has \(d-1\) finite simple real zeros. Each persists on a short initial segment. Its remaining root there is real by conjugation and finite because the leading coefficient is strictly positive away from the starting endpoint. Simplicity along the rest of the segment gives all \(d\) real zeros of the finite polynomial. The phase-nine normalization is a positive multiple and an affine real change of mark. The original row has positive coefficients and a positive constant term, so its real zeros are negative.

The constants in (1) allow the entire strip, including integer \(n/j\), to be covered analytically. The theorem gives simple zeros in each individual row. It does not address interlacing between different finite rows.
