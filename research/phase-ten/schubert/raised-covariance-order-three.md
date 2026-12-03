# The actual Schubert covariance weights are totally nonnegative of order exactly three

For every total degree \(k\ge2\), let \(p_j(l)\) be the normalized degree-\(k-2l\) linearization probability of \(A_j A_{k-j}\), where \(A_i=P_i^{(1,1)}/(i+1)\). Define \(T_j(q)=\sum_{l>q}p_j(l)\) for \(1\le j\le h=\lfloor k/2\rfloor,\ 0\le q<h\). Every minor of \(T\) of order at most three is nonnegative, including minors touching its triangular support. The same holds for the exact raised Jacobi mixture coefficients of \(A_j A_{k-j}-A_k\). The earlier [degree-14 fourth minor](gegenbauer-consecutive-minors.md) is strictly negative, so three is the largest possible order uniformly in \(k\). The underlying product matrix itself already has a negative third minor at \(k=8\).

Write \(x_t=t(k-t)\), an increasing function for \(t\le k/2\). The [normalized linearization formula](balanced-covariance.md) separates its fixed \(l\) column as
\[
  p_j(l)=c_l\,\frac{j!(k-j)!}{(3)_j(3)_{k-j}}\,
      \frac{(3/2)_{j-l}(3/2)_{k-j-l}}{(j-l)!(k-j-l)!},
       \qquad c_l>0,\quad j\ge l .
\]
Outside the support take \(p_j(l)=0\). Fix three consecutive columns \(q,q+1,q+2\), write \(m=q+1\), \(u=x_m,\ v=x_{m-1/2}\), and \(N(x)=(x-x_{-1})(x-x_{-2})\). Subtracting consecutive tail columns changes them to \(p_j(m),p_j(m+1),T_j(q+2)\), with unchanged determinant. If any selected row has \(j<m\), the original three entries on that row vanish. On \(j\ge m\), divide by the positive \(p_j(m)\). The first two resulting entries are one and a positive constant times
\[
                       z=\frac{x_j-u}{x_j-v}.
\]
The formula is valid also when \(j=m\). It follows from the adjacent product-column ratio with parameter \(\lambda=3/2\).

## A positive resolvent for the reciprocal column

Up to a constant depending on \(k,m\), the reciprocal of \(p_j(m)\) is
\[
 N(x_j)\,
 \frac{\Gamma(j-m+1)}{\Gamma(j-m+3/2)}
 \frac{\Gamma(k-j-m+1)}{\Gamma(k-j-m+3/2)}.
\]
The polynomial \(N\) comes from \((j+1)(j+2)(k-j+1)(k-j+2)\). The beta integral and the positive binomial series of \((1-t)^{-1/2}\) give
\[
 \frac{\Gamma(y+1)}{\Gamma(y+3/2)}
      =\frac1{\sqrt\pi}\sum_{i\ge0}
              \frac{(1/2)_i}{i!}\frac1{y+1+i},\qquad y\ge0 .
\]
Use this expansion for both factors, then symmetrize in the two summation indices. For \(\alpha,\beta\in\{m-1,m-2,\ldots\}\), \(d=k-j\), \(x=x_j\), the exact identity is
\[
 \frac1{(j-\alpha)(d-\beta)}+\frac1{(j-\beta)(d-\alpha)}
 =
 \frac{k-2\alpha}{k-\alpha-\beta}\frac1{x-x_\alpha}
 +\frac{k-2\beta}{k-\alpha-\beta}\frac1{x-x_\beta}.
\]
For \(\alpha=\beta\) it follows directly as well. The two weights are positive. Tonelli therefore gives, at \(x_j\) for real \(m\le j\le k/2\),
\[
         \frac1{p_j(m)}=N(x)\sum_{t=m-1,m-2,\ldots}\frac{b_t}{x-x_t},
                     \qquad b_t>0 .                                    \tag{1}
\]
The coefficients absorb the positive column normalization. They are finite and \(\sum_{t}b_t/(1+|x_t|)<\infty\) after omitting finitely many indices: evaluate the positive series at any fixed \(x\ge u\). Hence the resulting series is meromorphic with simple poles at the indicated \(x_t\), locally normally convergent off them. Formula (1) permits analytic continuation near every integer \(j=0,\ldots,m-1\). One may first continue in \(j\) in \(x=j(k-j)\); the beta-ratio product agrees by the identity theorem, and \(k-2j>0\) at those integers.

