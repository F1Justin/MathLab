# Independent discriminant calculation and eventual exactness at every fixed negative reciprocal

Fix \(j\ge2\), put \(d=\lfloor n/j\rfloor\ge2\), and write \(D=\operatorname{disc}_t R_{n,j}(t;\beta)\). The degree, divisibility, residue-one resonance and positive-component bound of the [discriminant theorem](../ordered/discriminant-divisors.md) pass independent algebraic review.

## Projective collisions and the remaining degree

For fixed \(k\), the largest possible block count in a partition with \(k\) large blocks is \(n-(j-1)k\). At this count partitions have \(k\) blocks of size \(j\) and all other blocks are singletons. Consequently \(\beta^{1-n}R(j!\beta^{j-1}x;\beta)\) has the asserted nonzero limiting discriminant by the inherited strictly interlacing circle-polynomial theorem. Scaling the polynomial and its variable in the discriminant gives \(\deg D=(d-1)(2(n-1)-(j-1)d)=L\). [Circle-polynomial proof](../../phase-nine/ordered/strong-mixing.md)

At \(\beta_m=-1/m\), \(1\le m<d\), the finite specialization \(Q\) has degree \(m\) with positive leading coefficient \(A\). Set \(\ell=d-m\), \(\epsilon=\beta-\beta_m\), and \(C=\partial_\beta[t^d]R(\beta_m)\). When \(Q\) is squarefree and \(C\ne0\), rescaling the escaping roots by \(\epsilon^{1/\ell}\) yields precisely the \(\ell\) distinct roots of \(z^\ell=-A/C\). The characteristic factors in the Vandermonde formula are the finite discriminant divided by \(A^{2m-2}\), the mixed contribution \((A/C)^{2m}\epsilon^{-2m}\), the large-root contribution \((-1)^{\ell(\ell-1)/2}\ell^\ell(A/C)^{\ell-1}\epsilon^{-(\ell-1)}\), and the leading-coefficient factor \((C\epsilon)^{2d-2}\), each with relative error \(o(1)\). Their product has leading coefficient
\[
 (-1)^{\ell(\ell-1)/2}\ell^\ell A^{\ell+1} C^{\ell-1}
 \operatorname{disc}_m Q
\]
at degree \(\ell-1\). Polynomial dependence on the Taylor jet extends the formula to repeated finite roots and \(C=0\), with \(C^0=1\) when \(\ell=1\). The latter case has no forced vanishing. The primitive factors for \(m=1,\ldots,d-2\) are distinct, with total degree \(\sum_{m=1}^{d-2}(d-m-1)=\binom{d-1}{2}\). The remaining degree is thus exactly \(L-\binom{d-1}{2}\) after removal of these specified powers, and can contain further negative roots.

For the count of positive components, the leading coefficient stays positive on this half-line. At an isolated all-real parameter the discriminant has multiplicity at least two. Indeed a monic local cluster of \(s\) coincident roots, translated to zero, has its lower coefficients \(O(\epsilon)\). All its roots are \(O(|\epsilon|^{1/s})\) by rescaling. The squared product of their pairwise differences is \(O(|\epsilon|^{s-1})\). Distinct clusters have nonvanishing resultant. At a simple zero of the discriminant, therefore, only one double cluster occurs, and its real quadratic discriminant changes sign. Every gap between consecutive all-real components uses two endpoints, counting an isolated common endpoint twice. Their multiplicities are bounded by the remaining degree.

In the residue-one formula, \(C=0\) precisely when \(m=d(j+1)/(d+j+1)\). With \(j=2m-1\), \(d=2m\), this is indeed an additional compulsory factor for every \(m\ge2\).

## Exact multiplicity at a fixed negative reciprocal

**Theorem.** For every fixed \(j\ge2\) and \(m\ge1\), all sufficiently large \(n\) satisfy
\[
 \operatorname{ord}_{\beta=-1/m}D=\lfloor n/j\rfloor-m-1 .
\]
At these rows the finite specialization has one simple zero at the origin and \(m-1\) distinct negative zeros. For every fixed \(M\), the equality holds simultaneously for \(1\le m\le M\) once \(n\) is sufficiently large depending on \(j,M\).

