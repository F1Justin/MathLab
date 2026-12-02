# A finite real-rooted pencil at the emergence of the extra tag roots

Let \(r=j-1,\ n=jN+s,\ 0\le s<j,\ m=\lfloor e/r\rfloor\), and assume \(m\ge j,\ n\ge2e+2rj\). For the actual marked row at positive activity \(\eta\downarrow0\), every new high root of scale \(\eta^{-j}\) is controlled by a simple negative root of an explicit finite polynomial. Its adjacent high row is an Euler derivative and strictly interlaces it. This conclusion at the high scale needs no large-order or log-mesh estimate. If the two ordinary rows already have their strict directed interlacing, the full two actual rows have simple negative strictly interlacing roots for all sufficiently small positive \(\eta\), with the size of this starting interval allowed to depend on the two rows.

Put \(k_0=(-s)\bmod j,\ d=\lfloor(m-k_0)/j\rfloor,\ i_0=(s+k_0)/j\), and let
\[
 a_k=\frac{e!}{(e-rk)!(r!)^k k!},\qquad
 b_k=a_k\,\frac{(n-rk)!}{(j!)^{(n-rk)/j}((n-rk)/j)!}
                 \quad(k\equiv k_0\bmod j).
\]
The finite high polynomial, after its forced origin monomial is removed, is
\[
                  F(y)=\sum_{\ell=0}^d b_{k_0+j\ell}y^\ell .
\]
Indeed take \(t=\eta^{-j}y\) and divide the eligible-block expansion by \(t^N\eta^{-s}\). For a given \(k\) its top term has power \(\eta^{(s+k)\bmod j}\) and all lower ordinary coefficients have extra positive powers of \(\eta^j\). Thus the limit away from zero is \(y^{i_0}F(y)\). At the same scale the relation \(k a_k=\binom er a_{k-1}^{(e-r)}\) identifies the nonzero lower roots with those of \(k_0F+j y F'\), removing any forced zero. Both row-wise normalization scalars are positive up to fixed nonzero powers of \(y\).

## The finite multiplier

For a degree bound \(d\ge1\) and \(\alpha>d-1,\ \beta-\alpha>d-1\), coefficientwise multiplication by \(\alpha_{\underline\ell}/\beta_{\underline\ell}\) preserves negative real-rootedness. The test polynomial \(\sum_\ell\binom d\ell(\alpha_{\underline\ell}/\beta_{\underline\ell})y^\ell\), when reversed and divided by its new constant coefficient, is
\[
 {}_2F_1(-d,\beta-d+1;\alpha-d+1;-y).
\]
This is the degree-\(d\) Jacobi polynomial in the coordinate \(-y\in(0,1)\), with weight \(z^{\alpha-d}(1-z)^{\beta-\alpha-d}\). Rodrigues' formula and \(d\) integrations by parts give orthogonality to all lower-degree polynomials with this positive integrable weight, so it has \(d\) simple zeros in that interval.

For clarity, a test polynomial \(Q(y)=\sum_\ell\binom d\ell q_\ell y^\ell\) with negative roots gives the multiplier \(q_\ell\) on all positive-coefficient negative-rooted inputs of degree \(d\). Its symmetric multiaffine polarization \(\sum q_\ell e_\ell(z_1,\ldots,z_d)\) is nonzero when all variables have positive imaginary part. One proof successively splits a remaining diagonal variable \(z\) of degree bound \(p\) by \(P\mapsto P+(w-z)\partial_zP/p\); tracking monomials yields exactly the indicated polarization. With the other variables in the upper half-plane, the zeros \(\zeta_i\) of \(P(z)\) are below or on the real line. At \(\operatorname{Im}z>0\), Cauchy–Schwarz gives \(\operatorname{Im}(P/P')\ge\operatorname{Im}(z)/p\) from \(P'/P=\sum_i(z-\zeta_i)^{-1}\). Thus no inserted variable \(w\) in the upper half-plane can cause a zero; a constant slice is unchanged. For an input \(\prod_i(1+c_i y)\), \(c_i>0\), specialize \(z_i=c_i y\) and use reality and positivity of coefficients. This proves the multiplier claim.

For \(F\), normalize the coefficient at \(\ell=0\) to one and omit positive geometric factors. Put \(A_i=(e-rk_0-i)/(rj)\), \(B_i=(n-rk_0-i)/(rj)\) for \(0\le i<rj\), and \(b_0'=(n-rk_0)/j\). The coefficient at \(\ell\) is the product
\[
 \frac{\prod_{i=0}^{rj-1}(A_i)_{\underline\ell}}
      {\prod_{i=0}^{rj-1}(B_i)_{\underline\ell}}\,
 \frac{\prod_{i=0}^{r-1}((b_0'-i)/r)_{\underline\ell}}
      {\prod_{i=1}^{j}((k_0+i)/j)^{\overline\ell}} .
\]
The \(r\) numerator factors in the second quotient cancel the \(B_{ji}\)'s. Exactly one \(A_i=d\); exactly one rising parameter equals 1. Use these to form \(\binom d\ell\). Pair the remaining \(rj-r\) large falling denominators with distinct remaining \(A_i\)'s. Every \(A_i>d-1\), and the difference of any remaining large and small parameter exceeds \(d-1\) by \(n\ge2e+2rj\). These pairs are the finite multipliers just proved. The remaining reciprocal rising factors and \(r-1\) unpaired falling factors preserve negative real roots by the [coefficientwise Rolle argument](growing-tags.md). Keep one unpaired falling factor to the end: with parameter \(>d-1\), that argument places one simple root in each successive gap after each input linear factor, including repeated input factors. Thus \(F\) has strictly negative simple roots. A constant \(F\) has the empty list. At its roots the numerator of the adjacent Euler polynomial has the strict derivative sign. The function \(k_0+j y F'/F\) is strictly increasing between its negative poles, and when \(k_0=0\) its forced zero at zero is removed. This proves the asserted high interlacing.

For \(s>0\) one further root occurs at the intermediate scale \(t=z\eta^{-(j-s)}\). After division by \(t^N\) the only surviving terms are the positive leading coefficient of \(P_{n,j}\) and \(b_{k_0}z\): a term of index \(i=\lfloor(s+k)/j\rfloor\ge1\) has power \(s(i-1)+[(s+k)\bmod j]\), zero only for \(i=1,k=k_0\). Hence this root is simple negative. At \(s=0\) there is no intermediate root. The lower residue is \(s+1\bmod j\); when both intermediate roots occur, the upper one has the larger absolute scale by one power of \(1/\eta\). The bounded roots converge to the two ordinary rows. All limiting nonzero roots on their own scales are simple by the arguments above, so Rouché and conjugation give one simple real root at each. The upper degree is \(N+\lfloor(s+m)/j\rfloor\), and the high, intermediate, and ordinary counts exhaust it. The same is true of the lower row of degree one less. The Euler orientation at the high end, the ordered intermediate scales, and the ordinary directed order give strict interlacing of the complete rows. For the cases with smaller fixed \(e\) the [fixed-tag theorem](fixed-tags-all-thresholds.md) supplies the needed large-order start.
