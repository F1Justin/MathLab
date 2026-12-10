# Five coordinates suffice for every proper difference of a spanning quintic

Let \(K=\mathbb F_q\) with \(q\ge4096\) and characteristic greater than five. Let \(f:V\to K\) be a polynomial of degree at most five. A step \(s\) is proper if its centered difference \(P_s(x)=f(x+s/2)-f(x-s/2)\) is zero-free. Write \(C_s=\partial_s f_5\) for its leading quartic, with \(C_s=0\) when the difference has smaller degree.

**Theorem.** If the proper steps span \(V\) over \(K\), every \(P_s\) for a proper step factors through at most five linear forms. For a quadratic-extension norm difference with a zero-free pencil member, the quadratic part of the complementary member has rank at most four after diagonalizing the norm. If that rank is four and the zero-free member uses an independent linear form, the complementary member's linear part lies in its quadratic form space. A step in the five-coordinate model whose pencil has no zero-free member determines a five-dimensional summand across which the nonlinear colouring splits.

A polynomial's form space is the annihilator of its invariant derivative directions. For homogeneous quadratic \(B\), this space \(U_B\) is the span of \(\partial_v B\) as \(v\) varies, and its dimension is the rank of \(B\). Write \(\pi_B\) for the quotient map with kernel \(U_B^\perp\). It identifies with \(v\mapsto\partial_v B\). Degrees are below the characteristic, so a polynomial with these invariant directions belongs to the polynomial ring on its form space.

For the linear-colouring question the spanning hypothesis can be arranged by restricting the colouring to the span of the chosen steps. Those steps retain their properness on this subspace, and a linear colouring there extends to the original space.

## Local forms that can have large rank

