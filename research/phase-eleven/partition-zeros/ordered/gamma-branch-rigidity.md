# Independence of the moving singularities

For fixed \(j\ge2,\ \kappa>0\), put \(p=j-1\) and
\[
 X(w)=\sum_{h=1}^p w^h/h!,\quad Y(w)=e^w-1-X(w),\quad
 D_t(w)=1-(X(w)+tY(w))/\kappa .
\]
A branch is a holomorphic solution \(w\) of \(D_t(w)=0\), taken
as a germ at a regular parameter, or on a common local
parametrization with \(t\) nonconstant. A constant solution is
called fixed. It obeys \(X(w)=\kappa,\ Y(w)=0\). A moving branch
is nonconstant. The [fixed-shape measure theorem](../../../phase-ten/ordered/fixed-cutoff-zero-measure.md)
already excludes two moving branches having the same modulus on
a planar open set. Real-axis counting requires excluding extra
ties on intervals, which can have planar area zero.

For the differential-transcendence background see
[Ax](https://annals.math.princeton.edu/1971/93-2/p03).
[Jaoui and Kirby, §5.4, Corollaries 5.12 and 5.13](https://arxiv.org/pdf/2510.26248#page=44)
treat the independence of solutions for Lambert's equation and
Kepler's equation. Here the polynomial on the right in (1) depends
on the marking. We also need the restriction on ties of absolute
values after reflection in an arbitrary analytic arc.

**Theorem 1.** Any finite list of distinct moving branches is
algebraically independent over \(\mathbb C(t)\).

**Proof.** The only transcendence result needed is the
differential theorem of Ax, in its one-variable power-series form
[Ax, as stated in Kirby, Theorem 5.2](https://arxiv.org/pdf/1801.08765#page=8).
For \(m\) analytic germs \(u_i\) linearly independent over
\(\mathbb Q\) modulo constants, the transcendence degree over
\(\mathbb C\) of the germs and their exponentials together is
at least \(m+1\). One subtracts the constant terms before applying
the power-series statement. There is one independent variable
and at least one nonconstant germ. The identities below are in the
field of meromorphic germs. Even at a base point with marking 0
or 1, the parameter germ is nonconstant.

Choose a maximal such sublist \(u_1,\ldots,u_m\) from a nonempty
list of moving branches. For all these germs
\[
              e^w=P_t(w),\qquad
 P_t(W)=1+\kappa/t+(1-1/t)X(W)\in\mathbb C(t)[W].                 \tag{1}
\]
The field \(\mathbb C(t,u_1,\ldots,u_m)\) therefore has
transcendence degree exactly \(m+1\), so its listed generators
are algebraically independent. Any remaining branch would be
\(w=c+\sum a_i u_i\), with rational \(a_i\), some nonzero.
For a common positive denominator \(d\), the relation
\[
        P_t(c+\textstyle\sum a_i u_i)^d
            =e^{dc}\prod_i P_t(u_i)^{da_i}
\]
is an identity of rational functions of independent variables.
Comparing pole orders at infinity in each active variable gives
\(pd=pda_i\) since \(\deg P_t=p>0\). Hence every nonzero
\(a_i\) equals 1. Comparing total degrees leaves only one such
variable. Now \(P_t(c+u_i)=e^c P_t(u_i)\). Comparing leading
coefficients gives \(e^c=1\), and a nonconstant polynomial in
characteristic zero has no nonzero translational period. Thus the
branch coincides with \(u_i\), a contradiction. \(\square\)

## Real intervals

On a real parameter interval away from branch
points, use the same letter for each branch and its holomorphic
continuation. Write \(w^*(t)=\overline{w(\bar t)}\). If two moving
branches have the same modulus throughout a subinterval, then
\(ww^*=vv^*\) as germs. Theorem 1 forces equality of the two
unordered pairs, with multiplicities. Thus a persistent moving
tie consists precisely of a conjugate pair. No moving branch can
have constant modulus on such an interval. Nor can a nonreal
moving branch have constant argument, since that would make \(w/w^*\)
constant. These assertions apply also to nonminimal branches.

## Complex arcs

Here is a stronger restriction on the singularity diagram away
from the real axis. Count all fixed solutions of one modulus as
one constant level.

**Theorem 2.** On a nonconstant real analytic parameter arc with
distinct analytic branches, three different moving branches cannot
have the same modulus throughout an open subarc. Two different
moving branches cannot both have the same constant modulus there.

**Proof.** Complexify a regular real analytic arc parameter \(s\).
Let \(t=t(s)\) and \(t^*(s)=\overline{t(\bar s)}\).
For moving branches \(w_i\) over \(t\) set
\(v_i(s)=\overline{w_i(\bar s)}\) over \(t^*\). The \(w_i\) are
algebraically independent over \(\mathbb C(t)\), and separately
the \(v_i\) over \(\mathbb C(t^*)\).

For two branches of fixed modulus \(r\), \(v_i=r^2/w_i\).
Then \(w_1,w_2,v_1,v_2\) are linearly independent over
\(\mathbb Q\) modulo constants by independence of the two \(w_i\).
Ax gives transcendence degree at least five including exponentials,
whereas (1) puts everything in
\(\mathbb C(w_1,w_2,t,t^*)\). This is impossible.

For a triple we have
\[
                  w_1v_1=w_2v_2=w_3v_3=L .
\]
All six germs and their exponentials lie in the field generated
by \(w_1,w_2,w_3,L,t,t^*\). Ax therefore forces at least one
linear relation modulo constants. In that relation the coefficients
of the \(v_i\) cannot all be zero. Substituting \(v_i=L/w_i\)
then expresses \(L\) rationally in the \(w_i\), since the
nontrivial sum of reciprocals does not vanish. Reapplying Ax to
a maximal independent sublist, with the field now generated by
five quantities, gives linear rank at most four modulo constants.
Hence there are two independent relations
\[
       c+\sum_i a_i w_i+L\sum_i b_i/w_i=0,\qquad
       c'+\sum_i a'_i w_i+L\sum_i b'_i/w_i=0 .                   \tag{2}
\]
Here the coefficients other than the constants are rational.
Each of the two arrays \((a_i,a'_i)\) and \((b_i,b'_i)\),
viewed as three columns, has rank two. Otherwise elimination would
give a dependence on one side alone.

Write \(A_i=(a_i,a'_i)\), \(B_i=(b_i,b'_i)\), \(C=(c,c')\).
Eliminate \(L\) and compare Laurent monomials in the independent
\(w_i\). The \(1/w_i\) coefficients give \(\det(C,B_i)=0\),
so \(C=0\). The \(w_l/w_i\) coefficients give
\(\det(A_l,B_i)=0\) for \(l\ne i\).
Relabel so \(B_1,B_2\) are independent. Then \(A_3=0\),
and \(A_1,A_2\) are nonzero multiples of \(B_2,B_1\), respectively,
forcing \(B_3=0\). The constant coefficient now says the two
multipliers are equal. Thus (2) gives \(v_1=c_0 w_2,\ v_2=c_0 w_1\)
for a nonzero rational \(c_0\).

Let \(f=(\kappa-X)/Y\). Then \(t^*=f(c_0 w_i)\) for both
\(i=1,2\). It is algebraic over each \(\mathbb C(t,w_i)\) by
(1) and rationality of \(c_0\). It must be algebraic over
\(\mathbb C(t)\). Indeed otherwise both \(w_i\) would be algebraic
over \(\mathbb C(t,t^*)\), contradicting their independence.
Now \(w_1\) is transcendental over \(\mathbb C(t,t^*)\).
Raising \(e^{c_0 w_1}=P_{t^*}(c_0 w_1)\) to a common denominator
and comparing orders at infinity with \(e^{w_1}=P_t(w_1)\)
gives \(c_0=1\). Hence \(t^*=t\). The identity
\(w_3v_3=w_1w_2\) contradicts Theorem 1 over this same parameter,
whether \(v_3\) is one of the three branches or a further one.
\(\square\)

These conclusions concern simultaneous ties along arcs. Isolated
multiple ties are allowed. A fixed conjugate pair contributes a
single harmonic level, with zero angular variation on a real
interval.
