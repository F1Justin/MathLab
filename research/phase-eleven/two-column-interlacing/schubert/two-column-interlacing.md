# Adjacent Schubert interlacing uniformly over two-column heights

**Theorem.** There exists an absolute integer \(N\) such that the following holds for every \(n\ge N\). Take two Ferrers columns of any heights \(1\le H\le K<n\) and any admissible last-row extension. Give every nonempty selected-column set an arbitrary finite nonnegative weight, shared across its placements and between the rows, with the empty selection of weight one. The two adjacent \(Z\)-polynomials have simple negative zeros and strictly interlace. The polynomial \([Z_{n+1}(t)-(1+t)Z_n(t)]/t\) strictly interlaces \(Z_n\).

The heights can vary arbitrarily with the rank, including on both boundary faces. The rank floor is existential. At unit weights this proves Alexandersson's row-extension property for boards of two columns at all sufficiently large ranks. [Original question](https://www.symmetricfunctions.com/schubertMatroidZ.htm)

## The middle Bessel band

Use \(T,X,Y,s,t\) and the scalar \(P(s,t)\) from the [outer-angle proof](outer-angle-separation.md). In this section \(T\ge20\). Put \(U=T-5/2\) and \(m(s)=\min(s,1)\). The interval certificate on \(20\le T\le192\) proves
\[
 P(s,t)\ge
 \begin{cases}
 \tfrac12 m(s),& 0<s\le t\le U,\\
 -\tfrac32 m(s),& U\le t\le T,\quad 0<s\le t .
 \end{cases}                                                        \tag{1}
\]
The same inequalities on the diagonal give the bounds on \(A(s)\).

For a singleton of height \(X\le U\) the integral is positive directly. For \(X>U\) it is at least \((U-1/2)/2-15/4>0\). Pairs with \(Y\le U\) also have an immediate lower bound. For \(Y>U\) and \(X\le U\), integrate (1) in \(t\) first. The normalized lower bound, after dividing by \(\int_0^X m(s)ds\), is at least
\[
 \frac12\left(\frac U2-\frac12\right)-\frac{15}{4}\ \ge\ \frac38 .
\]
Here the \(m\)-weighted mean of \(s\) increases with the upper endpoint \(X\), and at \(X=U\) it is at most \(U/2+1/2\). For \(X>U\), keep the whole lower triangle and bound the reflected loss by enlarging \(X,Y\) to \(T\). The result is at least
\[
 \frac12\left(\frac{U^2}{2}-\frac U2+\frac16\right)
       -\frac{15}{4}\left(T-\frac54-\frac12\right)>0 .
\]
At \(T=20\) this is \(23/6\), and it increases thereafter. These bounds retain strict positivity after normalization by \(\int_0^X (Y-s)m(s)ds\) for pairs and by \(\int_0^X m(s)ds\) for singletons. Since \(m(s)\ge s/T\), they cover both zero-height boundary limits of the Schubert scaling.

## Checking the pointwise bounds