The [classification of quartic differences](../../quartic-colouring/cayley/higher-differences.md) gives products of zero-free quadratics, linear norms of rank at most three, and quadratic-extension norms of affine quadratic pairs. It uses the affine point bound for absolutely irreducible factors. [Cafure and Matera, Theorem 5.2](https://arxiv.org/abs/math/0405302)

If a quadratic pair has no zero-free member in its pencil, it needs at most five coordinates. In the five-coordinate case its leading norm can be diagonalized as \(\alpha A^2+\beta B^2\), where \(A=x^2-\nu y^2\), \(B=z^2+xu+yv\), and \(\alpha\beta\ne0\). For a pencil with a zero-free member, this member is either a nonzero constant or a univariate quadratic in a linear form \(\ell\). Diagonalizing the norm while keeping that member gives \(C_s=\alpha\ell^4+\beta B^2\). In the nonconstant case \(\alpha,\beta\) are nonzero and \(-\beta/\alpha\) is a nonsquare, because the two-dimensional norm form is anisotropic. In the constant case the quartic is a nonzero multiple of \(B^2\). [Five-coordinate pencil theorem](../../wide-board-interlacing/cayley/five-coordinate-pencil.md)

## Recovering the two linear forms of a mixed cubic

**Lemma.** Suppose
\[
G=a\ell^3+B J,\qquad
a\ne0,\quad J\in U_B,\quad \ell,J\text{ independent},\quad
\operatorname{rank}B\ge4.
\]
Then \(G\) is absolutely irreducible and has form space \(U_B+K\ell\). If this space has dimension at least five, its projective singular locus has positive dimension and the cubic intrinsically determines the lines of \(J\) and \(\ell\bmod J\). Every other representation of this kind can therefore be normalized to
\[
 G=a(\ell+kJ)^3+D J,\qquad
 D=B-a\left(3k(\ell+kJ/2)^2+\tfrac14 k^3 J^2\right).                 \tag{1}
\]

Indeed an invariant derivative direction \(w\) gives, modulo \(J\), the identity
\[
 3a\ell(w)(\ell|_{\ker J})^2+J(w) B|_{\ker J}=0.
\]
Restricting a quadratic to a hyperplane drops its rank by at most two. The second form thus has rank at least two. The two coefficients vanish, and the full derivative identity gives \(\partial_w B=0\). This proves the form-space assertion. Any geometric linear factor of \(G\) reduces modulo \(J\) to a multiple of \(\ell\), since \(G\bmod J=a\ell^3\). The equation on that factor's hyperplane would make the restriction of \(B\) proportional to \(J^2\), again contradicting the rank bound. A reducible cubic has a linear factor, giving absolute irreducibility.

Work projectively over the algebraic closure of the essential quotient and write \(\Lambda=\ker\ell\cap\ker J\) in its underlying vector space. If \(\ell\) is outside \(U_B\), the singular locus is exactly \(\ell=J=B=0\). The derivative along the separate \(\ell\) coordinate gives \(\ell=0\). At \(J\ne0\), Euler's identity would then give \(B=0\) and hence \(\nabla B=0\), impossible there. If \(\ell\) belongs to \(U_B\), the singular points at \(J=0\) again satisfy exactly \(\ell=B=0\). The points at \(J\ne0\) must annihilate every derivative of \(B\) along \(\Lambda\), so they lie in the projectivization of its two-dimensional \(B\)-orthogonal complement.

In the second case the singular points at \(J\ne0\) are finite. The chart \(J=1\) of the two-dimensional complement is either empty or an affine line \(x+\tau v\) with \(J(v)=0\). If the whole line were singular, \(G(x+\tau v)\) would vanish identically by Euler's identity and its cubic coefficient would give \(\ell(v)=0\). Then \(v\in\Lambda\), so \(B\) and \(\ell\) are constant on the line. In the differential of \(G\) at \(x+\tau v\), the terms \(3a\ell(x+\tau v)^2\ell+B(x+\tau v)J\) are constant, while \(\partial_{x+\tau v}B\) varies since \(B\) is nondegenerate on the essential quotient. Thus the full line cannot be singular.

The union of positive-dimensional singular components is consequently the quadric \(\ell=J=B=0\). Its dimension is at least one because the essential dimension is at least five and restricting to \(\Lambda\) drops the quadratic rank by at most four. At a vector \(x\) over one of these projective points, the degree-two Taylor term of \(G(x+w)\) in \(w\) is \(J(w)\partial_x B(w)\). The vectors from this quadric give at least two independent \(\partial_x B\), since \(B\) is nondegenerate on the whole quotient in the internal case and on \(\ell=0\) in the separate-coordinate case. The greatest common divisor of the Taylor quadratics therefore recovers \(J\) up to scalar. Reduction of \(G\) modulo \(J\) recovers the remaining line. These lines are defined over \(K\). Rescaling the two linear forms in a second representation and then expanding its cube gives (1).

## Singular points of the five-coordinate pencil

In the model \(A=x^2-\nu y^2\), \(B=z^2+xu+yv\), let \(M=\partial_w A\), \(L=\partial_w B\), and suppose \((x(w),y(w))\ne(0,0)\) for a \(K\)-direction \(w\). The cubic \(\alpha AM+\beta BL\) has a finite projective singular locus over the algebraic closure. Both conjugate factors of \(A\) are nonzero at \(w\), so \(M\) is proportional to neither and the binary cubic \(AM\) has three distinct projective roots. On \(L=0\) the gradient condition gives \(B=0\) and \(\nabla(AM)=0\), since \(L\) uses \(u,v\) and \(AM\) uses \(x,y\). This gives \(x=y=z=0\), and \(L=0\) leaves one projective point.

Off \(L=0\), the \(u,v\) derivatives give \(xL+x(w)B=yL+y(w)B=0\). The case \(x=y=0\) would force \(B=z=0\) and the \(x,y\) derivatives would give \(u=v=0\). Otherwise rescale the putative point so that \(x=x(w), y=y(w)\) and \(B=-L\). The \(z\) derivative gives \(z=z(w)\). Now \(B=-L\) fixes \(x(w)u+y(w)v\) and therefore fixes \(L\). The \(x,y\) derivatives each fix one of \(u,v\). There can be at most one singular point off \(L=0\). This separates this cubic from the mixed cubic in the lemma when the essential dimension is five.

## The square and the independent linear form

Use the mixed-partial identity \(\partial_t C_s=\partial_s C_t\) for proper steps \(s,t\). First suppose the common cubic is \(B J\), where \(B\) has rank \(r\ge4\) and \(J\) is a nonzero multiple of \(\partial_t B\). The product has form space \(U_B\). Indeed \(B\) is absolutely irreducible, and differentiation of the product along an invariant direction forces the derivatives of both factors to vanish by coprimality.

We show that \(\partial_s B\) is a nonzero multiple of \(J\), with one possible exception at rank four. Differences using at most three coordinates cannot supply the product. If the pencil for \(P_t\) has no zero-free member and requires only four coordinates, then necessarily \(r=4\), and \(P_t\) uses only \(U_B\) because its form space contains that of the mixed cubic. This is the possible exception. For the five-coordinate model, a derivative is absolutely irreducible if the direction has nonzero \(x\) or \(y\) coordinate. In the other case it is a scalar times \(B_t\partial_s B_t\), where \(B_t=z^2+xu+yv\) in the adapted coordinates. Unique factorization identifies \(B_t\) with \(B\) up to scalar. [Mixed cubics of the five-coordinate model](../../row-cones-and-runner-thresholds/cayley/maximal-step-interactions.md#rank-of-the-mixed-cubic)

For a square \(C_t=\beta_t D^2\), the same factorization immediately gives \(D\) proportional to \(B\). For \(C_t=\alpha_t m^4+\beta_t D^2\), the derivative has the form \(a'm^3+D J'\) with \(J'=2\beta_t\partial_s D\). If both terms are nonzero and \(m,J'\) independent, the lemma gives an irreducible cubic at rank at least four. The only smaller rank that can yield four essential forms is rank three with \(m\notin U_D\). There \(D\) is irreducible, and Eisenstein in the separate variable \(m\), with prime \(D\), proves absolute irreducibility as well. If only the quadratic product survives, unique factorization again gives \(D\) proportional to \(B\). In the remaining case \(m,J'\) are proportional, and factorization identifies \(m\) with \(J\) up to scalar and \(D\) with a linear combination of \(B,J^2\) with nonzero \(B\)-coefficient. As \(\partial_s D\) is proportional to \(J\), so is \(\partial_s B\). If \(\partial_s B=0\), then \(J(s)=0\) and both derivative terms would vanish. This proves the claim.

Now suppose \(C_s=\beta B^2\) with rank at least five. For every proper \(t\) with nonzero projection \(\pi_B(t)\), the product argument makes that projection proportional to \(\pi_B(s)\). Consequently this branch cannot occur when the proper steps span \(V\).

Next suppose \(C_s=\alpha\ell^4+\beta B^2\) with rank \(r\ge4\) and \(\ell\notin U_B\). If \(\pi_B(t)\ne0\), the case \(\ell(t)=0\) is the preceding product argument. Otherwise \(G=\partial_t C_s=a\ell^3+B J\) is irreducible and has dimension \(r+1\ge5\). The only candidate with no zero-free pencil member would be the five-coordinate model, whose irreducible mixed cubic has finite singular locus. The local classification and irreducibility therefore give another representation as in (1). In its normalization \(J=2\beta_t\partial_s D\). If \(k=0\), the projected steps are proportional at once. For \(k\ne0\), the linear form \(\ell+kJ/2\) is independent of \(U_B\). Its coefficient in \(\partial_s D\) must vanish because this derivative is proportional to \(J\). The remaining terms of (1) then give \(\partial_s B\) proportional to \(J\). The proportionality is nonzero. Otherwise \(J(s)=0\) and then \(\partial_s D=0\). Thus at rank five or higher all projected proper steps lie on the line through \(\pi_B(s)\), which excludes those ranks in a spanning set. At rank four, any proper step projecting off this line has \(\ell(t)=0\) and \(P_t\in K[U_B]\) by the product argument.

In the latter mixed case, if the second representation also has its linear form outside its quadratic form space, then \(k=0\). For \(k\ne0\), take a nonzero radical vector of \(D\) on the essential quotient of \(G\). Such a vector exists by the assumed independence of its linear form. It annihilates \(J\), which belongs to \(U_D\). In the separated coordinates \(U_B\) and \(\ell+kJ/2\), equation (1) now makes the vector annihilate \(U_B\) and \(\ell+kJ/2\) as well. This contradiction shows that the two original linear forms and quadratic forms agree up to scalars.

## The linear form inside a large quadratic form space

Assume that \(C_s=\alpha\ell^4+\beta B^2\), \(\ell\in U_B\), and \(r=\operatorname{rank}B\ge5\). Let \(t\) be proper with \(\pi_B(t)\ne0\). If \(J=2\beta\partial_t B\) is proportional to \(\ell\), its projection already lies on the line identified with \(\ell\) under \(v\mapsto\partial_v B\). If \(\ell(t)=0\), the product argument puts its projection on the line of \(s\). In the only other case the common cubic has essential space \(U_B\) and positive-dimensional singular locus. By the same comparisons as for the independent form, the representation for \(t\) is another mixed cubic as in (1), with \(C_t\in K[U_B]\). In particular \(\partial_s B\) lies in \(\operatorname{span}(\ell,J)\), since \(\partial_s D\) is proportional to \(J\).

If \(\partial_s B\notin K\ell\), every projected step would consequently lie in a two-dimensional space, impossible since the proper steps span the \(r\)-dimensional quotient. If \(\partial_s B=0\), the mixed case is impossible because \(C_t\) belongs to the polynomial ring on \(U_B\), which \(s\) annihilates. The other projections lie on at most one line. Thus \(\partial_s B=c\ell\) with \(c\ne0\). If \(\ell(s)=0\), use a proper \(t\) projecting off that line. It lies in the mixed case. Set \(a=4\alpha\ell(t)\), \(j=J(s)=2\beta c\,\ell(t)\). Both are nonzero. Formula (1) has \(k\ne0\) and gives \(\partial_s D=-2ak^3 j J\) by comparing its \(J\)-coefficient. In the normalized \(C_t=\alpha_t(\ell+kJ)^4+\beta_t D^2\) we obtain
\[
 -\frac{\beta_t}{\alpha_t}=\frac{1}{a^2 k^2},
 \qquad
 a=4\alpha_t k j,\qquad 2\beta_t\partial_s D=J.
\]
This is a square, contradicting anisotropy of the pencil norm. We now have \(\ell(s)\ne0\).

Rescale \(\ell\) to \(z\) with \(z(s)=1\), and absorb the fourth power of the scaling into \(\alpha\). Put \(a=4\alpha\) and \(d=\partial_s B(s)\), so \(\partial_s B=d z\) and \(d\ne0\). Every proper step projecting off the line of \(s\) has \(z(t)\ne0\). Normalize each such step to \(T=t/z(t)\). Its leading form scales by the same scalar, which preserves the two-dimensional norm coefficient ratio. Write \(J_T=2\beta\partial_T B\), so \(j_0=J_T(s)=2\beta d\) is common to all these directions. For each \(T\), equation (1) reads
\[
\begin{split}
C_T&=\alpha_T(z+kJ_T)^4+\beta_T D_T^2,\\
D_T&=B-a(3kz^2+3k^2zJ_T+k^3J_T^2),\\
d&=3ak(2+k j_0),\\
\alpha_T&=\frac{a}{4(1+k j_0)},\qquad
\beta_T=-\frac{1}{2a k^2(3+2k j_0)} .
\end{split}                                                       \tag{2}
\]
The last three equations follow by comparing the two coefficients in \(\partial_s D_T\) and using \(2\beta_T\partial_s D_T=J_T\). Thus there are at most two choices of \(k\), and both coefficients in \(C_T\) are determined by \(k\).

We show that the projected directions associated with one choice of \(k\), together with the projection of \(s\), span at most a plane. Suppose \(T,U,s\) have independent projections for this choice, so \(J_T,J_U,z\) are independent. Put \(g=J_T(U)=J_U(T)\). The identity \(\partial_U C_T=\partial_T C_U\) implies \(\partial_U D_T=\partial_T D_U=L\), by comparing the factors of \(B\) in the cubic identity modulo polynomials in the three indicated forms. Every remaining term is a cubic in those three forms, and \(B\) uses variables outside them because its rank exceeds three. Multiplying \(B\) by a nonzero linear form in the three variables cannot yield a polynomial only in those variables.

Equation (2) gives
\[
 \partial_U D_T=\frac{J_U}{2\beta}
 -3ak(2+kg)z-a k^2(3+2kg)J_T .
\]
The equality under swapping \(T,U\) makes \(L\) have equal coefficients \(c_0=1/(2\beta)\) on \(J_T,J_U\). In the rest of the cubic identity divide by \(k(J_T-J_U)\). With \(A=4\alpha_T(1+kg)\), this gives
\[
 A[3z^2+3kz(J_T+J_U)+k^2(J_T^2+J_TJ_U+J_U^2)]
 =2\beta_T a k[3z+k(J_T+J_U)]L .
\]
Comparing \(J_T^2\) and \(J_T J_U\) forces \(2\beta_T a k^2 c_0=0\), which is impossible. There are thus at most two planes through the line of \(\pi_B(s)\), one for each parameter. Their span has dimension at most three. This contradicts \(r\ge5\) and eliminates the last high-rank case.

## The coordinate bound and the remaining cases

In the norm case with a zero-free pencil member, \(B\) has rank at most four. The guard uses only \(\ell\), and the complementary quadratic can add one linear form through its linear term. This gives at most five coordinates except possibly when \(B\) has rank four and \(\ell\notin U_B\).

In that case choose a proper \(t\) with projection off the line of \(\pi_B(s)\), using the spanning hypothesis. We proved that \(\ell(t)=0\) and \(P_t\in K[U_B]\). Write \(B+L+c\) for the complementary affine quadratic. The degree-three part \(E_s=\partial_s f_4\) of \(P_s\) is \(2\beta B L+\kappa\ell^3\) for some scalar \(\kappa\). The next mixed-partial identity gives
\[
 2\beta\big[(\partial_t B)L+B L(t)\big]=\partial_t E_s=\partial_s E_t\in K[U_B].
\]
Since \(\partial_t B\ne0\), this forces \(L\in U_B\). This proves the five-coordinate bound in the last norm case. The remaining quartic branches already used at most five forms, and the degree-three and lower zero-free cases use at most two by the same factorization argument.

Finally take a proper step in the five-coordinate model without a zero-free member. Every mixed cubic from a step with nonzero projection to its five-dimensional quotient retains all five forms. This cubic has either a rank-five quadratic factor or a finite singular locus. A nonzero mixed cubic of a guarded quartic with quadratic rank at most four cannot share either type at essential dimension five. Thus all proper steps with nonzero projection give the same five-coordinate model, and the full \(P_t\) belongs to the polynomial ring on the common five forms.

Choose five such steps projecting independently, and let their span be the complement to the common annihilator. Their leading derivatives of \(f_5\) depend only on the five forms. In the coordinates dual to this splitting, \(f_5\) has no mixed monomials between the two summands. Descend in degree. Contributions of higher homogeneous parts to each centered difference stay in the same five-coordinate polynomial ring, so the first derivatives of the next part along the five steps also belong to that ring. Since the degree is below the characteristic, this rules out mixed monomials in every degree. Hence the nonlinear colouring splits across the five-dimensional block and its complement. The proper-step classification within this block and the optimal dimension for spanning quintics remain open here.

[Examples checking the projective gradients](../verification/cayley-cubic-checks.json)
