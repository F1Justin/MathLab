# The seven-element field in arbitrary dimension

**Theorem.** Every proper \(\mathbb F_7\)-valued Cayley colouring of degree at most four has a proper \(\mathbb F_7\)-linear colouring. Together with the explicit quintic plane examples, the least obstructing degree is exactly five in every dimension at least two.

This completes the quartic implication in every field of characteristic greater than three with \(q\equiv1\pmod3\), using the [uniform proof for \(q\ge13\)](quartic-linearization.md). The small-field features are a second kind of binary zero-free cubic, and an exact calculation for the two-dimensional summands that occur in the proof.

## The only extra zero-free cubic

For binary cubics over \(\mathbb F_7\), the [plane argument](../../phase-eleven/cayley/plane-degree.md#a-zero-free-cubic-in-two-variables) allows an irreducible smooth projective cubic with its three rational points at infinity. The binary leading form then splits with three distinct rational factors. Every such form is a scalar and linear change of \(X^3+Y^3\), since any three distinct projective lines in a two-dimensional space can be sent to any other such triple. Translate \(X,Y\) to remove the coefficients of \(X^2,Y^2\). For the remaining
\[
                        X^3+Y^3+aXY+bX+cY
\]
the [exact enumeration](check_binary_seven.cpp) finds a missing value only when \(a=b=c=0\), in which case the missing values are \(3,-3\). Thus the extra zero-free cubics are
\[
     d[(\ell+\beta)^3+(m+\gamma)^3+e],\qquad d\ne0,\quad e=\pm3,
     \tag{1}
\]
with \(\ell,m\) independent. The leading Hessian determinant is a nonzero multiple of \(\ell m\), so the two form lines are determined by the leading cubic.

The binary classification extends to every dimension. Divide out the invariant directions of a zero-free cubic \(P\), with leading cubic \(C\). Suppose \(v\ne0\) is a homogeneous zero of \(C\). For any \(w\) in its tangent hyperplane \(a(w)=\partial_w C(v)=0\), the binary leading cubic on \(Kv+Kw\) has a repeated zero at \(v\) unless it vanishes identically. If it is nonzero, the binary result forces invariance along \(v\) on every affine translate of this plane. That would make \(v\) an invariant direction of \(P\). Hence \(C(w)=0\) for every \(w\) with \(a(w)=0\), including \(w\) proportional to \(v\). The polynomial \(C\) is nonzero, so \(a\ne0\), and \(C\) vanishes identically on the hyperplane and is divisible by \(a\). Here degree three is below the field size, so pointwise vanishing implies the polynomial identity. In particular every nontrivial homogeneous zero is smooth and has a tangent hyperplane that is a linear factor of \(C\).

If the essential dimension were at least three, Chevalley–Warning applied to the homogenization of \(P\) would yield a nontrivial point at infinity, hence a factorization \(C=aQ\) with \(Q\) quadratic. Apply the same theorem to \(Q\) to find a nontrivial homogeneous zero \(w\). If \(a(w)=0\), then \(w\) is singular on \(C\). Otherwise \(w\) has another tangent factor, independent of \(a\), as it vanishes at \(w\). Their intersection contains a nonzero vector and is singular on \(C\). Both cases contradict smoothness of all nontrivial homogeneous zeros. Thus the essential dimension is at most two. At rank two the alternatives are the anisotropic norms and (1).

## Isolated two-dimensional summands

Use \(G=F+T+B\), \(C_s=\partial_s F\), \(Q_s=\partial_s T\) and \(U_s\) as in the [general quartic proof](quartic-linearization.md#compatibility-of-two-different-derivative-spaces). Work on the step span modulo the invariance of \(G\), preserving the original constants \(L(s)\). Every two-dimensional \(U_s\) with an anisotropic norm step isolates all steps with that same \(U_s\). Indeed the mixed-partial incompatibility with steps outside \(U_s\) uses only that the other cubic and quadratic parts use the other form space, which is also true for (1).

Consider a two-dimensional \(U\) all of whose steps are of type (1). Suppose some step \(t\) outside the group does not annihilate \(U\). For every step \(s\) of the group, \(\partial_t C_s=\partial_s C_t\) is then a nonzero square in the common form line, since the two form spaces differ. In the two-cube expression of \(C_s\), a nonzero square derivative forces exactly one cube form to be active on \(t\). That active form lies in \(U\cap U_t\), and the other form is the unique line in \(U\) annihilating \(t\). Therefore all the cube pairs in the group have the same two lines. Equivalently, whenever a group has two different cube pairs, every step outside the group annihilates its form space. This also isolates the group.

In either isolated case, the [splitting argument](quartic-linearization.md#splitting-the-polynomial-into-blocks) separates a binary quartic \(G_U\), with all the steps of the group lying in its two-dimensional complement. Every binary quartic \(G_U\) has a linear functional \(\lambda\) with
\[
         \lambda(u)\in \{G_U(x+u)-G_U(x):x\in\mathbb F_7^2\}
         \quad\text{for all }u\ne0 .                                    \tag{2}
\]
For a nonzero quartic part this is the second [finite calculation](check_binary_seven.cpp). It reduces the 2,801 projectively normalized quartic forms to 23 orbits under invertible coordinate changes, covering scalar multiples as well. For each representative \(F\), translations change its cubic part by the image of \(z\mapsto\partial_zF\). A representative is sufficient for each coset of this image. The quadratic part ranges freely and the linear part translates the desired \(\lambda\). For each of the resulting 487,403 polynomials, the calculation intersects the allowable functionals over all 24 nonzero increments modulo sign. Every intersection is nonempty. A binary polynomial of degree at most three satisfies (2) by the [degree-three theorem](../../../papers/editions/cubic-cayley/cubic-cayley.tex) applied to its suspension \(z+G_U(x)\) and every proper increment of that suspension. In all cases (2) implies \(L(s)+\lambda(\bar s)\ne0\) for every step of the group. [Exact Kanako receipt](../verification/kanako-second.log)

## The remaining cubic derivatives have compatible form lines

After removing the isolated groups, the nonzero \(C_s\) are pure cubes or split cubics of type (1). In any repeated two-dimensional form space the two cube lines are the same, by the preceding removal. Choose a linear representative \(\ell\) for each cube line in the remaining space, and let \(\mathcal L_s\) be the set of one or two representatives used by \(C_s\). Put \(\mathcal L_s=\varnothing\) when \(C_s=0\).

For any two steps \(s,t\), compare \(\partial_t C_s\) and \(\partial_s C_t\). If the spaces coincide, their cube lines coincide, so compare coefficients on the independent squares. If they differ, a nonzero common derivative is a square on their intersection line. Such a square in the span of the two coordinate squares must be the square of one cube line, since a square with both coordinates nonzero has a nonzero mixed coefficient. Therefore a line \(\ell\) used at \(s\) but omitted at \(t\) annihilates \(t\), and for every used line the coefficients satisfy
\[
                    a_{s,\ell}\ell(t)=a_{t,\ell}\ell(s) .
\]
The same equation holds for a zero derivative on either side, including \(C_t=0\). Since the steps span, for each used form \(\ell\) there is a step \(t\) with \(\ell(t)\ne0\), which necessarily uses \(\ell\). Hence \(a_{s,\ell}=a_\ell\ell(s)\) with a scalar \(a_\ell\) independent of \(s\). Integrating in a spanning set of directions shows \(F=\sum_\ell a_\ell\ell^4/4\).

For every step with \(C_s\ne0\), its \(Q_s\) also uses only the squares of its own cube lines. This follows from univariate dependence for a pure cube and the explicit translation in (1) for the split case. Its \(\partial_s B\) belongs to the span of those same lines by the centered difference formula. On two quartic-active steps, their mutual derivatives in degree two or one again give the corresponding coefficient equations, using the annihilation property just proved. For each \(\ell\) a step with \(\ell(t)\ne0\) is quartic-active. Thus there are coefficients \(b_\ell,d_\ell\) so that the derivatives of \(T-\sum_\ell b_\ell\ell^3\) and \(B-\sum_\ell d_\ell\ell^2\) vanish on every quartic-active step.

Write the resulting \(G\) as \(\sum_\ell h_\ell(\ell(x))+G_0(x)\), where each \(h_\ell\) is a univariate quartic and \(G_0\) has degree at most three and is invariant along the span of the quartic-active steps. Each \(h_\ell\) has a common slope \(c_\ell\), by translating away its cubic term and evaluating the increment at the centered points. At any quartic-active step at most two of the \(\ell\)'s change. Those two, when present, are independent, so their separate choices of input giving the common slopes can be made simultaneously. Consequently \(L(s)+\sum_\ell c_\ell\ell(s)\ne0\) at every quartic-active step. This argument allows linear dependencies among the full collection of forms.

Every other step annihilates all the quartic forms. On the quotient by the span of the quartic-active steps, linearize the residual cubic suspension \(z+G_0(x)\) for these other steps, including \((0,\pm1)\). It supplies a functional on the quotient whose contribution vanishes on the quartic-active steps. Adding it to \(L+\sum_\ell c_\ell\ell\) therefore handles both sets of steps. Add the functionals on the isolated summands and lift to the original space. This proves the theorem.
