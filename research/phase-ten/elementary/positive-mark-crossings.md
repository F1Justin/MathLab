# Zero-mark crossings at large positive activity

Fix \(j\ge4,\ r=j-1,\ e\ge r,\ m=\lfloor e/r\rfloor\). For all sufficiently large \(n\), exactly \(m\) positive activities make zero a root of the actual marked row \(U_{n,e,\eta}(t)\). They are simple as zeros of \(\eta\mapsto U_{n,e,\eta}(0)\). With \(0<\lambda_1<\cdots<\lambda_m\) the moduli of the simple roots of the matching polynomial \(J_e\), these activities satisfy
\[
             \frac{\eta_i(n)}{n^{r-1}}\longrightarrow
                     \frac{\lambda_i}{(r-1)!}.                          \tag{1}
\]
Between the first and the second, the third and the fourth, and so on, \(U(0)<0\). The last such interval extends to infinity for odd \(m\). Throughout each interval the actual polynomial has a positive real root strictly below one. Thus loss of negativity occurs on a definite larger scale than the [bounded-density interlacing theorem](bounded-density-tags.md). For \(m\ge2\), (1) determines the zero-mark crossings and the sign at zero; simplicity in the mark variable at each crossing is a separate question.

In fact, for \(r\le e<2r\) all roots stay simple, real and strictly increasing throughout \(0<\eta<\infty\) whenever the ordinary directed interlacing of \(P_n,P_{n-r}\) holds with simple negative roots. In particular this applies to all sufficiently large \(n\) at the fixed threshold. Exactly one root crosses zero, at
\[
                  \eta_*=\frac{P_n(0)}{\binom er P_{n-r}(0)}.           \tag{2}
\]
All roots are negative for \(0<\eta<\eta_*\). One is zero at \(\eta_*\), and for \(\eta>\eta_*\) there is one positive root in \((0,1)\) and every other root is negative.

## The constant term in the activity

Write \(P_n=P_{n,j}\) and \(a_k=(e)_{\underline{rk}}/((r!)^k k!)\). The exact eligible-block identity gives \(U_{n,e,\eta}(0)=\sum_{k=0}^m(-\eta)^k a_k P_{n-rk}(0)\). Here \(P_v(0)=v![z^v]\exp S(z)\), \(S(z)=\sum_{i=1}^r z^i/i!\). For fixed nonnegative \(k\),
\[
         \frac{P_{n-rk}(0)}{P_n(0)}
               \sim\left(\frac{(r-1)!}{n^{r-1}}\right)^k.               \tag{3}
\]
To prove it choose \(u>0\) with \(uS'(u)=n\), so \(u^r\sim(r-1)!n\). The variance \(\sigma^2=(u\,d/du)^2S(u)\sim rn\). On the circle \(|z|=u\), the Cauchy integral for the coefficient at \(n-h\) has angular integrand, after taking out \(e^{S(u)}u^{-(n-h)}\),
\[
              \exp\{S(ue^{i\theta})-S(u)-in\theta\}\,e^{ih\theta}.
 \]
For \(|\theta|\le n^{-2/5}\), the exponent in braces is \(-\sigma^2\theta^2/2+O_r(n|\theta|^3)\); for fixed \(h\) the last factor tends uniformly to one there. This arc therefore contributes \((1+o(1))\sqrt{2\pi}/\sigma\) before division by \(2\pi\). Outside arcs of radius \(n^{-2/5}\) about \(2\pi l/r\), the \(r\)th term alone bounds the modulus by \(e^{-c_r n^{1/5}}\). On every other arc centered at \(2\pi l/r\) the \((r-1)\)st term bounds it by \(e^{-c_r n^{(r-1)/r}}\), since \(r\) and \(r-1\) are coprime. Thus the coefficient ratio at \(n-h,n\) is \((1+o(1))u^h\). Taking \(h=rk\) and restoring the factorials gives (3).

It follows coefficientwise in \(\lambda\) that \(U_{n,e,\lambda n^{r-1}}(0)/P_n(0)\to J_e(-(r-1)!\lambda)\). The limit has degree \(m\) and simple positive roots by the matching-polynomial theorem. Small disjoint sign-changing intervals around them give \(m\) simple positive roots for all large \(n\), exhausting the actual degree. Their limiting positions give (1). The value at zero activity is positive. At every activity \(U(1)=P_n(1)>0\), so a negative constant term forces a mark in \((0,1)\). [Matching polynomial and simple roots](mixed-high-sections.md) · [Eligible-block expansion](fixed-tags-all-thresholds.md)

## One possible eligible block

For \(m=1\), put \(L=P_{n-r}\). Then \(U/L=P_n/L+\eta\binom er(t-1)\). In the ordinary orientation \(P_n/L\) has strictly negative residues at every zero of \(L\). Its polynomial part has degree at most one and nonnegative slope. Indeed the degrees differ by at most one, and at equal degree the ordinary lower roots start to the left of the upper ones. Thus \(U/L\) is strictly increasing on each component of the complement of its poles, with derivative at least \(\eta\binom er>0\). It runs from \(-\infty\) to \(+\infty\) on each component, including both unbounded ones by its positive slope at infinity. This produces exactly one simple root per interval and none at a pole. Since \(U(1)/L(1)>0\), the last root is below one. Its position relative to zero is given by (2), while the other intervals lie in the negative half-line. Implicit differentiation gives \(dt_i/d\eta=\binom er(1-t_i)/(U/L)'(t_i)>0\), also after the last root crosses zero. [Ordinary orientation](fixed-tags-all-thresholds.md)
