# All-rank gamma roots for each selected full-height column count

Fix \(n\ge2\) and \(1\le m\le n-1\). In the Motzkin–rook formula, take the contribution of one specified set of \(m\) full-height columns. Its gamma polynomial divided by the mandatory factor \(y\) has degree \(\lfloor n/2\rfloor-1\), with simple negative zeros. The result holds for every admissible selection size, including sizes growing with the rank.

The same conclusion holds for a mixture of the nonempty selected-column contributions, with nonnegative size weights \(a_m\) and some \(a_m>0\) for \(m\le n-1\), whenever \(\sum_{m\ge1}a_m z^{m-1}\) is a polynomial with all its zeros in \([-1,0]\). In particular, require one designated full-height column to be selected and give the other full-height columns optional independent weights in \(\{0\}\cup[1,\infty)\). Their total nonempty gamma contribution divided by \(y\) has simple negative zeros under this rule.

There is also an interlacing statement for the Motzkin paths with a prescribed number \(h\ge1\) of positive interior times. Strip the factor \(y\) from their gamma polynomial. For fixed \(h\) and every \(n\ge h+1\), the stripped polynomials at ranks \(n,n+1\) have alternating negative zeros with strict inequalities whenever both have zeros. Their degrees may agree. [Positive-time count](../../../phase-ten/schubert/full-columns-total-positivity.md)

## Factorization of the coefficients