The functional \(\lambda\) from the outer proof satisfies \(T^{-3/2}\|\lambda\|\le1.8\) at \(T\ge20\), by the same energy comparison, using \(\beta\le3/40\) and \(\|W(T)\|\ge1.48T^{-3/2}\). The denominator has
\[
 T^3\Omega=E(T)-\frac32Tg(T)^2
 \ \ge\ \frac8\pi V(T)-\frac{(3/2)(1.6)^2}{T^2 V(T)}
 \ >\ 2.53 .
\]
For \(0\le s\le1\), the short-transfer argument of the outer proof gives \(|q(s)-\psi(s)|\le5s/T\). In that argument use \(T-s\ge19\), \(\beta+\beta^2|\lambda_2a|\le1.85/T\), and the error \(9s/[T(T-s)]\) in the rotating coordinates. The latter follows from \(\|(f(T),f'(T))\|\le1.602\), \(T^{-3/2}\|\lambda\|\le1.8\), \(e^\eta-1\le2\eta\) and \(\|M_{T-s}^{-1}\|<1.08\). Since \(|\psi(s)|\le6/5\), \(\gamma<1.081\), and \((\gamma-1)/(s/T)<1.71\), the bound follows. Thus \(A(s)/s\ge31/16-5/T\) through \(s=1\).

The checker uses boxes in the coordinates \((T,s,c)\), where \(c=T-t\). It splits at \(s=1\) and \(c=5/2\), and clips boxes by \(0\le s\le t\le T\). The interval enclosures for \(g,g'\) use Arb Bessel values at rational midpoints. For the radius of the enclosure it uses the derivative estimates
\[
 |g'|\le\min(1/2,\|W\|),\quad
 |g''|\le\min(1/4,(1+3/x)\|W\|),\quad
 |g'''|\le\min(1/4,(1+3/x+12/x^2)\|W\|).
\]
At the origin the first bounds come from the semicircle integral. The other bounds follow from the differential equation. The energy and Fourier bounds on \(\|W\|\) decrease with the left endpoint.

When \(s\le1\), avoid subtracting two close interval evaluations by writing
\[
 \frac{C(s,t)}s=\int_0^1g'(t-sv)\,dv+\frac{1-g(s)}s g(t-s).
\]
The integral differs from \(g'(t-s/2)\) by at most \(\frac{s^2}{24}\sup_{[t-s,t]}|g'''|\). The scalar multiplying \(g(t-s)\) is between \(s/8-s^3/192\) and \(s/8\), also by continuity at zero. Multiply the resulting enclosure by \(\Omega q(t)\) and compare its upper endpoint to the lower bound on \((31/16-5/T-\nu)\Omega\), where \(\nu=1/2\) or \(-3/2\) is the requested bound in (1). When \(s\ge1\), compare the upper endpoint of
\[
            \Omega\{g(s)q(s)+C(s,t)q(t)\}
\]
with the lower bound on \((1-\nu)\Omega\). A triangle-inequality bound from the energy envelope can also accept such a box. Any unchecked box is bisected. A completed run covers the full continuum by these directed inequalities. [Exact checker](check_middle_band.py) · [Replay](../verification/middle21.log)

## From all angular bands to strict interlacing

For \(n\theta\le20\), use the [first endpoint proof](../../first-edge-separation/schubert/first-edge-separation.md) with the continued rational certificate at total Taylor order 37 on \(4\le T\le20\). The signed endpoint comparison excludes the region below the first certificate. For \(20\le T\le192\) use (1), and for \(T\ge192\) use the [outer-angle separation](outer-angle-separation.md). The [uniform divided-difference transfer](../../first-edge-separation/schubert/first-edge-separation.md#transfer-to-every-height) applies across the three bands including the boundary height ratios. The earlier localization theorem gives compactness in \(T\) for every sequence of possible common roots. Therefore, for all sufficiently large ranks, there is no common real zero in the open angular interval for any allowed heights, extension and weights. [Order-37 replay](../verification/phase21.log) · [Localization and the center](../../angular-localization/schubert/mixed-extreme-interlacing.md#comparing-paths-away-from-the-bounded-angular-scale)

Scale the nonempty selection weights on a single ray from zero to their given values. At zero the transformed polynomials are normalized Jacobi polynomials with strict interlacing. The transformed \(x\)-polynomials have fixed values \((\pm1)^n\) at \(x=\pm1\), and positive leading coefficients from the Motzkin path expansion with weights in \(x\) and \(x^2-1\). At the first loss of strict interlacing their real roots still weakly alternate. A collision within one row then includes a root of the other row, since that root was between the two colliding roots. Thus a first loss would require a common real root in the open interval, which has been excluded. Transforming back to \(t=(x-1)/(x+1)\) gives strict interlacing on the negative axis.

The constant and leading \(Z\)-coefficients are one, as follows from the two transformed endpoint values. The row difference divided by \(t\) has degree at most \(n-1\), and at each old root its value equals \(Z_{n+1}(t)/t\). These values alternate in sign at the \(n\) old roots. Their \(n-1\) intervals exhaust the degree and give strict interlacing for the difference.
