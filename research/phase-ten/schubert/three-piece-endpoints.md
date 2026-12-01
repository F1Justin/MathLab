# Two cuts in a finite Jacobi convolution

Fix a real $r$ with $-1<r<1$. Write $D(w)=1-2rw+w^2$, $B(w)=\sqrt{D(w)}=\sum_{k\ge0} b_k w^k$, with $B(0)=1$. Index two cut positions by $a\le a+b\le N=a+b+c$. The three-piece term in the empty Schubert mask has the same two-cut pattern as
\[
 T_{abc}=\sum_{i=0}^{a}\ \sum_{j=0}^{a+b-i} b_i b_j b_{N-i-j},\qquad a,b,c\ge0.
\]
The one-cut formula gives an exact sum of length $b+1$ and at most three additional terms. A second endpoint formula of the usual Jacobi form encounters a diagonal pole that survives every polynomial in the three index operators. The conclusion applies with $r$ held fixed while the three lengths vary independently.

## What the first primitive sums

Set $P_{uv}=\sum_{i=0}^u b_i b_{u+v-i}$ and $d_m=[w^m]D(w)$. Partition the defining sum for $T$ by last-segment length $k=N-i-j$. For $c\le k\le b+c$ the first cut is active. Above $b+c$ it contains the complete convolution at degree $N-k<a$. Thus
\[
 T_{abc}=\sum_{k=c}^{b+c} b_kP_{a,b+c-k}
           +\sum_{m=0}^{a-1}d_m b_{N-m}.                         \tag{1}
\]
For $a+b+c-k\ge3$ the [finite Jacobi primitive](finite-prefix-primitive.md) evaluates each $P$ in a fixed number of endpoint products. The three exceptional total degrees use their defining finite sums. In particular every fixed gap $b=K-H$ admits a finite endpoint formula whose length depends on that gap.

Here is an independent algebraic check of the primitive. For $X=D(x),Y=D(y)$ and $E=x\partial_x+y\partial_y$, radial differentiation of $B(x)B(y)$ three times gives
\[
 \frac{(XY)^{5/2}}{3(1-r^2)}E(E-1)(E-2)(B(x)B(y))=
 -x^3(x-r)Y^3+x^2y(y-r)XY^2+xy^2(x-r)X^2Y-y^3(y-r)X^3.
\]
Grouping the first two monomials and the last two factors the numerator as $(xY-yX)(xY+yX)\{y(y-r)X-x(x-r)Y\}$. The first factor equals $(x-y)(1-xy)$ and the last equals $(y-x)(x+y-r(1+xy))$. Multiplication by $-y/(x-y)$ gives precisely equation (1) of the linked primitive, including its sign. The one-cut shift by two removes the two terms $b_{n+4}, b_1 b_{n+3}$ in its excursion formula.

## The second divided difference

For $F(w)=\sum f_jw^j$ write $\mathcal D_{u,v}F=(uF(u)-vF(v))/(u-v)$. Its $u^p v^q$ coefficient is $f_{p+q}$. The two-cut generating function is
\[
 \mathcal T(x,y,z)=\frac{B(x)}{x-y}
 \left\{xB(x)\frac{xB(x)-zB(z)}{x-z}
       -yB(y)\frac{yB(y)-zB(z)}{y-z}\right\}.                  \tag{2}
\]
Indeed the monomial belonging to the segments $i,j,k$ and slack variables $\mu=a+b-i-j,\lambda=a-i$ is $x^{i+\lambda}y^{j+\mu-\lambda}z^{k-\mu}$, where $0\le\mu\le k$ and $0\le\lambda\le j+\mu$. Summing first in $\lambda$ and then in $\mu$ gives (2). The resulting difference is an ordinary power series even though its four displayed summands upon expansion have diagonal denominators.

