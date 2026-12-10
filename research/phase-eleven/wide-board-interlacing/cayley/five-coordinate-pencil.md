# Sharp five-coordinate reduction for an omitted quadratic fiber

Let \(K=\mathbb F_q\) be odd. Subtract the two target values from a pair of affine quadratics \(Q_1,Q_2\) on \(K^m\). Suppose they have no common zero. Then either a nonzero \(K\)-linear combination of the two polynomials is zero-free, or the pair factors through at most five \(K\)-linear coordinates. Five is optimal for every odd \(q\).

For \(q\ge7\), if five coordinates are required and every combination has a zero, an invertible change of pencil basis and affine coordinates give the pair
\[
              Q_1=x^2-\nu y^2,\qquad
              Q_2=z^2-\nu+xu+yv                                      \tag{1}
\]
with \(\nu\) any chosen nonsquare. These statements improve the previous [fourteen-coordinate bound](../../quartic-colouring/cayley/higher-differences.md#the-quadratic-pencil-bound) in the quadratic-extension norm branch of four-degree differences.

## A low-rank member and its affine slices

If every nonzero coefficient vector \((a,b)\) gave homogeneous quadratic rank at least four, the additive-character formula for the common zero count would give
\[
 \left|q^2 N-q^m\right|
   \le (q^2-1)q^{m-2}<q^m.
\]
This uses the quadratic Gauss bound \(q^{m-r/2}\) for rank \(r\), with zero sum if the linear part is nonconstant on the radical. Thus a missing zero gives a member of rank \(r\le3\). Use it as \(Q_1\) and assume all pencil members have a zero.

Complete squares in the nondegenerate coordinates \(X=(x_1,\ldots,x_r)\). For \(r=0\), a constant member would have to be the zero polynomial, in which case \(Q_2\) itself would be zero-free. A nonconstant affine linear member instead gives a slice \(y=0\). On that slice a zero-free quadratic has rank at most one, with linear part vanishing on the radical. Indeed, a nonconstant linear part on the radical attains zero. A nondegenerate binary part also attains zero after completing squares, since the two square-value sets used to represent any target both have \((q+1)/2\) elements. Consequently \(Q_2\) on \(y=0\) is an affine quadratic in at most one coordinate. Restoring \(y\) adds a term \(yL\) for an affine linear \(L\). The full pair needs at most three coordinates.

For \(r\ge1\), first suppose the low-rank member has no linear term on its radical, so that \(Q_1=q_r(X)-c\) for a nondegenerate form \(q_r\). On each slice at \(X\in Z=\{q_r=c\}\), the restriction of \(Q_2\) to the remaining coordinates \(W\) is zero-free. Its quadratic part on \(W\) is independent of \(X\) and has rank \(s\le1\). Let \(R\) be the radical of that part and let \(b=\dim\operatorname{aff}(Z)\). For each \(w\in R\), the affine function of \(X\) giving the coefficient of displacement along \(w\) vanishes on all of \(Z\). The space of such affine functions has dimension \(r-b\): it consists of the affine equations of the affine hull. By expanding those functions in a basis, all dependence on \(R\) uses at most \(r-b\) linear forms on \(R\). Including the \(X\) coordinates and at most one complementary form on \(W\) gives
\[
                   r+s+(r-b)\quad\text{coordinates}.                 \tag{2}
\]
For \(r\le2\) this is at most five. For \(r=3\) it is at most four, because every ternary nondegenerate level affinely spans \(K^3\). In fact a nondegenerate binary form represents every value, so any nondegenerate ternary form has a nonzero isotropic vector and splits as \(xy+a z^2\) for \(a\ne0\). For \(q\ge5\) at least one fixed-\(z\) slice is a nonzero hyperbola with more than two points and spans its plane. Every \(z\) occurs. For \(q=3\), a zero right hand side gives the two coordinate axes in its plane. If no right hand side is zero, the slices at \(z=0\) and \(z=1\) have the two distinct nonzero right hand sides. Their difference directions in the \(x,y\) plane are independent, and the \(z\) coordinates differ.

Now suppose \(Q_1\) has a nonzero linear part on its radical. Use it as a coordinate \(y\), so \(Q_1=q_r(X)+y\) after a constant shift. On \(y=-q_r(X)\), for each \(X\), the restriction of \(Q_2\) to the remaining coordinates \(W\) is zero-free. Its homogeneous quadratic part on \(W\) has rank \(s\le1\) and radical \(R\). The coefficient of displacement along an arbitrary \(w\in R\) becomes
\[
                         a_w+\ell_w(X)-b_w q_r(X)
\]
on these slices. It is zero at every \(X\), hence zero as a polynomial because its degree in each variable is less than \(q\). The nonzero degree-two part of \(q_r\) forces \(b_w=0\), and the remaining coefficients vanish as well. Thus \(Q_2\) is invariant along \(R\) on the entire space, giving \(r+1+s\le5\) coordinates.

## The five-coordinate case

Assume \(q\ge7\). In the second case above, equality could only occur at \(r=3,\ s=1\). Completing the square in the last coordinate would give \(Q_2=a z^2+C(X,y)\) with \(a\ne0\) and \(C\) affine quadratic. Put \(H(X)=-C(X,-q_r(X))/a\). The absence of common zeros means that \(H\) is everywhere a nonzero nonsquare, and its degree is at most four.

For each \(v\in K^3\), \(H(tv)\) is a constant times a polynomial square in \(t\). Otherwise remove the square part and use the smooth projective model of \(s^2=H(tv)\), which has genus at most one and at most two rational points over infinity. The square factors have no base-field zeros and all finite fibers have no points. This contradicts \(q+1-2\sqrt q>2\). Normalize the square to have constant term one. Writing \(H_j\) for the degree-\(j\) homogeneous part shows its two other coefficients are
\[
   B_1(v)=\frac{H_1(v)}{2H(0)},\qquad
   B_2(v)=\frac{H_2(v)/H(0)-B_1(v)^2}{2}.
\]
Thus \(H=H(0)(1+B_1+B_2)^2\) as polynomials, since equality holds at every point and the degree is below \(q\). If \(B_2\ne0\), compare degree four. That part of \(H\) is a scalar multiple of \(q_r^2\), so \(B_2\) is proportional to \(q_r\) by unique factorization. Then \(1+B_1+B_2\) has rank three and attains zero, a contradiction. If \(B_2=0\), a nonzero \(B_1\) also gives a zero. Hence \(H\) is constant. The polynomial \(C(X,y)-C(0,0)\) is divisible by \(y+q_r(X)\), by monic division in \(y\), and the total degrees force a scalar quotient. Subtracting this multiple of \(Q_1\) from \(Q_2\) gives a zero-free pencil member. This rules out equality in the case with a radical linear term.

In (2), equality requires \(r=2,\ s=1,\ b=0\). A split binary form has a spanning zero level, and every nonzero level has enough points to span the plane when \(q\ge7\). For a split form these levels are hyperbolas with \(q-1\) points. For an anisotropic form they are norm fibers with \(q+1\) points. A nonzero-level conic contains no line, so these point counts imply the asserted span. Hence \(Q_1\) is an anisotropic binary form at its zero level. After choosing \(x,y\) on that form, the restriction of \(Q_2\) to \(x=y=0\) is a zero-free univariate quadratic in a third coordinate \(z\). The difference from this restriction is \(xL+yM\) for affine linear forms \(L,M\). Their classes modulo the linear span of \(x,y,z\), after dropping constants, must be independent or at most four coordinates suffice. Taking these two forms as coordinates and completing the univariate square gives (1). The nonsquare in the binary form and the nonsquare in the univariate constant can be matched by rescaling since they are in the same square class. All affine coordinate shifts can be absorbed in constants of the coordinate expressions, so the dimension statement also holds using linear coordinates.

Conversely in (1), \(Q_1=0\) forces \(x=y=0\), and then \(Q_2=z^2-\nu\ne0\). Every combination with nonzero \(Q_2\) coefficient has a zero by taking \(x=1,\ y=z=v=0\) and solving for \(u\). Multiples of \(Q_1\) have zeros. The homogeneous part of \(Q_2\) has rank five, so it alone needs five coordinates. This construction is valid over every odd field.

## Realization as a Cayley step and a compatibility condition

Take \(\tau^2=\nu\) in the quadratic extension. The polynomial \(P=(Q_1+\tau Q_2)(Q_1-\tau Q_2)\) from (1) is zero-free. Both geometric factors have rank-five leading quadratic parts, hence are absolutely irreducible since the product of two linear forms has rank at most two. They are nonassociate conjugates, so \(P\) is irreducible over \(K\). If a direction annihilates \(P\) by differentiation, coprimeness implies it annihilates each factor, and hence \(Q_2\). Thus \(P\) itself needs all five coordinates. In characteristic greater than five, take any nonzero step \(s\) and a coordinate \(w\) with \(w(s)=1\). The map \(f\mapsto f(\cdot+s/2)-f(\cdot-s/2)\) sends \(w^{k+1}\) to \((k+1)w^k\) plus lower powers. Keeping the other coordinates invariant along \(s\), triangular back substitution realizes \(P\) as the centered difference of a degree-five \(f\). This produces a proper step with the full five-coordinate difference.

For any such maximal-norm step of a quintic, let \(U_s\) be the five-dimensional form space of \(C_s=\partial_s f_5\). A change of basis in the norm pencil puts \(C_s=\alpha A^2+\beta B^2\), where \(A\) is the binary anisotropic form, \(\beta\ne0\), and \(B\) has rank five in \(U_s\). Indeed completing the norm square replaces the rank-five form by itself plus a multiple of \(A\), preserving its rank in (1). If a derivative \(\partial_t C_s\) uses at most two linear forms, it is a product of linear forms over the algebraic closure, or zero. Restrict it to either of the two hyperplanes making up \(A=0\) in the essential five-space. There it equals \(2\beta B\,\partial_t B\), and the restriction of \(B\) has rank at least three. This irreducible quadratic cannot divide a nonzero product of linear forms. Hence \(\partial_t C_s\) vanishes on both hyperplanes, so \(A\) divides it. Since \(A\) and \(B\) are coprime, \(A\) divides \(\partial_t B\), which is linear and therefore zero. The full rank of \(B\) says \(t\) annihilates \(U_s\).

In particular, if another step \(t\) has leading derivative form space \(U_t\) with \(\dim(U_s\cap U_t)\le2\), equality of mixed partials puts \(\partial_t C_s=\partial_s C_t\) in \(\operatorname{Sym}^3(U_s\cap U_t)\). Hence \(t\) annihilates \(U_s\). This gives a genuine constraint across steps for the maximal-norm branch. The remaining graph-level classification requires the interactions with intersections of dimension at least three and the other quartic factor types.
