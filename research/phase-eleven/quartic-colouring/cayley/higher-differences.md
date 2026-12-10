# An exact local classification for higher-degree Cayley colourings

Let \(K=\mathbb F_q\) have odd characteristic. A step \(s\) of a polynomial colouring \(f\) is proper precisely when the centered difference \(P_s(x)=f(x+s/2)-f(x-s/2)\) is zero-free. The quartic-colouring theorems use the local classification of degree-three differences and the symmetry of mixed derivatives. At the next degrees the local problem still has a dimension-independent reduction.

**Theorem.** Suppose \(q\ge4096\). A polynomial of degree four over \(K\) is zero-free exactly in the following cases, up to a nonzero scalar.

1. It is the product of two zero-free quadratics, which may coincide. Each is an irreducible univariate quadratic in a linear form.
2. It is \(N_{\mathbb F_{q^4}/K}(\ell+b)\) for a linear map \(\ell\) of rank at most three and \(b\notin\ell(V)\).
3. It is \(N_{\mathbb F_{q^2}/K}(Q_1+\tau Q_2)\), where \(1,\tau\) is a basis of the quadratic extension and \(Q_1,Q_2\) have no common affine \(K\)-zero. For such a pair, either the \(K\)-pencil contains a zero-free polynomial of degree at most two, or the full pair depends on a common set of at most five linear forms. Five is sharp, with one equality class up to the affine and pencil changes described in the proof. [Sharp pencil bound and equality case](sharp-five-form-quadratic-pencils.md)

Case 3 therefore has a decision with dimension-free finite evaluation after polynomial factorization and linear algebra. Test the pencil first. If no member is zero-free, a pencil with quadratic ranks too high cannot give a proper step. In the remaining case the sharp compression gives at most five variables, with the low-rank member reducing the actual test to at most \(q^3\) univariate or linear fiber checks. The rank criterion and the sharp compression apply to arbitrary affine quadratic pairs over odd finite fields, without the lower bound on \(q\).

## Irreducible factors and their norm forms

For an absolutely irreducible affine factor of degree \(d\le4\), the Cafure–Matera bound is
\[
    \#Z(K)\ge q^{m-2}\big(q-(d-1)(d-2)\sqrt q-5d^{13/3}\big)
\]
in \(m\ge2\) variables. The parenthesis is positive at \(q\ge4096\). For \(d=4\) this follows already from \(4^{1/3}<8/5\), and smaller degrees only improve the bound. In one variable only linear polynomials are absolutely irreducible. Thus every irreducible \(K\)-factor of a zero-free polynomial must split geometrically into a single Frobenius orbit, with scalar normalization of an orbit member. The factors occur with multiplicity one in that irreducible polynomial since the field is perfect. A factor of degree two is the norm of an affine linear factor over the quadratic extension, and it is zero-free exactly when the linear image misses the negative of its shift. Its rank is therefore one, giving the univariate test in case 1. An irreducible quartic has orbit length four with linear members or length two with quadratic members. This yields cases 2 and 3. Conversely each listed factor or norm is zero-free under the given conditions. [Cafure and Matera, Theorem 5.2](https://arxiv.org/abs/math/0405302)

## The quadratic pencil bound

Let \(r(a,b)\) be the rank of the homogeneous quadratic part of \(aQ_1+bQ_2\) for \((a,b)\ne(0,0)\). For each field value \((c_1,c_2)\), the number of points in its fiber is
\[
\begin{split}
 N(c_1,c_2)=q^{m-2}
  +q^{-2}\sum_{(a,b)\ne(0,0)}
       \psi(-ac_1-bc_2)\sum_{x\in K^m}\psi(aQ_1(x)+bQ_2(x)),
\end{split}
\]
where \(\psi\) is a nontrivial additive character. After completing the square in its nondegenerate variables, an inner sum either vanishes due to a nonconstant linear term on the radical, or has modulus \(q^{m-r(a,b)/2}\) by the one-variable quadratic Gauss sum. Consequently the pencil is surjective if
\[
                         (q-1)\sum_{[a:b]\in\mathbb P^1(K)}
                                     q^{-r(a,b)/2}<1 .                  \tag{1}
\]
In particular if all ranks are at least four, the left side is at most \((q^2-1)/q^2<1\). A missing fiber forces a rank \(r\le3\) combination. Subtract the desired fiber constants and put this combination first.

Suppose every pencil member has an affine zero. At a zero of the first combination \(Q'_1\), restrict to the translate of its quadratic radical subject to the linear part vanishing on the displacement. This gives an affine subspace of codimension at most \(r+1\) on which \(Q'_1\) vanishes identically. In any complementary pencil member \(Q'_2\), restriction to the direction of that subspace loses at most twice the codimension in quadratic rank, by deleting rows and columns from a symmetric matrix in a basis adapted to the subspace. If \(Q'_2\) had rank at least \(2r+4\), its restriction would have rank at least two and would attain zero there. For the latter fact, a diagonal binary nondegenerate quadratic represents every field value by intersecting two translates of square sets, and completing the square absorbs the linear part. This would produce a common zero. This single-fiber argument bounds the total number of forms by \((r+1)+(2r+4)=3r+5\le14\). The sharp compression uses the simultaneous constraints from the affine span of all the first member's zeros. A zero-free pencil member in the other case can be tested exactly by the same quadratic analysis, including the constant case. [Sharp five-variable argument](sharp-five-form-quadratic-pencils.md)

## From local tests to global degrees

For degree five differences the same reasoning at \(q\ge16384\) gives either an irreducible norm of an affine linear form from the quintic extension, with linear rank at most four and the shift outside its image, or a product of a zero-free quadratic and a zero-free cubic. Irreducible degree five gives a single orbit of length five because five is prime. In the reducible case the only partition into degrees at least two is two plus three. More generally the displayed point bound reduces every irreducible factor of fixed degree \(d\) over sufficiently large \(q\) to an extension norm \(N_{\mathbb F_{q^e}/K}(Q)\) with \(e>1\) dividing \(d\) and \(\deg Q=d/e\). Zero-freeness is the common-fiber problem for the \(e\) base-field components of \(Q\).

For a candidate colouring \(f\), collect the proper steps using these tests and their negatives. It obstructs linear colouring exactly when this set meets every linear hyperplane. At degree five the unresolved compatibility is now between derivatives producing the two types of affine-linear norms, products of univariate quadratics, and the common quadratic pencils from case 3. The leading forms come from \(\partial_s f_5\) and the neighboring homogeneous parts must satisfy mixed-partial equalities. The [quartic classification](quartic-linearization.md) shows that those equalities can isolate entire low-dimensional blocks. The quadratic-pencil result gives additional rank and joint-fiber constraints for the first case where norm members themselves may be quadratic.