The three independent square roots define an extension of $\mathbb C(x,y,z)$ with sign changes in each variable. Independence follows by taking valuation at a simple zero of $D$ in each variable separately. The component odd under each of the three sign changes is
\[
 C(x,y,z)=\frac{yz B(x)B(y)B(z)}{(x-y)(y-z)}.                 \tag{3}
\]
The other three terms in (2) each depend on square roots from at most two distinct variables. Every sign change commutes with the Euler derivations $E_u=u\partial_u$.

**Theorem.** For every nonzero $P\in\mathbb C[X,Y,Z]$, the three-root component of $P(E_x,E_y,E_z)\mathcal T$ has a pole along $x=y$ on the sheet $B(x)=B(y)$.

**Proof.** At a generic point of that diagonal take local coordinates $v=\log(x/y),\ u=\log y,\ w=\log z$. Then $E_x=\partial_v,\ E_y=\partial_u-\partial_v,\ E_z=\partial_w$. Equation (3) has the expansion
\[
 C=v^{-1}A(y,z)+O(1),\qquad A(y,z)=\frac{zD(y)B(z)}{y-z}.
\]
Expand in $|z|<|y|$. For all integers $M\ge1,L\ge2$ one obtains
\[
 [y^{-M}z^{M+L}]A=\sum_{h=0}^2d_h b_{L-h}=[w^L]D(w)^{3/2}.     \tag{4}
\]
The right side is nonzero for infinitely many $L$, since the two simple zeros of $D$ give $D^{3/2}$ a branch point. For each such $L$ the support contains the infinitely many integer points $(-M,M+L)$ on the affine line $s+t=L$. Infinitely many distinct parallel lines force any polynomial vanishing on the support to be zero. Hence $A$ has no nonzero polynomial annihilator in the tangential Euler operators $\partial_u,\partial_w$.

Write $P(\partial_v,\partial_u-\partial_v,\partial_w)=\sum_{j=0}^d p_j(\partial_u,\partial_w)\partial_v^j$ with $p_d\ne0$. The coefficient of $v^{-d-1}$ is $(-1)^d d!\,p_d(\partial_u,\partial_w)A$, which is nonzero by (4). This proves the theorem. Neither a higher Euler order nor anisotropic choices of the index polynomial eliminate this pole.

## Which finite endpoint formulas are excluded

For a univariate sequence $f_m$ allow any ordinary generating function in $\mathbb C(w,\sqrt{D(w)})$ regular at the origin. Arbitrary fixed integer shifts of its indices are included by setting negative subscripts to zero and adjusting finitely many initial terms. This class includes all fixed integer shifts of the half-integral Gegenbauer orders. With $n_1=a,n_2=b,n_3=c$, consider finite sums of terms
\[
 q(a,b,c)\prod_{I\in\pi} f^{(I)}_{\sum_{m\in I} n_m},          \tag{5}
\]
where $q$ is rational and $\pi$ is any set partition of $\{1,2,3\}$. The functions and sequences can depend on the fixed argument $r$. Formula (5) allows singleton endpoint products, products at a merged pair and the complementary endpoint, and total-degree coefficients.

**Corollary.** The array $T_{abc}$ admits no representation of the form (5), even if it is required only for all sufficiently large $a,b,c$, away from zeros of the rational denominators.

**Proof.** Clear the common denominator in (5), squaring it if its lattice zeros have been excluded so that both cleared sides vanish there. Each remaining polynomial multiplier in the indices acts on the generating function as that polynomial in $E_x,E_y,E_z$. For a block with two indices its generating function is $\mathcal D_{x,y}F$. For a block with three indices it is
\[
 \sum_{s\in\{x,y,z\}}\frac{s^2 F(s)}{\prod_{t\in\{x,y,z\},\ t\ne s}(s-t)}.
\]
Both identities follow by expanding a monomial and hold for each admitted sequence. Each summand for a nonsingleton block uses a radical in at most one of that block's variables. A partition with at most two blocks therefore has zero three-root component. For three singleton blocks that component is a product of univariate meromorphic functions, and the generic diagonal $x=y$ is regular. Euler differential operators preserve both properties.