Write \(S=\sum_{a=0}^{j-1}z^a/a!\), \(A_j=S-1\), \(B=e^z-S\), and \(H=j!B/z^j\). The ordinary labelled exponential formula, weighting \(b\) blocks by \(W_b(\beta)=\prod_{i=0}^{b-1}(1+i\beta)\), gives
\[
 R_{n,j}(t;\beta)=n![z^n](1-\beta(A_j+tB))^{-1/\beta}.
\]
At \(-1/m\) this becomes the coefficient of an actual \(m\)th power,
\[
 Q_m(t)=\frac{n!}{m^m}[z^n](m-1+S+t(e^z-S))^m
       =\sum_{k=0}^m q_k t^k .
\]
For \(n\ge jm\), \(q_0=0\) and every \(q_k\), \(1\le k\le m\), is positive, as witnessed by partitions into exactly \(k\) blocks all of size at least \(j\). The dominant exponential in the \(k\)th coefficient is \(e^{kz}(m-1+S)^{m-k}\). All other summands are \(e^{hz}\) times a fixed polynomial with \(0\le h<k\); the \(h=0\) summand eventually contributes zero. Since \(n![z^n]z^s e^{kz}= (n)_{\underline{s}} k^{n-s}\), putting \(s_k=(j-1)(m-k)\) gives
\[
 q_k\sim \frac{\binom mk}{m^m((j-1)!)^{m-k}}\,k^{-s_k}\, k^n n^{s_k}
 \qquad(1\le k\le m).
\]
In particular \(q_k^2/(q_{k-1}q_{k+1})\) tends to infinity exponentially for each \(2\le k<m\), with exponential base \(k^2/(k^2-1)>1\).

Set \(w_k=q_k/q_{k+1}\) for \(1\le k<m\). Then \(w_k/w_{k+1}\to0\) whenever both are defined. At \(t=-c w_k\), fixed \(c>0\), division by \(q_k(-c w_k)^k\) leaves \(1-c+o(1)\). For lower powers their successive absolute ratios toward the left are \(w_h/(c w_k)\) with \(h<k\); toward the right, beyond degree \(k+1\), they are \(c w_k/w_h\) with \(h>k\). Each tends to zero. For any fixed \(0<\delta<1\), the values at \(c=1-\delta\) and \(c=1+\delta\) have opposite signs for large \(n\). These \(m-1\) brackets are disjoint. Together with the simple origin they exhaust the degree, proving simplicity and the root asymptotics \(-w_k(1+o(1))\). For \(m=1\) the specialization is exactly \(t\).

To prove \(C\ne0\), write \(n=jd+r\), \(0\le r<j\). Extracting the \(d\)th power of \(t\) from the same generating function gives
\[
 [t^d]R=\frac{n!W_d(\beta)}{d!(j!)^d}
 [z^r]H^d(1-\beta A_j)^{-1/\beta-d}.
\]
For \(d>m\) the factor \(W_d\) has a simple zero at \(-1/m\). The second factor in coefficient brackets evaluates there to
\[
 K_{j,m,r}(d)=[z^r](1+A_j/m)^m
       \left(\frac{H}{1+A_j/m}\right)^d .
\]
The series being raised to \(d\) has constant term one. Expansion in its positive-degree part through order \(r\) shows that \(K_{j,m,r}\) is a polynomial in \(d\) of degree at most \(r\). Its value at \(d=0\) is strictly positive for every \(r<j\), including \(r=0\). For \(1\le r<j\) the linear term in \(A_j\) already supplies \(1/r!\). Thus there are at most \(r\) exceptional integer values of \(d>m\) in each residue class for this derivative test. Combining \(C\ne0\) and the eventual squarefreeness of \(Q_m\) in the projective formula proves the theorem. The threshold here is qualitative in \(j,m\).
