# Excluding the five-coordinate pencil without a zero-free member

**Theorem.** Let \(K=\mathbb F_q\) with \(q\ge4096\) and characteristic greater than five. Suppose the proper steps of a polynomial Cayley colouring of degree at most five span its \(K\)-vector space. A proper centered difference given by a quadratic-extension norm of an affine quadratic pencil whose every nonzero member has a zero uses at most four linear coordinates. In particular the isolated five-dimensional summand from the [five-coordinate theorem](../../short-height-interlacing/cayley/quintic-five-forms.md) cannot occur.

A proper step \(s\) has zero-free centered difference \(P_s\). Its leading quartic is \(C_s=\partial_s f_5\), where \(f_5\) is the degree-five homogeneous part. The putative five-coordinate normal form is
\[
 C_s=\alpha A^2+\beta B^2,\qquad
 A=x^2-\nu y^2,\quad B=z^2+xu+yv,\quad \alpha\beta\ne0,
\]
with \(\nu\) a nonsquare. We work on its five-dimensional essential quotient. By the [mixed-cubic isolation theorem](../../short-height-interlacing/cayley/quintic-five-forms.md#the-coordinate-bound-and-the-remaining-cases), every proper step projecting nontrivially into the quotient has the same type in precisely those five coordinates. The projected steps span. The step \(s\) itself projects nontrivially, since otherwise the nonzero mixed derivative from any nontrivial projection \(t\) could not equal \(\partial_s C_t\). It suffices to rule out a spanning collection of leading quartics of this type with symmetric mixed derivatives.

## The distinguished singular point

If \(t\) annihilates \(U_A=\operatorname{span}(x,y)\), then \(\partial_t C_s=2\beta B\,\partial_t B\). Otherwise the [normal-form derivative](../../row-cones-and-runner-thresholds/cayley/maximal-step-interactions.md#rank-of-the-mixed-cubic) is absolutely irreducible. In the latter case change the two coordinates of \(A\) so that \(x(t)=1,y(t)=0\), retaining the displayed diagonal form of \(A\) up to scalar and with a possibly new nonsquare. This is possible because the projected vector is anisotropic. Make the dual change in \(u,v\) to retain \(B=z^2+xu+yv\).

Put \(L=\partial_t B\), \(b=B(t)\), \(Z=z-z(t)x\), and \(V=v-v(t)x\). These give independent coordinates \(x,y,Z,L,V\), and \(B=Z^2+xL-bx^2+yV\). After division by \(2\beta\), the mixed derivative is
\[
 G=L(Z^2+xL-bx^2+yV)+a x(x^2-\nu y^2),\qquad a\ne0.               \tag{1}
\]
At a projective singular point on \(L=0\), the \(x,y\) derivatives of the binary cubic force \(x=y=0\), because its three geometric roots are distinct. The \(L\)-derivative then forces \(Z=0\). There is one point there, given by \(V=1\) and the other coordinates zero. Its tangent quadratic in that chart is \(yL\), of rank two.

At a singular point with \(L\ne0\), the \(V,Z,y\) derivatives give \(y=Z=V=0\). The \(x,L\) derivatives then imply \(x\ne0\), \(L=bx/2\), and \(a=b^2/4\). If this point exists, normalize to \(x=1\) and set \(L'=L-b/2\). Its tangent quadratic is
\[
        (L')^2+(b/2)(Z^2+yV)-a\nu y^2,
\]
of rank four because \(b\ne0\). Thus the rank-two singular point, and its two tangent factors as an unordered pair, are intrinsic to \(G\).

The restriction to \(L=0\) has two essential linear forms. The restriction to \(y=0\) has three, namely \(L,x,Z\). To check the second dimension, an invariant derivative direction first annihilates \(L\) by its \(Z^2\) coefficient, then annihilates \(Z\) by its \(LZ\) coefficient, and then annihilates \(x\). Thus \(G\) intrinsically distinguishes the two tangent factors \(L\) and \(y\). Modulo \(L\), the binary cubic in (1) has a unique \(K\)-rational linear factor \(x\) and a unique irreducible quadratic factor \(x^2-\nu y^2\), up to scalars.

## Comparing steps

For \(t\) projecting nontrivially and not proportional to \(s\) in the quotient, the mixed derivative is irreducible. Indeed in the reducible case each side must be a full-rank quadratic times a linear form. Unique factorization then matches the two quadratics, and nondegeneracy makes the two directions proportional.

Apply the intrinsic reconstruction to \(\partial_s C_t\), after dividing by the same \(2\beta\) as in (1). It recovers the same line of the derivative of its quadratic \(B_t\), namely \(K L\). Its other tangent factor is the same line \(K y\). The derivative of \(A_t\) along \(s\) reduces to a scalar times \(x\) modulo \(L\), and its quadratic \(A_t\) reduces to a scalar times \(x^2-\nu y^2\). Hence after scaling, the two forms of \(A_t\) are \(x+kL,y\) with leading quadratic \((x+kL)^2-\nu y^2\). The scalar of its binary cubic is \(a\), by reduction modulo \(L\). Rescale \(B_t\) so that its mixed term is \(D L\). This gives
\[
 D=B-a(3kx^2+3k^2xL+k^3L^2-\nu k y^2),\qquad
                     \partial_s D\in K L .                         \tag{2}
\]
All normalizations are over \(K\). In particular \(x\) here is proportional to \(\partial_t A\), while \(L=\partial_t B\). Equation (2) is an exact expansion of (1), and the proportionality on its right follows from the origin of \(L\) in the quadratic derivative.

Let \(L_s=\partial_s B\), which is nonzero in the essential quotient. Equation (2) shows that \(L_s\in U_A+K L\) for every nonparallel proper \(t\). If \(L_s\notin U_A\), every such \(L\) lies in \(U_A+K L_s\), a space of dimension three. Proportional directions also have their \(L\) there. This contradicts spanning because \(t\mapsto\partial_t B\) is an isomorphism on the quotient. Hence \(L_s\in U_A\). Comparing coefficients in \(\partial_s B\) gives \(x(s)=y(s)=z(s)=0\) in every adapted system.

Now differentiate (2) along \(s\). The component in \(U_A\) of \(\partial_s D\) is \(L_s-3ak^2 L(s)x\), and must be zero. Thus \(\partial_t A\) is proportional to \(L_s\) for every nonparallel proper \(t\). For \(t\) proportional to \(s\) it vanishes. Since \(A\) has rank two, the projected steps cannot span. This final contradiction proves the theorem.

The five-coordinate bound also implies that a constant zero-free member cannot attain five coordinates. Only rank four of its complementary quadratic \(B+L_0+c\) could do so. Choose a proper \(t\) whose projection to the form quotient of \(B\) is off the line of \(s\). The common cubic from \(C_s=\beta B^2\) is a rank-four quadratic times a linear form. The [product comparison](../../short-height-interlacing/cayley/quintic-five-forms.md#the-square-and-the-independent-linear-form) makes \(P_t\) depend on the four forms of \(B\), since its projection is nonparallel. Comparing the derivatives of the degree-three terms in the two differences now gives
\[
       2\beta[(\partial_t B)L_0+B L_0(t)]\in K[U_B].
\]
As \(\partial_t B\ne0\), this forces \(L_0\in U_B\). Thus a difference using five coordinates must have a nonconstant zero-free member. The remaining possibilities are rank four with an independent member, rank four with the member inside its quadratic form space and an additional radical linear term, or rank three with both a separate member and a separate radical linear term.
