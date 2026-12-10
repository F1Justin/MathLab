# Interactions of five-coordinate norm steps in quintic Cayley colourings

Let \(K=\mathbb F_q\), \(q\ge4096\), have characteristic greater than five. For a polynomial \(f:V\to K\) of degree at most five, call \(s\) proper if the centered difference \(P_s(x)=f(x+s/2)-f(x-s/2)\) is zero-free. Write \(C_s=\partial_s f_5\), where \(f_5\) is the degree-five homogeneous part. The space \(U_s\subset V^*\) of essential forms of \(C_s\) is the annihilator of its polynomial invariance directions. Set \(U_s=0\) when \(C_s=0\).

**Theorem.** Suppose \(P_s\) is a quadratic-extension norm of a pair of affine quadratics requiring five coordinates, and every nonzero member of the pencil has a zero. Let \(A\) and \(B\) be the rank-two and rank-five quadratics in the leading normal form
\[
                 C_s=\alpha A^2+\beta B^2,\qquad
                 A=x^2-\nu y^2,\qquad B=z^2+xu+yv,
\]
where \(\alpha\beta\ne0\), \(\nu\) is a nonsquare, and \(x,y,z,u,v\) span \(U_s\). For any proper \(t\) with \(U_t\ne U_s\), either \(t\) annihilates \(U_s\), or all of the following hold.

1. \(P_t\) is a quadratic-extension norm with a zero-free rank-one quadratic pencil member. Its leading part is \(C_t=\gamma\ell^4+\delta B^2\), where \(\gamma\delta\ne0\) and \(\ell\notin U_s\). In particular \(\dim U_t=6\).
2. \(\ell(s)=0\), \(x(s)=y(s)=x(t)=y(t)=0\), and \(t-(\delta/\beta)s\in U_s^\perp\).

The second case occurs for centered differences of a single quintic over every field of characteristic greater than five. It gives an interaction across distinct essential form spaces with \(\partial_t C_s\ne0\).

## Rank of the mixed cubic

