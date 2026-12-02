# At the small-activity edge every eligible-set size is allowed

Fix integers \(j\ge3,\ r=j-1,\ r\le e\le n\). Write \(n=jN+s\), \(0\le s<j\), \(k_0=(-s)\bmod j\), \(m=\lfloor e/r\rfloor\). Suppose \(m\ge k_0\) and set \(d=\lfloor(m-k_0)/j\rfloor\). The high polynomial of the actual marked partition row is
\[
 F_{n,e}(y)=\sum_{a=0}^{d}b_{k_0+ja}^{(n,e)}y^a,\qquad
 b_k^{(n,e)}=\frac{e!}{(e-rk)!(r!)^k k!}
 \frac{(n-rk)!}{(j!)^{(n-rk)/j}((n-rk)/j)!}.
\]
For **every** eligible-set size, \(F_{n,e}\) has \(d\) simple negative zeros. If \(d\ge2\), the logarithms of successive root moduli are separated by at least \(\pi/(d+1)\). Deleting a single eligible label gives a strictly interlacing finite section whenever the two sections are nonempty and nonconstant. The conclusions hold at \(e=n\). When \(m<k_0\) the high section has no terms and there are no roots at this scale.

## A finite deletion recurrence

At fixed \(n\) and every common index \(k\), one has \(e b_k^{(n,e-1)}=(e-rk)b_k^{(n,e)}\), including the vanishing top term in a degree drop. With \(\Theta=y\,d/dy\), this gives
\[
 eF_{n,e-1}=(e-rk_0-rj\Theta)F_{n,e}.                         \tag{1}
\]
The parameter \((e-rk_0)/(rj)\) lies in \([d,d+1)\). For a degree-\(d\) polynomial \(P\) with simple negative roots \(z_1<\cdots<z_d\), the values of \((c-\Theta)P\) at \(z_i\) are \(-z_iP'(z_i)\). For \(c>d\) there is one root in \(({-\infty},z_1)\) and one in each internal gap. For \(c=d\) the internal gaps give all \(d-1\) roots. The constant stays positive when \(d\ge1\). Thus (1) propagates simplicity and gives the stated interlacing at each deletion.

The starting row \(e=n\) is particularly simple. Its coefficient contains no factor \((n-rk)!\) after cancellation. Put \(B=(n-rk_0)/j\). Up to positive dilation and a common positive constant, its degree-\(a\) coefficient is
\[
 \frac{\prod_{i=0}^{r-1}((B-i)/r)_{\underline a}}
      {\prod_{h=1}^{j}((k_0+h)/j)^{\overline a}}.
\]
One numerator parameter is \(d=\lfloor B/r\rfloor\) and one denominator parameter is 1. They give \(\binom da\). Every other falling parameter exceeds \(d-1\) and every rising parameter is positive. Each of those operations preserves negative real roots. A remaining falling parameter (there are \(r-1\ge1\)) gives simple roots by the coefficientwise Rolle argument. This proves the assertion on real zeros independently of any separation of \(e\) from \(n\). [Coefficientwise Rolle proof](fixed-tags-all-thresholds.md)

## The separation bound at the actual degree

The direct coefficient argument yields a bound in terms of \(d=d(n,e)\) even when many labels have been deleted. Put \(D_*=rj\), and define
\[
 A_i=(e-rk_0-i)/D_*,\qquad B_i=(n-rk_0-i)/D_*,\qquad 0\le i<D_*.
\]
In the factorial expansion of \(F_{n,e}\), the additional \(r\) falling factors cancel precisely the denominators \((B_{jh})_{\underline a}\), \(0\le h<r\). The surviving large denominator indexed by \(i\) pairs with \(A_b\), where \(b\) is the least nonnegative residue of \(i-(n-e)\) modulo \(D_*\). These indices are distinct. Then
\[
 L_i=B_i-A_b=(n-e+b-i)/D_*\in\mathbb Z_{\ge0}.
\]
Indeed the numerator is a multiple of \(D_*\) strictly greater than \(-D_*\). The unique integer \(B_i\) was among the cancellations, since \(j\mid n-rk_0\). Matching equal fractional parts therefore leaves the integer \(A=d\) available for the rising parameter 1. This gives the binomial factor \(\binom da\), leaving \(r-1\) unpaired falling and \(j-1\) reciprocal rising operations. [Full factorial expansion](exact-first-activity.md)

Each paired operation has coefficient multiplier
\[
 \frac{(A_b)_{\underline a}}{(A_b+L_i)_{\underline a}}
   =\prod_{h=1}^{L_i}\frac{A_b+h-a}{A_b+h}.
\]
Each factor acts as a positive multiple of \(c-\Theta\) with \(c=A_b+h>d\). It preserves real-rootedness also for mixed-sign inputs of degree at most \(d\). For a degree-\(p\) input, reversal changes this operator into \((c-p)+\Theta\). For \(\alpha>0\), Rolle applied to \(|y|^\alpha P(y)\) between zero and the first positive root and on every subsequent positive gap supplies one root of \((\alpha+\Theta)P\) per positive input root. Applying the same argument on the negative half-line counts the negative roots. A density argument includes multiplicities, zeros at the origin and degree drops.

Choose one of the unpaired falling parameters \(A_b=d+\gamma\) first. Since \(|\gamma|<1\), its transform of \((1+y)^d\) is reciprocal to a generalized Laguerre polynomial. In the coordinate \(v=\log|y|\), after removal of the first derivative its potential is
\[
 (d+(\gamma+1)/2)e^v-e^{2v}/4-\gamma^2/4\le(d+1)^2 .
\]
The Dirichlet inequality between consecutive zeros gives spacing at least \(\pi/(d+1)\). Each remaining operation commutes with positive dilations and preserves all real-rooted polynomials of degree at most \(d\), by the preceding argument or the coefficientwise Rolle lemma. Apply it to the pencil of the current polynomial and its dilation by \(1<\lambda<\exp(\pi/(d+1))\). All real combinations of the outputs remain real-rooted. The quotient of the two outputs then maps the upper half-plane into one half-plane, forcing weak interlacing on the real axis and preserving the lower mesh bound. Equivalently one may use the dilation-pencil lemma directly. This proves the logarithmic separation at the final degree. [Laguerre calculation and dilation-pencil lemma](growing-tags.md)

## Consequence for the actual two rows

The upper high roots at \(t=\eta^{-j}y\) and the lower high roots are governed by \(F_{n,e}\) and \(k_0 F_{n,e}+j\Theta F_{n,e}\), respectively, after forced factors at zero are removed. Their nonzero roots strictly alternate because \((yF'/F)'=\sum_i(-z_i)/(y-z_i)^2>0\). For \(0<s<j\) the intermediate upper root exists precisely when \(m\ge k_0\), in which case its scale is \(\eta^{-(j-s)}\); it is the zero of a positive constant plus a positive multiple of the rescaled mark. When \(m<k_0\) there is no degree beyond the ordinary one. The lower row obeys the same count with \(n,e\) replaced by \(n-r,e-r\). The full upper degree \(\lfloor(n+m)/j\rfloor\) exceeds the lower one by exactly one. The ordered intermediate scales and the strict ordinary ordering now give strict interlacing at all sufficiently small positive activities whenever the two ordinary rows have simple negative roots in the directed interlacing order. This includes the case \(m<j\): a present high section is then constant, and only the ordinary and intermediate orders need to be merged. When \(e=r\), the lower row is ordinary. [Scale limits and orientation](exact-first-activity.md)

For fixed \(j\ge4\), the previously established eventual ordinary interlacing gives this starting interval for **every** \(r\le e\le n\) at each sufficiently large \(n\). Its size can depend on \(n,e\). Formula (1) applies to the finite high polynomials with marked activity approaching zero. Its simplicity and separation alone do not specify a uniform positive activity interval.