If the equality is only required on $a,b,c\ge m_0$, first discard the finitely many coefficient slices of degrees less than $m_0$ in each variable, using inclusion–exclusion. A discarded slice of either side is polynomial in at least one of the variables and its coefficients belong to the quadratic fields of the remaining variables. For the left side this also follows from (2) by extracting the fixed-degree coefficient using a Taylor expansion in that variable about zero, with the other two variables generic. Each discarded slice thus has zero three-root component. Applying the theorem to the cleared left side gives a contradiction.

The same obstruction holds for the actual excursion kernel $A(w)=2(B(w)-1+rw)/((1-r^2)w^2)$. For an empty mask with positive first and middle segment use $F_1=F_2=A-1,\ F_3=A$ in the slack calculation. The only summand that can contribute the three-root component is $yz F_1(x)F_2(y)F_3(z)/((x-y)(y-z))$. Its component is a nonzero constant times $(xyz)^{-2}C$, so the residue support translates by a fixed lattice vector. For a short mask replace $F_1$ by $p_S A-q_S$. The residue acquires the factor $p_S(y)$, and the support calculation gives the coefficients of $p_S(w)D(w)^{3/2}$ after the same monomial shift. Every listed mask has $p_S(0)=1$, hence this function still has a branch point. [Two-flag cut formula and mask polynomials](../../phase-nine/schubert/two-flag-theorem.md)

The other three inclusion–exclusion terms in the mixed board coefficient cannot cancel this component. Indeed, for a general three-segment generating function $\Phi(u,v,w)$ the slack calculation giving (2) takes the form
\[
 \frac{x^2\Phi(x,x,x)-xz\Phi(x,x,z)}{(x-y)(x-z)}
 -\frac{y^2\Phi(x,y,y)-yz\Phi(x,y,z)}{(x-y)(y-z)}.
\]
Before the restrictions on the first two positive lengths, their weights at lengths $i,j,k$ are respectively $F_{i+j+k,S}$, $F_{i,S}A_{j+k}$, and $F_{i+j,S}A_k$. The sequence of $F_{m,S}$ may be extended arbitrarily through the fixed initial range $m\le s$. Each generating function is a product of divided differences of at most two univariate sequences in the quadratic field. Removing $i\le s$ or $j=0$ amounts to finitely many slices and preserves this property as a sum of terms involving at most two independent radicals. Substituting coincident variables in a divided difference differentiates the corresponding univariate function and thus still uses the same quadratic field. Consequently these three terms have zero three-root component after the slack transformation. The full mixed polynomial $M_{N,S,a,a+b}$ therefore obeys the same endpoint obstruction for each of the four masks. The grouped coefficient $M_{\{1\}}+M_{\{2\}}$ retains the obstruction since the residue multiplier $p_{\{1\}}+p_{\{2\}}$ has constant coefficient two.

There is also a constructive consequence for finite boards. Write $P^{U,V}_{h,N-h}=\sum_{i=0}^h u_i v_{N-i}$ for any admissible segment series. For the three segment series just given, $F_i$ and all products $F_iF_j$ belong to the ring $\mathbb C[w,w^{-1}]+B(w)\mathbb C[w,w^{-1}]$ because $B^2=D$. Each such $P$ therefore reduces to a fixed number of shifted one-cut Jacobi primitives and fixed-length boundary terms. To see this explicitly, expand the Laurent polynomials and shift the summation index separately in each product $b_{i+h}b_{N-i+k}$, with $b_m=0$ for $m<0$. Each fixed shift changes the lower and upper ends by only a fixed number of terms. Laurent-polynomial parts themselves give finitely supported sequences.

