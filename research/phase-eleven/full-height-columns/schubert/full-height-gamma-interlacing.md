# All-rank real-rootedness for weighted full-height Schubert boards

**Theorem.** At rank \(n\), let every column have height \(n-1\), with no bound on the number of columns. Give each selected-column set an arbitrary finite nonnegative weight shared by all its placements. Give the empty set weight one. The resulting weighted \(Z\)-polynomial has \(n\) simple negative zeros. More precisely, each feasible nonempty selected-column contribution to the gamma polynomial, after division by \(y\), strictly interlaces the empty-board gamma polynomial. Any nonzero nonnegative mixture of the stripped contributions has the same strict interlacing.

The earlier [individual selection theorem](selected-column-gamma-roots.md) identifies the exponential generating symbols of the coefficient multipliers. We bound the roots of all those symbols between two Laguerre rows, then transfer the bounds to the two endpoint contributions that interlace the empty board.

## The two Laguerre bounds

Put \(N=n-2\) and \(r=m-1\) for a nonempty selected set of size \(m\le n-1\). The symbol, up to a positive scalar, is \(G_r(-z)\), where
\[
   G_r(x)=\mathcal L_1^{\underline r}L_N^{(3)}(x),\qquad
   \mathcal L_a=-x\partial_x^2+(x-a-1)\partial_x.
\]
For \(a\in\{1,3\}\) the [Rodrigues calculation](selected-column-gamma-roots.md#the-symbol-of-a-selected-full-height-column-set) generalizes to
\[
 \mathcal L_a^{\underline r} f=(-1)^r x^{-a}e^x\partial_x^r\left(x^{a+r}e^{-x}f^{(r)}(x)\right).
 \tag{1}
\]
It follows by evaluating both sides on \(L_j^{(a)}\), where both multiply by \(j^{\underline r}\).

For a polynomial with simple positive zeros \(u_j\), the zeros of its derivative between consecutive \(u_j\) are characterized by \(\sum_j(x-u_j)^{-1}=0\). They increase coordinatewise when the \(u_j\) increase coordinatewise, by implicit differentiation along the straight interpolation of the ordered zero arrays. For \(x^p e^{-x}f(x)\), \(p>0\), the positive zeros of the derivative instead solve
\[
                         \frac p x+\sum_j\frac{1}{x-u_j}=1 .
\]
There is one solution in every gap between successive positive zeros, one before the first and one after the last. With no positive zeros there is one solution at \(p\). The left side decreases strictly in each gap and increases when either \(p\) or any \(u_j\) increases. Thus these ordered solutions are monotone in both the existing positive zeros and \(p\). This applies at every derivative in (1), since the zero at zero loses exactly one in multiplicity at each step.

Write \(a_1<\cdots<a_N\) and \(b_1<\cdots<b_N\) for the positive zeros of \(L_N^{(1)}\) and \(L_N^{(3)}\), respectively. They satisfy
\[
                   a_1<b_1<a_2<b_2<\cdots<a_N<b_N.
\tag{2}
\]
For a short verification, the Laguerre contiguous identities give at any zero \(u\) of \(L_N^{(1)}\)
\[
 uL_N^{(3)}(u)=(u+2)L_N^{(2)}(u)=-(u+2)(L_N^{(1)})'(u).
\]
Indeed \(xL_N^{(a+1)}=(N+a+1)L_N^{(a)}-(N+1)L_{N+1}^{(a)}\), and \(L_{N+1}^{(2)}=L_{N+1}^{(1)}+L_N^{(2)}\). The derivative relation supplies the last equality. These signs, the sign at infinity and the degree give (2). For \(N=0\) the root arrays are empty. [Laguerre contiguous relations](https://dlmf.nist.gov/18.9)

In (1) with \(a=1\), replace the input \(L_N^{(3)}\) by \(L_N^{(1)}\). Its input roots move to the left by (2), and every differentiation preserves that weak order. The resulting eigenpolynomial is \(N^{\underline r}L_N^{(1)}\). For the upper bound, keep the input \(L_N^{(3)}\) and replace \(a=1\) by \(a=3\). The extra two zeros at zero raise the parameter \(p\) at each differentiation and move the positive roots to the right. The resulting eigenpolynomial is \(N^{\underline r}L_N^{(3)}\). Thus the \(j\)-th positive zero of every \(G_r\) lies in \([a_j,b_j]\).

## Monotonicity of the coefficient multiplier

A nonnegative diagonal multiplier \(T\) preserving real-rootedness and acting on both constants and linear terms by positive factors preserves coordinatewise weak ordering of negative root arrays of fixed degree, whenever its image has a fixed positive degree. To prove this it suffices to vary one root. Write its input as \((x+s)f(x)\), with \(s>0\) and \(f\) monic with negative roots. Let \(A=T(xf)\) and \(B=T(f)\). Both are real-rooted and \(A(0)=0<B(0)\), \(A'(0)>0\). The quotient \(A/B\) cannot have real values in the upper half-plane. Otherwise a nontrivial real linear combination \(A-cB=T((x-c)f)\) would have a nonreal zero. Nontriviality follows from their values at zero. The quotient has positive derivative at zero, so its imaginary part is positive throughout the upper half-plane. On the real line this gives \(A'B-AB'\ge0\), also at poles by continuity of the polynomial expression.

At a simple zero \(u(s)\) of \(A+sB\), implicit differentiation now gives \(u'(s)=-B(u)/(A+sB)'(u)\le0\). With distinct fixed roots of \(f\), the input has simple roots except at finitely many \(s\). The image is then simple by the open-map argument for diagonal maps in the relevant coefficient spaces, since all multipliers through the degree of the image are nonzero. Root continuity passes through the exceptional parameters, and a limit handles repeated fixed roots. This proves the comparison for the multiplier used below.

Apply it to the diagonal factors \(q!\binom{N-q}{q}\). Their exponential generating symbol is the Chebyshev polynomial \(C_N(z)=\sum_q\binom{N-q}{q}z^q\) with negative roots, so they preserve real-rootedness. Applied to the symbol of any selection they give exactly the stripped gamma contribution of that selection. The root bounds from (2), after reflecting the symbols in zero, therefore survive in the gamma variable. Every stripped contribution has its ordered roots between the corresponding roots of the two endpoint contributions, for \(m=1\) and \(m=n-1\). The constant-degree case \(N\le1\) needs no comparison.

## Signs on the empty board

Let \(\Gamma_{n,m}(y)\) denote the gamma contribution of one specified full-height set of size \(m\), with \(m=0\) the empty board. For the endpoint \(m=n-1\), every interior time is positive. Deleting the first up step and the last down step gives \(\Gamma_{n,n-1}(y)/y=\Gamma_{n-2,0}(y)\). These two empty-board degrees interlace after passing to the variable \(x^2\) in their symmetric Jacobi representation. In detail, \(A_n(x)=x^n\Gamma_{n,0}((x^2-1)/(4x^2))\). For even and odd ranks separately the reduced Jacobi rows after removal of their common parity factor are consecutive orthogonal polynomials in \(x^2\). Their zeros strictly alternate, and the displayed change of variable is strictly increasing in \(x^2\).

For \(m=1\), at a positive zero \(x\) of \(A_n=A_n^{(1)}\) the [full one-column formula](two-full-columns-row-extension.md#full-column-summation-and-the-last-row) gives \(x^n\Gamma_{n,1}(y)=-(n+1)A_n^{(2)}(x)\). Raising the Gegenbauer parameter expresses \(A_n^{(2)}(x)\) at this node as a strictly positive multiple of \(xA_n'(x)\). Therefore \(\Gamma_{n,1}(y)/y\) has the strict alternating signs of \(A_n'\) at these nodes. Its degree is one less than that of \(\Gamma_{n,0}\). This proves strict interlacing for the other endpoint.

Both endpoint contributions thus place their \(j\)-th root in the same open gap of \(\Gamma_{n,0}\). The coordinatewise bounds put every stripped contribution in these same gaps. They all have positive leading coefficients. Their values at each empty-board root have the same strict sign, so the signs persist in any nonzero nonnegative mixture. Restoring the factor \(y\) changes all these signs. The mixture plus the empty board takes opposite signs on successive empty-board roots, is negative at the largest such root, and has constant term one. The gap count gives exactly \(\lfloor n/2\rfloor\) simple negative gamma roots. With no nonzero selection the empty board is itself real-rooted by Jacobi orthogonality. Rank one has \(Z=1+t\). Finally, each negative gamma root gives two distinct negative roots under \(y=t/(1+t)^2\), and odd rank adds the simple root \(t=-1\). ∎
