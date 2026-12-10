# Strict root motion under full-height Schubert column weights

**Theorem.** At any rank \(n\ge2\), consider a Schubert board consisting of an arbitrary finite number of full-height columns, with nonnegative independent column weights. Each gamma root has strictly positive derivative with respect to any column weight, with the right derivative at zero. In the \(Z\)-variable every root in \((-1,0)\) strictly increases and every root below \(-1\) strictly decreases. The central root at odd rank is \(-1\).

More generally, let \(a_m,b_m\) be two nonnegative sequences of total weights at each selection size \(0\le m\le n-1\), with \(a_0=b_0=1\). The same strict motion holds from \(a\) to \(b\) if they differ and \(a_m b_k-a_k b_m\ge0\) whenever \(m<k\). The result follows from a strict, coordinatewise ordering by selection size within each empty-board root gap.

## Moving the selected-set roots

Let \(\Gamma_{n,m}\) be the gamma contribution of one specified set of \(m\) full-height columns. For \(m\ge1\) write \(D_m=\Gamma_{n,m}/y\), and put \(N=n-2,\ r=m-1\). The [selected-set formula](selected-column-gamma-roots.md#the-symbol-of-a-selected-full-height-column-set) gives \(D_m\), up to a positive scalar, by applying the diagonal multiplier with factors \(j!\binom{N-j}{j}\) to \(G_r(-y)\), where \(G_r=\mathcal L_1^{\underline r}L_N^{(3)}\) and \(\mathcal L_1=-x\partial_x^2+(x-2)\partial_x\).

Set \(f_r=L_{N-r}^{(r+3)}\) and define
\[
 {\cal K}_r f=x^{-1}e^x\partial_x^r(x^{r+1}e^{-x}f).
\]
The Rodrigues identity and \( (L_N^{(3)})^{(r)}=(-1)^r f_r\) give \(G_r={\cal K}_r f_r\). For \(r<N\), the Laguerre differential equation gives
\[
 \partial_x\big(x^{r+2}e^{-x}f_r'(x)\big)
 =-x^{r+1}e^{-x}\big((N-r)f_r(x)+2f_r'(x)\big).
\]
Using \(f_{r+1}=-f_r'\), this becomes
\[
             G_{r+1}=(N-r){\cal K}_r\left(f_r+\frac{2}{N-r}f_r'\right).
\]
Writing \(u_j\) for the roots of \(f_r\), the ratio \((f_r+\frac{2}{N-r}f_r')/f_r\) is \(1+\frac{2}{N-r}\sum_j(x-u_j)^{-1}\). It decreases strictly in each root gap and has a unique zero strictly to the left of each successive \(u_j\). The leftmost is positive because the value at zero is \(1-2/(r+4)>0\). These are all roots of the tilted polynomial. Thus each of its positive roots is strictly smaller than the corresponding positive root of \(f_r\).

For polynomials with strictly ordered, positive roots, differentiation of \(x^p e^{-x}f(x)\) for \(p>0\) preserves strict coordinatewise comparisons between the positive root arrays. Each new root is the unique solution in its gap to
\[
                            \frac p x+\sum_j\frac1{x-u_j}=1 .
\]
Each solution is strictly increasing in every \(u_j\), by implicitly differentiating along their ordered interpolation. Iterating the rule for the \(r\) derivatives in \({\cal K}_r\) shows that the roots of \(G_{r+1}\) move strictly left relative to \(G_r\). Reflection \(x=-y\) gives strict motion to the right in \(G_r(-y)\).

The Chebyshev diagonal multiplier preserves coordinatewise weak order of negative root arrays by the [full-height comparison](full-height-gamma-interlacing.md#monotonicity-of-the-coefficient-multiplier). Strict order gives strict motion whenever the output has positive degree. Indeed, scale the older negative root array by a factor \(\lambda<1\) sufficiently close to one so that the scaled array still precedes the newer array coordinatewise. A diagonal multiplier commutes with this dilation and scales all its output roots by \(\lambda\). The output roots are negative, so the resulting weak comparison gives a strict one with the original output.

It follows that each root of \(D_m\) strictly increases with \(m\). Since every \(D_m\) has exactly one root in each successive gap of \(\Gamma_{n,0}\), for \(m<k\) the two root arrays strictly alternate, with the \(D_m\) root to the left in each gap. [Common gap theorem](full-height-gamma-interlacing.md#signs-on-the-empty-board)

## Motion of the whole polynomial

Write \(F_0=\Gamma_{n,0}\) and \(F_m=yD_m\) for \(m\ge1\). All have the same degree and positive leading coefficient. For \(m<k\) the residues of \(D_k/D_m\) at the roots of \(D_m\) are negative. Its derivative is strictly positive away from the poles when \(D_m\) is nonconstant, so \(D_k'D_m-D_kD_m'>0\) everywhere on the real line, including at these simple poles by evaluating the polynomial expression there. For constant \(D_m,D_k\) this expression is zero. Multiplication of both polynomials by \(y\) multiplies this expression by \(y^2\). The same negative-residue argument for \(F_m/F_0\) gives \(F_m'F_0-F_mF_0'>0\) for all real \(y\) and every \(m\ge1\), since the roots of \(F_m\) are in the successive gaps of \(F_0\) with its last root at zero.

Let \(F=\sum_m a_m F_m\) and \(E=\sum_m b_m F_m\). Then
\[
 E'F-EF'=\sum_{m<k}(a_m b_k-a_k b_m)(F_k'F_m-F_kF_m') .
\]
All terms are nonnegative for \(y<0\). Because \(a_0=b_0=1\) and the weights differ, there is a strict term from \((0,k)\) for some \(k\). At the \(j\)-th root \(\rho_j\) of \(F\), the strict inequality is \(-E(\rho_j)F'(\rho_j)>0\). Both arrays have one root in each of the same ordered gaps from \(F_0\), using the left endpoints if all nonempty weights vanish. Thus this sign places the corresponding \(E\)-root strictly to the right of \(\rho_j\). This argument also covers ranks two and three, when every \(D_m\) is constant.

For independent weights increase one weight from \(u\) to \(v>u\), and let \(c_m\) be the elementary symmetric polynomials in the remaining weights, with \(c_{-1}=0\). Then \(a_m=c_m+u c_{m-1}\), \(b_m=c_m+v c_{m-1}\), and
\[
                  a_m b_k-a_k b_m=(v-u)(c_m c_{k-1}-c_k c_{m-1})\ge0 .
\]
The elementary symmetric coefficients have contiguous positive support from index zero and decreasing successive ratios by Newton's inequalities. This gives the weak signs, and the pair \((0,1)\) is strict. Since the entire gamma polynomial \(F\) is affine in the adjusted weight \(u\), dividing this Wronskian by \(v-u\) gives \((\partial_u F)'F-(\partial_u F)F'>0\) on \(y<0\). At a root \(\rho\), divide by \(F'(\rho)^2\) to obtain \(\partial_u\rho>0\). At \(u=0\) the same expression gives the right derivative. The change \(y=t/(1+t)^2\) is increasing on \((-1,0)\) and decreasing on \((-\infty,-1)\), giving the motion of both reciprocal \(Z\)-root branches. At odd rank the simple root at \(-1\) comes from the parity factor. ∎