For \(l<m\), the adjacent product ratios give the rational identity
\[
 \frac{p_j(l)}{p_j(m)}
   =c_{l,m}\prod_{i=l}^{m-1}\frac{x-x_{i-1/2}}{x-x_i}.
\]
These terms are constants plus simple fractions on the finite set of poles \(x_0,\ldots,x_{m-1}\). All of those poles cancel exactly in
\[
 B(x)=\frac{1-\sum_{l<m}p_j(l)}{p_j(m)} .
\]
Indeed at any integer \(t\in[0,m-1]\), the continued \(p_j(m)\) has a simple zero at \(j=t\) because \(1/\Gamma(j-m+1)\) does, and the half-integer numerator stays finite and nonzero. The same continuation of \(p_j(l)\) at \(j=t\) gives its actual probability for \(l\le t\) and vanishes for \(l>t\). Its sum over \(l<m\) equals one by normalization of that actual small row. This proves cancellation, including \(t=0\), where the degree-zero product is deterministic.

## Convexity and all minors

Consequently \(B(x)\), up to an additive constant, is the sum of the following functions, with their positive \(b_t\):
\[
   \frac{N(x)-N(x_t)}{x-x_t}\quad(0\le t<m),\qquad
   \frac{N(x)}{x-x_t}\quad(t=-1,-2,-3,\ldots).                       \tag{2}
\]
The first functions are linear in \(x\) with slope one. For \(t=-1,-2\), the second functions have that same form because \(N(x_t)=0\). Now \(x=v+(u-v)/(1-z)\) is strictly convex and increasing in \(z\). For \(t\le-3\) set \(w=x_t\); then \(w<x_{-2}<x_{-1}<0\) and \(0<N(w)<w^2\). Division of the quadratic by \(x-w\) gives
\[
 \frac{d^2}{dz^2}\frac{N(x)}{x-w}
     =\frac{2(u-v)}{(1-z)^3}
         \left[1-\frac{(v-w)N(w)}{(x-w)^3}\right]>0 .
\]
Indeed \(x\ge u>v>0>w\), so \(x-w>|w|\) and \(x-w>v-w\). Every summand in (2) is strictly convex on the common \(z\) interval. Pointwise convergence of the positive tail there suffices for convexity of the sum; strictness follows already from one summand with positive coefficient.

Finally \(T_j(q+2)/p_j(m)=B(x)-1-p_j(m+1)/p_j(m)\), i.e. the strictly convex function just obtained minus an affine function of \(z\). For three increasing rows \(j\ge m\), the determinant with columns \(1,z,T_j(q+2)/p_j(m)\) is strictly positive by the strict inequality between successive divided differences. This proves positivity on every consecutive triple supported at its first column. Order two was proved by the [likelihood-ratio property](balanced-covariance.md), and entries on the active diagonal are positive. For each consecutive block through order three, a strict minor exists on the corresponding staggered diagonal rows \(j=q+1,\ldots,q+r\). The [Gaussian smoothing and consecutive-column criterion](gegenbauer-consecutive-minors.md) therefore yields nonnegativity on every column set by Cauchy–Binet and passage to the limit. Multiplication by \(2(k-2q+1/2)/(j(k-j))\) passes to the physical covariance probabilities by positive row and column scalings. The recorded negative fourth minor proves optimality.

In particular two changes of sign in the raised Jacobi sequence can now be controlled after averaging over all balances using this exact finite-rank kernel. No ambient rank limit, numerical tabulation, or conjectured sign hypothesis enters the proof.