Let \(\Gamma_{n,h}^{\mathrm{time}}(y)\) count excursions of length \(n\) with exactly \(h\) positive interior times by the number of up steps. The [positive-time distribution](../../../phase-ten/schubert/full-columns-total-positivity.md#distribution-of-positive-interior-times) gives
\[
 [y^{q+1}]\,\Gamma_{n,h}^{\mathrm{time}}(y)
   =(n-h)\binom{n-2-q}{q}\frac{\binom{h-1}{q}}{q+1}\quad(q\ge0).
 \tag{1}
\]
Indeed, the total number of excursions with \(q+1\) up steps is \(\binom n{2q+2}\mathrm{Cat}_{q+1}\), and the conditional probability of \(h\) positive times is \((n-h)\binom{h-1}{q}/\binom n{q+2}\). The product simplifies to (1).

Write \(C_N(y)=\sum_{q\ge0}\binom{N-q}{q}y^q\). It satisfies \(C_0=C_1=1\) and \(C_N=C_{N-1}+yC_{N-2}\). Its zeros are \(-1/[4\cos^2(j\pi/(N+1))]\) for \(1\le j\le\lfloor N/2\rfloor\), as follows from the Chebyshev recurrence. They are strictly negative and simple, and the zeros for consecutive \(N\) alternate.

For a multiplier \(a_q\), write \(T_a\) for the operator on polynomials that replaces the coefficient at \(y^q\) by its product with \(a_q\). The symbol \(\sum a_q z^q/q!\) of the multipliers \(a_q=\binom{h-1}{q}/(q+1)\) is \(L_{h-1}^{(1)}(-z)/h\). Since all its zeros are negative, the Pólya–Schur theorem makes \(T_a\) a real-rootedness preserver. Thus (1) is \(\Gamma_{n,h}^{\mathrm{time}}/[(n-h)y]=T_a C_{n-2}\). [Laguerre orthogonality](https://dlmf.nist.gov/18.3) · [Pólya–Schur criterion](https://arxiv.org/pdf/1210.7151#page=4)

## The symbol of a selected full-height column set

With \(h\) positive times, the specified column set has \(\binom{h}{m}\) placements. Consequently its gamma polynomial divided by \(y\) is \(T_b C_{n-2}\) with symbol
\[
 \begin{aligned}
 \Phi_{n,m}(z)=\sum_{q\ge0} b_q\frac{z^q}{q!}
 &=\sum_{h=1}^{n-1}(n-h)\frac{\binom hm}{h}L_{h-1}^{(1)}(-z)\\
 &=\frac1{m!}\left[\mathcal L^{\underline{m-1}} L_{n-2}^{(3)}(x)\right]_{x=-z},\qquad
 \mathcal L=-x\frac{d^2}{dx^2}+(x-2)\frac{d}{dx}.
 \end{aligned} \tag{2}
\]
Here \(\mathcal L^{\underline r}=\mathcal L(\mathcal L-1)\cdots(\mathcal L-r+1)\). To see the last equality, use \(\binom hm/h=\binom{h-1}{m-1}/m\) and the eigenvalue equation \(\mathcal L L_j^{(1)}=jL_j^{(1)}\). The sum \(\sum_{j=0}^{n-2}(n-1-j)L_j^{(1)}(x)\) is \(L_{n-2}^{(3)}(x)\) by two summations of the Laguerre generating series. [Generating series](https://dlmf.nist.gov/18.12) · [Differential equation](https://dlmf.nist.gov/18.8)

For any polynomial \(f\) and integer \(r\ge0\), Rodrigues' formula gives
\[
 \mathcal L^{\underline r} f
  =(-1)^r x^{-1}e^x\frac{d^r}{dx^r}
       \left(x^{r+1}e^{-x}f^{(r)}(x)\right).
 \tag{3}
\]
For example, on \(L_j^{(1)}\) the derivative is \((-1)^r L_{j-r}^{(1+r)}\) for \(j\ge r\). Rodrigues' formula evaluates the remaining derivative as \(j^{\underline r} L_j^{(1)}\) after multiplication by the displayed prefactor. Both sides vanish for \(j<r\), so the formula holds on a basis.

For \(f=L_{n-2}^{(3)}\) and \(r=m-1\), the derivative \(f^{(r)}\) has \(n-2-r\) simple positive zeros. Before the final \(r\) derivatives in (3), the function has these positive zeros, a zero of order \(r+1\) at zero and vanishes at positive infinity. At each differentiation Rolle's theorem adds one positive zero, using the gap from zero to the first positive zero, the gaps between successive positive zeros and the interval from the last zero to infinity. When there are no positive zeros, apply Rolle's argument to the interval from zero to infinity. Each derivative is \(e^{-x}\) times a polynomial of degree \(n-1\), whose degree follows from its leading term. Counting the zero at zero proves that all positive zeros obtained in this way are simple and exhaust the degree. After the \(r\) derivatives, division by \(x\) removes the remaining zero at zero, leaving \(n-2\) simple positive zeros in (3). Thus (2) is a polynomial with negative zeros, so \(T_b\) is a Pólya–Schur multiplier.

For the mixture, the Laguerre coefficient at index \(j\) in (2) is multiplied by \(\lambda_j=\sum_{r\ge0}(a_{r+1}/(r+1))\binom jr\). In the Brändén–Ottergren criterion for the \(L_j^{(1)}\) basis the binomial coefficient \(\binom{r+1}{r}\) cancels the denominator \(r+1\), leaving exactly the polynomial \(\sum_{r\ge0}a_{r+1}z^r\). The assumed root interval therefore makes the Laguerre-diagonal map preserve real-rootedness. Applied to \(L_{n-2}^{(3)}\) and reflected in \(x\), its image is the exponential generating symbol of the mixture. By (1) that symbol has positive coefficients throughout its degree range, so its real zeros are negative. It is a Pólya–Schur multiplier. In the designated-column example, the criterion polynomial is \(\prod_{w_\ell>0}(1+w_\ell z)\), because \(m-1\) other columns can accompany the designated one. [Brändén–Ottergren, Theorem 1.1](https://arxiv.org/abs/1210.7151)

## Simplicity and consecutive ranks

For a fixed degree \(d\), the real-rooted polynomials of degree exactly \(d\) with simple roots are open in the coefficient space. A diagonal map that preserves real-rootedness and has nonzero entries on all degrees up to the output degree is open onto that output coefficient space. Its image of a simple polynomial therefore cannot have a repeated root. For \(b_q\), (2) has strictly positive coefficients through degree \(n-2\) by (1) and the summand from \(h=n-1\). All coefficients of \(C_{n-2}\) in its degree range are positive as well. This proves the degree and simplicity claimed for \(T_b C_{n-2}\), and positivity of the coefficients makes every root negative.

For fixed \(h\), use the same \(T_a\) on \(C_{n-2}\) and \(C_{n-1}\). Every nonzero real linear combination of the two Chebyshev polynomials is real-rooted with simple zeros, allowing a drop of degree. Indeed their roots strictly alternate with none shared, and the usual sign count at the roots of one polynomial and at the ends of the real axis exhausts the degree. After applying \(T_a\), every such combination is real-rooted and every nonzero image is simple by the open-map argument in the degree of that input. When both images have positive degree they cannot be proportional: both have constant term one and their coefficients of \(y\) differ by \((h-1)/2>0\). A common zero would allow a nonzero combination whose derivative vanishes there, contradicting simplicity. Thus the two images strictly alternate when nonconstant, by the real linear combination criterion for interlacing. The cases with a constant row have at most one root altogether because the degrees differ by at most one. ∎
