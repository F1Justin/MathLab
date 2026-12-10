# The sharp five-variable bound for affine quadratic pencils

**Theorem.** Let \(K\) be any finite field of odd order and let \(P,Q\) be affine polynomials of degree at most two on a finite-dimensional \(K\)-space. Suppose they have no common zero. Either some linear combination \(aP+bQ\), with \((a,b)\ne(0,0)\), is zero-free, or both polynomials depend on the same set of at most five linear forms. Five is sharp over every odd field. Every pair requiring five forms has, after an affine coordinate change, an invertible change of the pencil basis and omission of unused coordinates, the form
\[
 P=u_1^2-d u_2^2,\qquad Q=y^2-a+u_1w_1+u_2w_2,
 \qquad a,d\in K^\times\setminus (K^\times)^2.
\tag{1}
\]

The [earlier five-coordinate theorem](../../wide-board-interlacing/cayley/five-coordinate-pencil.md) proved sharpness over every odd field and classified equality for \(q\ge7\). The isotropic-line argument below extends the classification to \(\mathbb F_3,\mathbb F_5\) and replaces the Hasse-bound argument. The bound applies to the two components of a quartic norm difference in [the local classification](higher-differences.md).

## Compressing the pencil along one member

Write \(q=|K|\), \(m=\dim V\), and assume every pencil member has a zero. Some member has homogeneous quadratic rank \(r\le3\). Indeed, if all ranks were at least four, additive-character orthogonality would count the common zeros with main term \(q^{m-2}\) and error at most \(q^{-2}(q^2-1)q^{m-2}<q^{m-2}\). A rank-\(r\) quadratic exponential sum has modulus at most \(q^{m-r/2}\) by diagonalization and the one-variable Gauss sum. A nonconstant linear term on the radical makes the sum vanish. [Quadratic-pencil rank test](higher-differences.md#the-quadratic-pencil-bound)

Take this member as \(P\). Complete its square on a nondegenerate complement of its radical. If its linear part on the radical is nonzero, put that coordinate with the \(r\) nondegenerate coordinates. This gives a splitting into variables \(u\in U\) and \(v\in T\), with \(P=P(u)\) and \(d_U=\dim U\) equal to \(r\) or \(r+1\). Let \(S=\{u\in U:P(u)=0\}\), let \(A\) be its affine span, and set \(c=\operatorname{codim}_U A\).

Write
\[
 Q(u,v)=D(v)+L(u)(v)+B(u),
\]
where \(D\) is homogeneous quadratic and \(L:U\to T^*\) is affine. For every \(u\in S\), this polynomial in \(v\) is zero-free. Thus \(\rho=\operatorname{rank}D\) is at most one. A nonconstant linear part on its radical gives a zero immediately, and a nondegenerate binary quadratic represents every field value after completing its square. For a diagonal binary form the latter follows by intersecting two translates of scaled square sets, each of size \((q+1)/2\).

Let \(T_0\) be the radical of \(D\). The restriction \(L(u)|_{T_0}\) vanishes for \(u\in S\), hence for \(u\in A\), since it is affine. Translate one point of \(A\) to the origin. The map \(u\mapsto L(u)|_{T_0}\) then has image of dimension at most \(c\). Extend a basis of this image by zero on a complement of \(T_0\). Together with the \(\rho\) coordinates on that complement and all \(d_U\) coordinates of \(u\), this gives a common set of at most \(d_U+c+\rho\) linear forms. Translations only change the constants in the resulting polynomials.

If \(P\) has a radical linear coordinate and \(r>0\), its zero set is a graph over the \(r\) nondegenerate coordinates. The graph affinely spans \(U\). An affine equation for the graph must have zero coefficient on the radical coordinate because its substituted nonzero quadratic part cannot vanish on every point of \(K^r\). Every polynomial of degree at most two in each variable is determined by its values, since \(q\ge3\). Thus \(c=0\) and \(d_U+c\le4\). When \(r=0\) and a radical linear coordinate is present, \(S\) is a point of a one-dimensional space and \(d_U+c=2\).

With no radical linear coordinate, ranks \(r\le2\) give \(d_U+c\le2r\le4\). For \(r=3\), the homogeneous part has the form \(u_1u_2+b u_3^2\) with \(b\ne0\). Indeed a binary nondegenerate subform represents the negative of the remaining diagonal coefficient, so the ternary form has a nonzero isotropic vector and splits a hyperbolic plane. After centering, \(S\) is \(u_1u_2+b u_3^2=e\). Its three points \((1,e,0)\), \((1,e-b,1)\) and \((1,e-b,-1)\) linearly span \(U\). The set is invariant under negation, so its affine span contains zero and equals \(U\). This gives \(d_U+c=3\). In all cases \(d_U+c+\rho\le5\).

## Sharpness and the five-variable cases

In (1), a zero of \(P\) has \(u_1=u_2=0\) and cannot be a zero of \(Q\). Any pencil member with nonzero coefficient of \(Q\) can be made zero by taking \(u_1=1,u_2=y=w_2=0\) and solving for \(w_1\). The other nontrivial pencil members vanish at \(u_1=u_2=0\). The homogeneous quadratic matrix of \(Q\) has rank five, so any common representation uses at least five forms. Rescaling \(u_2\) and \(y\), and compensating by rescaling \(Q,w_1,w_2\), brings \(a,d\) to any one fixed nonsquare. This gives a single equality class over each odd field.

There are two ways the preceding compression can reach five. In rank two with no radical linear coordinate, equality requires \(c=2\) and \(\rho=1\). The centered zero set of \(P\) is a singleton and is invariant under negation. Thus it is the origin, and \(P\) is an anisotropic binary form. Diagonalize and rescale \(P\) to the form in (1). On \(u=0\), completing the square and scaling \(Q\) give the zero-free polynomial \(y^2-a\) in its one nondegenerate residual variable. The two residual linear forms in \(L(u)|_{T_0}\) must be independent, since dependence would give at most four common forms. Name these forms \(w_1,w_2\) in the chosen \(u\)-coordinates. Every remaining term of \(Q-(y^2-a+u_1w_1+u_2w_2)\) has the form \(u_1A_1(u,y)+u_2A_2(u,y)\), with \(A_1,A_2\) affine. The affine coordinate change \(w_i\mapsto w_i+A_i(u,y)\) absorbs these terms.

The other possibility is rank three with a radical linear coordinate and \(\rho=1\). Write \(P=z+C(u)\), where \(C\) is a nondegenerate homogeneous quadratic in three variables. The compression and completion of the square in the residual coordinate give \(Q=b(y'^2-F(u,z))\) with \(b\ne0\), \(F\) of degree at most two and \(y'\) an affine coordinate. Thus \(R(u)=F(u,-C(u))\) is a nonsquare at every \(u\in K^3\).

For any nonzero isotropic \(v\) of \(C\), the restriction \(R(x+tv)\) has degree at most two in \(t\), since \(C(x+tv)=C(x)+tB_C(x,v)\), where \(B_C\) is the polar form. This restriction must be constant. A nonconstant affine polynomial takes every value, and a quadratic with nonzero leading coefficient would give a rank-two equation \(Y^2-R(x+tv)=0\) in \(Y,t\), which has a solution over \(K\).

Write \(F(u,z)=a_2z^2+z(\ell(u)+k)+T(u)\), with \(\ell\) homogeneous linear, and write \(T_2\) for the homogeneous quadratic part of \(T\). The coefficient of \(t^2\) along the isotropic line is
\[
 a_2 B_C(x,v)^2-\ell(v) B_C(x,v)+T_2(v)=0 .
\]
For fixed nonzero \(v\), \(B_C(x,v)\) takes every value of \(K\). The identity gives \(a_2=\ell(v)=0\) since \(q\ge3\). The isotropic directions span \(U\) by the three-vector argument above at \(e=0\), so \(\ell=0\). Along all these directions \(R\) is constant, hence it takes one nonsquare value \(e\) on \(K^3\). Now \(R=T-kC\) has degree at most two and equals \(e\) as a polynomial. It follows that \(F=e+kP\), and \(Q+bkP=b(y'^2-e)\) is zero-free. This contradicts the pencil hypothesis and leaves exactly (1).

## Minimal dimension for a five-variable norm difference

**Theorem.** The equality pencil is realized by a genuine quartic centered difference of a quintic on five variables in odd characteristic different from three, and on six variables in characteristic three. These dimensions are minimal. In characteristic three, every step realizing a quartic norm from the equality pencil annihilates its five essential coordinates, even if the underlying colouring is an arbitrary function.

For a quadratic extension \(E/K\) and \(\tau\in E\setminus K\), take
\[
 D(x)=(P(x)+\tau Q(x))(P(x)+\tau^q Q(x)),\qquad
 f(x,t)=tD(x),
\]
with \(P,Q\) as in (1). The two geometric quadratic factors are absolutely irreducible. Their homogeneous parts have rank five, since the \(u,w\) block has an invertible off-diagonal block and the \(y^2\) coefficient is nonzero. The factors are distinct and interchanged by Frobenius, so \(D\) is irreducible over \(K\). It is zero-free because \(P,Q\) have no common zero. A formal directional derivative of \(D\) can vanish only if the directional derivatives of both factors vanish, by coprimality and degree. Their homogeneous rank forces that direction to be zero. Thus \(D\) uses five essential variables as a polynomial. The centered difference of \(f\) in the new coordinate direction is \(D\).

For characteristic different from three a realization on five variables follows by using \(w=w_1\) as the increment coordinate. Write \(D=d_2w^2+d_1w+d_0\), with \(\deg d_i\le4-i\) in the other four variables. The centered unit difference of \(w^3\) is \(3w^2+1/4\), that of \(w^2\) is \(2w\) and that of \(w\) is one. Thus
\[
 f=\frac{d_2}{3}w^3+\frac{d_1}{2}w^2+
                  \left(d_0-\frac{d_2}{12}\right)w
\]
has degree at most five and the required difference. This includes characteristic five.

In characteristic three, the sum of any centered difference \(D\) on a three-point translation orbit of its step \(s\) is zero, by telescoping. For a quartic polynomial \(D\) the sum equals
\[
 \sum_{j\in\mathbb F_3}D(x+js)=-[T^2]D(x+Ts)-[T^4]D(x+Ts).
\]
The right side has degree at most two, so if it vanishes pointwise over \(K\) it is zero as a polynomial, including for \(K=\mathbb F_3\). In particular \([T^2]D_4(x+Ts)=0\) for the degree-four part \(D_4\).

Write \(A=u_1^2-du_2^2\) and \(B=y^2+u_1w_1+u_2w_2\). After putting the pencil in its normal form, \(D_4=\alpha A^2+\lambda AB+\beta B^2\) for a binary anisotropic norm form, with \(\beta\ne0\). Write the projection of \(s\) in these coordinates as \((a_1,a_2,c,b_1,b_2)\). In \([T^2]D_4(x+Ts)\), the coefficient of \(w_i^2\) is \(\beta a_i^2\), since it comes only from \((\partial_s B)^2\). Thus \(a_1=a_2=0\). The coefficient of \(u_1w_1\) is then \(2\beta c^2\), from \(2\beta B(x)B(s)\), forcing \(c=0\). The remaining quadratic is \(\beta(b_1u_1+b_2u_2)^2\), so \(b_1=b_2=0\). Hence a nonzero realizing step requires an extra dimension in characteristic three, and \(f(x,t)=tD(x)\) attains the bound.

In the quartic norm test one can use the five-form compression or avoid enumerating \(K^5\). After the pencil and rank tests, the fibers over \(u\in S\) require only a test for a linear term on the radical and a single univariate quadratic equation. The rank-three member gives at most \(q^3\) candidates to check. With a radical linear coordinate, that coordinate is recovered by the graph equation. ∎