The [five-coordinate normal form](../../wide-board-interlacing/cayley/five-coordinate-pencil.md#the-five-coordinate-case) gives \(P_s\) in five affine coordinates. In the leading part we can diagonalize the two-dimensional norm form while keeping the first coordinate \(A\). Replacing the other quadratic by \(B+cA\) preserves its displayed form after changing \(u,v\). The resulting \(C_s\) has essential space \(U_s=\langle x,y,z,u,v\rangle\), since \(B\) is an irreducible quadratic and \(\partial_w C_s=0\) implies \(B\mid A\partial_w A\), hence \(\partial_w A=\partial_w B=0\). The full rank of \(B\) then forces \(w\in U_s^\perp\).

Let \(t\notin U_s^\perp\), and put \(L=\partial_t B\) and \(M=\partial_t A\). We have \(L\ne0\) and
\[
                      \tfrac12\partial_t C_s=\alpha AM+\beta BL.
\]
If \(x(t)=y(t)=0\), then \(M=0\). The cubic is the product of an absolutely irreducible rank-five quadratic and a nonzero linear form. Any derivative direction annihilating the product must annihilate both factors, by coprimality and degree. In particular it annihilates \(B\), so the cubic still has all five forms.

If \(x(t),y(t)\) are not both zero, consider the derivative of this cubic along \(w\). Its homogeneous part of degree two in \(u,v\) is proportional to
\[
               \bigl(x(t)u+y(t)v\bigr)\bigl(x(w)u+y(w)v\bigr).
\]
If the derivative vanishes, this forces \(x(w)=y(w)=0\). Now the derivative of \(AM\) along \(w\) vanishes, and again the derivative of \(BL\) forces \(w\in U_s^\perp\). The cubic also is absolutely irreducible in this case. Over the fraction field of \(\overline K[x,y,z]\), the affine forms \(B,L\) are independent in \(u,v\), with determinant \(x y(t)-y x(t)\ne0\). Their product plus the nonzero constant \(\alpha AM/\beta\) is irreducible over that fraction field. The coefficients of degree two in \(u,v\) are proportional to \(x x(t),x y(t)+y x(t),y y(t)\), which have gcd one. Gauss's lemma gives absolute irreducibility over the polynomial ring.

In both cases every nonzero \(\partial_t C_s\) retains the full five-dimensional essential space. Its reducible case has unique quadratic factor \(B\), up to scalar.

## Comparison with every proper step

Commutativity gives \(\partial_t C_s=\partial_s C_t\), so a nonzero mixed cubic implies \(U_s\subseteq U_t\). By the [fourth-degree difference classification](../../quartic-colouring/cayley/higher-differences.md) and the five-coordinate bound, \(\dim U_t>5\) can occur only in the quadratic-extension norm case with a zero-free pencil member. Such a member is constant or is a univariate quadratic in some affine linear form. Diagonalize the norm form on the two components while retaining that member. Then
\[
       C_t=\gamma\ell^4+\delta D^2,qquad \delta\ne0,
\]
with \(\gamma=0\) allowed for a constant member and \(D\) homogeneous quadratic. Write \(U_D\) for the span of its first derivatives. The assumption \(\dim U_t>5\) gives \(\operatorname{rank}D\ge5\). When \(\gamma=0\), \(U_t=U_D\). Otherwise \(U_t=U_D+K\ell\), since \(D\) is irreducible and any invariant direction of the sum must annihilate each summand.

Put \(J=\partial_s D\) and \(d=2\gamma\ell(s)/\delta\). Apart from a scalar the mixed derivative from \(t\) is \(DJ+d\ell^3\). If \(J=0\) this has at most one essential form. Suppose \(J\ne0\). When \(d=0\), coprimality gives essential space \(U_D\). When \(d\ne0\) and \(J\) is not proportional to \(\ell\), differentiate along an invariance direction \(w\) and restrict to \(J=0\). The result is \(J(w)D|_{J=0}+3d\ell(w)(\ell|_{J=0})^2=0\). The restriction of \(D\) has rank at least three, so both coefficients vanish. The original differentiated equation gives \(\partial_w D=0\). Thus the cubic has essential space \(U_D+K\ell=U_t\). Finally, if \(d\ne0\) and \(J\) is proportional to \(\ell\), the mixed derivative is a scalar times \(\ell(D+c\ell^2)\), where \(D+c\ell^2\) has rank at least four. The invariance directions annihilate both factors. Its essential space is again \(U_t\).

Matching the five forms from \(s\) therefore requires \(d=0\), \(\operatorname{rank}D=5\), \(U_D=U_s\), \(\gamma\ne0\) and \(\ell\notin U_s\). The mixed cubic is reducible, so \(x(t)=y(t)=0\). Unique factorization identifies \(D\) up to scalar with \(B\). Absorb that scalar into \(\delta\); the mixed derivative now gives \(\beta\partial_t B=\delta\partial_s B\). Hence \(t-(\delta/\beta)s\in U_s^\perp\), and \(x(s)=y(s)=0\) follows. Also \(d=0\) gives \(\ell(s)=0\).

## Realizing the interaction

Take independent \(x,y,z,u,v,w\), with \(s=e_z\), \(t=e_z+e_w\). Write \(D_sg=g(\cdot+s/2)-g(\cdot-s/2)\), put \(R=xu+yv-\nu\) and \(Q=z^2+R\). The univariate polynomials
\[
 H_2(z)=z^3/3-z/12,\qquad
 H_4(z)=z^5/5-z^3/6+7z/240
\]
have centered unit differences \(z^2,z^4\), respectively, by the binomial formula. Put
\[
 g=zA^2-\nu\bigl(H_4(z)+2R H_2(z)+R^2z\bigr),\qquad
 h=H_4(w)-2\nu H_2(w)+\nu^2 w .
\]
Set \(f=g-wA^2+h\). Its two exact differences are
\[
             P_s=A^2-\nu Q^2,\qquad
             P_t=(w^2-\nu)^2-\nu Q^2.
\]
The norm vanishes only when both components vanish. For \(s\), \(A=0\) forces \(x=y=0\), where \(Q=z^2-\nu\ne0\), and every nonzero pencil member has a zero. For \(t\), \(w^2-\nu\) has no zero. Thus both steps are proper, the leading form spaces have dimensions five and six, and \(\partial_t C_s=-4\nu zB\ne0\).

## Consequence for a block reduction

If \(x(s),y(s)\) are not both zero, then every proper step with a different leading form space annihilates \(U_s\). The same conclusion holds for any maximal step \(s\) when the exceptional interaction in the theorem is absent from the chosen step set. Restrict to the span of that set and interpret the five forms on this span when they retain rank five. The steps sharing \(U_s\) project onto its five-dimensional coordinate space. Choose five projecting independently and use their span as a complement of \(U_s^\perp\). Each chosen \(P_t\) uses only \(U_s\) if it is a nonguarded five-coordinate norm. Under this additional hypothesis on the chosen five steps, the mixed-coordinate part of every homogeneous \(f_j\), \(j\ge2\), vanishes. Indeed, the highest-degree term of each centered difference is the first derivative of \(f_5\). Descending by degree, contributions from higher derivatives stay in \(K[U_s]\), so every first derivative of \(f_j\) along those five steps stays in \(K[U_s]\) as well. The degree bound below the characteristic then excludes mixed monomials. Thus the entire nonlinear polynomial splits across that five-dimensional summand and its complement.

This reduces a general quintic step classification to the proper sets within isolated blocks, the lower-rank quartic branches, and the exceptional interactions over a shared rank-five quadratic. The example shows that the last family must enter any unrestricted block theorem.

## Interactions within the six-coordinate branch

**Corollary.** Suppose two proper quintic steps have leading forms \(C_s=\gamma_s\ell_s^4+\delta_s B_s^2\) and \(C_t=\gamma_t\ell_t^4+\delta_t B_t^2\), where the two \(B\)'s have rank five, each \(\ell\) is outside its corresponding quadratic form space, and all four scalars are nonzero. Assume the two six-dimensional spaces differ. If the common derivative is nonzero, it is either a cube along their common guard line or a cubic of essential dimension five along their common quadratic form space. In the latter case \(B_s,B_t\) are proportional. Both types occur for centered differences of actual quintics.

For one such leading form \(C\), its derivative along \(v\) is the sum of a scalar times \(\ell(v)\ell^3\) and a scalar times \(B\partial_v B\). If both terms are nonzero, the cubic retains the entire form space by restricting any vanishing derivative to \(\partial_v B=0\), as in the guarded analysis above. If exactly one term is nonzero, its essential dimension is one or five respectively. Under the mixed-partial identity, essential dimension six would force the two spaces to coincide. In essential dimension one, the common cube identifies the guard line and each step annihilates the other quadratic form space. In essential dimension five, both guards annihilate the opposite step, and the unique full-rank quadratic factor identifies the shared quadratic up to scalar.

The same derivative description shows that a six-coordinate guarded step can interact nontrivially with maximal nonguarded steps in only one five-dimensional form space. Every dimension-five derivative of the guarded leading form uses its quadratic form space, which is therefore intrinsic to its leading form. This gives a common quadratic for each group of maximal steps linked by such guards.

For the cube interaction take two full-rank quadratics \(B_s,B_t\) in disjoint five-spaces and three further coordinates \(w,r_s,r_t\). Use \(s=e_w+e_{r_s}\), \(t=e_w+e_{r_t}\) and put \(f=h(w)-\nu r_s B_s^2-\nu r_t B_t^2\), with \(h\) as in the explicit example above. The two differences are the square of \(w^2-\nu\) minus \(\nu B_s^2\) and minus \(\nu B_t^2\), respectively. The common mixed derivative is \(4w^3\).

For the five-coordinate interaction take a common \(B=z^2+xu+yv\) and two further coordinates \(w_s,w_t\). Choose \(D_{e_z}g=B^2\) by integrating each of its terms with the same centered antiderivatives. Set \(f=h(w_s)+h(w_t)-\nu g\) and take \(s=e_z+e_{w_s}\), \(t=e_z+e_{w_t}\). The differences are \((w_s^2-\nu)^2-\nu B^2\) and \((w_t^2-\nu)^2-\nu B^2\), and their common mixed derivative is \(-4\nu z B\). In both constructions the active guard is a zero-free univariate quadratic, so both steps are proper.