For the two-cut sum $T(F_1,F_2,F_3)$ the following three identities count primitives by the three gaps, with $f^{(h)}_i=[w^i]F_h$:
\[
\begin{aligned}
 T&=\sum_{i=0}^{a}f^{(1)}_i P^{F_2,F_3}_{a+b-i,c},\\
 T&=\sum_{k=c}^{b+c} f^{(3)}_k P^{F_1,F_2}_{a,b+c-k}
              + P^{F_1F_2,F_3}_{a-1,N-a+1},\\
 T&=P^{F_1,F_2F_3}_{a,N-a}
              -\sum_{k=0}^{c-1} f^{(3)}_k P^{F_1,F_2}_{a,N-a-k}.
\end{aligned}                                                     \tag{6}
\]
Set a prefix with upper end $-1$ to zero. The last line first sums all possible final lengths, then removes $k<c$. Thus every mask can be evaluated using at most $\min(a+1,b+2,c+1)$ two-series primitives. Every fixed first height, separation, or final deficit gives a uniform finite formula throughout that strip.

The theorem concerns an identity in independent lengths at a fixed Jacobi argument. Restriction to the roots of the rank-dependent Jacobi polynomial can introduce extra identities. Algebraic functions of overlapping length sums, other special functions, and finite-order index recurrences also lie outside (5). Formula (1) remains an exact reduction valid throughout the independent-index problem.

## The continuous Bessel double cut

Let $g(t)=2J_1(t)/t$ with $g(0)=1$. For independent nonnegative gaps $a,b,c$ and $N=a+b+c$ put
\[
 I(a,b,c)=\int_0^a\int_0^{a+b-s} g(s)g(t)g(N-s-t)\,dt\,ds .
\]
The same obstruction applies to continuous endpoint expressions $q(a,b,c)\prod_{J\in\pi}h_J(\sum_{j\in J} n_j)$ when the $h_J$ are locally integrable, exponentially bounded functions whose Laplace transforms belong to $\mathbb C(p,\sqrt{p^2+1})$. This includes $g$ and all its time derivatives. Here equality would be required for all positive independent gaps, so the statement leaves open identities on a prescribed total-length surface.

Indeed the series for $J_1$ gives, for $p>1$, the convergent Laplace expansion
\[
 F(p)=\int_0^\infty e^{-pt}g(t)\,dt
 =\frac1p\sum_{k\ge0}\frac{1}{k+1}\binom{2k}{k}
       \left(-\frac1{4p^2}\right)^k=2(\sqrt{1+p^2}-p).
\]
Using the same slack variables as in (2), now integrating in them, gives for distinct sufficiently large positive $p,q,r$
\[
 \widehat I(p,q,r)=\frac{F(p)}{p-q}\left\{
 \frac{F(q)(F(r)-F(q))}{q-r}-\frac{F(p)(F(r)-F(p))}{p-r}\right\}.
\]
All interchanges are justified by the absolute convergence of the Laplace integrals for large transform variables. The component odd in each of the three radicals is
\[
 \frac{8\sqrt{p^2+1}\sqrt{q^2+1}\sqrt{r^2+1}}{(p-q)(q-r)} .
\]
After clearing a rational denominator in the gaps, the resulting polynomial in gaps acts as a nonzero constant-coefficient polynomial in $-\partial_p,-\partial_q,-\partial_r$. Resolve it by powers of $\partial_{p-q}$ in coordinates $p-q,q,r$. At the highest possible pole along $p=q$ its tangential coefficient acts on $8(q^2+1)\sqrt{r^2+1}/(q-r)$. If that coefficient annihilated this residue, separating the highest normal derivative again in the coordinates $q-r,r$ would give a nonzero constant-coefficient ordinary differential operator annihilating $(r^2+1)^{3/2}$. Every solution of such an ordinary differential equation extends to an entire exponential polynomial, whereas this germ has a branch point at $r=i$. Thus the three-radical component retains a pole along $p=q$.

A block $h(a+b)$ has transform $(\widehat h(q)-\widehat h(p))/(p-q)$, and a three-variable sum uses its iterated divided difference. The same block-count argument as for (5) now contradicts this diagonal pole. Replacing the first factor $g(s)$ by $g'(s)$ multiplies the three-root component by $p$, because the transformed first factor is $pF(p)-1$. The final residue becomes $r(r^2+1)^{3/2}$, which has the same branch obstruction. These are the two unnormalized kernels in the [continuum Schubert tests](incomplete-convolution.md).
