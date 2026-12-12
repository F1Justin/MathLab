# All orders at cutoff two throughout the unit Gamma interval

For a partition of \([n]\) with \(b\) blocks let \(k\) count its nonsingleton blocks. Give it weight \((a)_b/a^b\), using a rising factorial, and let \(R_n(t)\) be the weighted sum of \(t^k\).

**Theorem.** For every \(0<a\le1\) and every \(n\ge0\), \(R_n\) has \(\lfloor n/2\rfloor\) simple negative roots. For both \(s=1,2\), \(R_n,R_{n+s}\) strictly interlace, with the later rightmost root farther right. Constant rows have empty root lists.

For \(a=1\) see also [Abdelli and the ordered literature](https://www.symmetricfunctions.com/realRootedSetPartitions.htm). The [ordered endpoint](../../../phase-nine/ordered/schubr-audit.md) and the [small-shape interval](../../../phase-ten/ordered/quadratic-interlacing-window.md) were known. The [uniform eventual theorem](../../../phase-ten/ordered/quadratic-unit-shape-interlacing.md) gave no numerical onset. Here one two-dimensional transfer works even at the coalescing poles and as \(a\downarrow0\). Its inverse is controlled by switching the sign of an exponent. No estimates of the distance between roots are needed.

## Where a first contact can occur

Set
\[
 P_n(a,x)=a^{n-1}R_n(2x/a)=\frac{n!}{a}[w^n](1-w-xw^2U(aw))^{-a},
 \qquad U(v)=2(e^v-1-v)/v^2 .
\]
Take \(n\ge1\). By the [circle limit](../../../phase-nine/ordered/strong-mixing.md), \(P_n\) extends polynomially to \(a=0\) with full degree and positive leading and constant coefficients. Both shifts interlace strictly there. The same two coefficient signs persist throughout. For a fixed pair starting at \(n\ge2\) a first loss of strict interlacing along this path forces a common negative root. In fact even a double root of one member traps a root of the other between its two approaching roots. The cases starting at 0 or 1 involve only constants and a linear row.

Write \(x=-ba^2/2,\ b>0\) and \(v=aw\). Then the denominator is
\[
 D(v)=1-v/a+b(e^v-1-v).
\]
There can be no row zero if \(D\) has a positive real zero \(r\). Indeed \(D(rz)/(1-z)\) has constant term 1 and strictly negative coefficients in every positive degree, by summing the omitted positive tail at \(r\). Its power \(-a\), multiplied by \((1-z)^{-a}\), has positive coefficients.

When \(D\) has no positive real zero, use the [elementary Lambert parametrization](../../../phase-ten/ordered/quadratic-all-shapes-asymptotic.md#the-nearest-roots-of-the-denominator). For clarity put
\[
 \alpha=a(b-1)/(ab+1),\quad T=(a+\alpha)e^{-\alpha}/(1+a).
\]
The equation is \((v+\alpha)e^{-(v+\alpha)}=T\) with \(-a<\alpha<1\). There are no nonpositive real zeros either, hence \(T>1/e\). In the upper half-plane \(y=\Im v\) satisfies
\[
 v+\alpha=y\cot y+iy,\qquad (y/\sin y)e^{-y\cot y}=T,\qquad \sin y>0.
\]
There is one solution in each \(2l\pi<y<(2l+1)\pi,\ l\ge0\), by the positive logarithmic derivative \(((y\cot y-1)^2+y^2)/y\) and endpoint limits. All are simple. Write the first as \(h e^{i\theta}\), \(h>0,\ c=\cos\theta\). Its real part is positive by \(e^{\Re v}\sin y=(1+1/(ab))y\). Thus \(0<c<1\). Factor
\[
 D(hz)=Q(z)H(z),\qquad Q(z)=1-2cz+z^2,\qquad H(0)=1 .
\]

## The cofactor at every negative mark

The coefficient \(H_1=[z]H\) satisfies
\[
                 h/5 < H_1\le h/3,\qquad h\le(5/3)c.                 \tag{1}
\]
Indeed the two roots are \(p=hc+iy,\bar p\). Dividing the exponential minus its linear interpolant by \((v-p)(v-\bar p)\) gives the second divided difference. Integrating the exponential on the interpolation simplex gives
\[
 H(z)=\frac{\int_0^1 e^{htz} e^{hc(1-t)}\sin(y(1-t))/y\,dt}
             {\int_0^1 e^{hc(1-t)}\sin(y(1-t))/y\,dt}.
\]
This also follows by first integrating between the two conjugate nodes and then integrating in \(t\). In particular \(H_1/h\) is the mean of \(t\) for a positive density. Comparing linear terms gives \(H_1=2c-h/a>0\), whence \(h\le2c\) and \(y=h\sin\theta\le1\). In \(u=1-t\), the density relative to \(u\,du\) is proportional to \(e^{hcu}\operatorname{sinc}(yu)\). This ratio is increasing since \(1-s\cot s\le 2s^2/5\) on \([0,1]\) (use \(\sin s-s\cos s\le s^3/3,\ \sin s\ge5s/6\)) and \(hc\ge h^2/2\). Relative to \(u e^{2u}\,du\) it is decreasing. The two comparison means of \(t\) are \(1/3\) and \(2/(e^2+1)>1/5\). These monotone density comparisons follow by integrating the product of differences of two monotone functions against two independent copies. Finally \(2c=h/a+H_1\ge6h/5\).

The entire function \(H\) has order at most one. Hadamard factorization with genus-one factors gives, for \(k\ge2\),
\[
 |[z^k]\log H|\le\frac2k\sum_{l\ge1}(h/(2\pi l))^k
              \le \frac{10}{3k}(5c/18)^k .
\]
Indeed the other poles of the reciprocal have imaginary parts in the unscaled variable exceeding \(2\pi l\) in absolute value, and \(\zeta(2)<5/3\). Write \(v_i=[z^i]H^{-a}\). By exponentiation, for either sign and \(i\ge1\),
\[
 |[z^i]H^{\pm a}|\le a c^i V_i,\qquad
 V(z)=\sum V_i z^i=\exp\left(\frac{5z}9+\frac{10}3
                  \sum_{k\ge2}\frac{(5z/18)^k}{k}\right).            \tag{2}
\]

## A uniformly invertible two-row transfer

Put \(b_m=(a)_m/m!\), \(g_m=[z^m]Q^{-a}/b_m\) and \(F_m=[z^m]D(hz)^{-a}/b_m\). In these expressions coefficient extraction precedes division by \(b_m\). Thus
\[
 g_{m+1}=2c g_m-(1+\epsilon_m)g_{m-1},
 \quad\epsilon_m=\frac{a(1-a)}{(m+a)(m+a-1)},\quad
 F_m=\sum_{i=0}^m v_i q_{m,i}g_{m-i},\qquad q_{m,i}=b_{m-i}/b_m.       \tag{3}
\]
The exact relation is \(F_m=(h/a)^m aP_m(a,x)/(m!b_m)\) for \(m\ge1\). The recurrence follows by differentiating \(Q^{-a}\) and dividing by the rising factorial coefficients. For \(m\ge1\) one has \(1+\epsilon_m=m(m+2a-1)/((m+a)(m+a-1))\), including \(\epsilon_1=(1-a)/(1+a)\). The state \(u=(g_n,g_{n+1})^t\) is nonzero by backwards iteration to \(g_0=1\).

We bound two linear maps on arbitrary real states \(u\), extending (3) backwards as far as \(g_0\) and forwards once. Their first output is \(F_n\). Their respective second outputs are
\[
           F_{n+1},\qquad \frac{F_{n+2}+(1+\epsilon_{n+1})F_n}{2c}.
                                                                    \tag{4}
\]
A common zero for the relevant shift would give a kernel vector. Use the maximum norm on states and the corresponding maximum absolute row-sum norm on matrices.

The comparison map is \(M=\sum_{i\ge0}v_i S^i\), where
\[
                  S=\begin{pmatrix}2c&-1\\1&0\end{pmatrix}.
\]
This is the backward shift for the recurrence with \(\epsilon_m=0\). Its powers have norms at most \(2i+1\) by \(|\sin((l+1)\theta)/\sin\theta|\le l+1\). The inverse of \(M\) is obtained by using the coefficients of \(H^a\) in place of \(v_i\), since both expansions converge absolutely and multiply to the identity. Consequently
\[
              \|M^{-1}\|\le\sum_{i\ge0}(2i+1)V_i<29/5 .             \tag{5}
\]
For the second expression in (4), its comparison version agrees termwise with the second row of \(M\), since a solution \(p\) of the constant recurrence satisfies \(p_{n+2-i}+p_{n-i}=2c p_{n+1-i}\) at all integer indices.

Take \(N=22,\ n\ge N\). Define
\[
 e_l=\begin{cases}1&l=1,\\1/(4l(l-1))&l>1,\end{cases}
 \quad A_i=\begin{cases}i/[4(N-i)]&1\le i<N,\\i&i\ge N,\end{cases}
 \quad L_i=\max(N,i),\quad
 B_i=\prod_{k=1}^i(1+(i-k+1)e_{L_i-k+1}).
\]
Here \(\epsilon_l\le e_l\). For \(m\ge N,\ 1\le i\le m\),
\(a|q_{m,i}-1|\le A_i\). If \(i<m\) bound the product of \(\ell/(\ell-1+a)\) over \(m-i<\ell\le m\) by \(1+(1-a)i/(m-i)\), using convexity in \(a\) and the endpoint values. For \(i=m\), \(a q_{m,m}\le m\).

For \(\|u\|\le1\) let \(p_n,p_{n+1}\) be the same state, propagated by the constant recurrence. For any backward distance \(0\le d\le\min(i,n)\),
\[
 |g_{n-d}|\le(2i+1)B_i,\qquad
 |g_{n-d}-p_{n-d}|\le(2i+1)(B_i-1).                                  \tag{6}
\]
To see this first use the actual distance \(d\) and \(n\) in place of \(i,L_i\) in the product. The exact identity with \(U_l(c)=\sin((l+1)\theta)/\sin\theta\) is
\[
 g_{n-d}=p_{n-d}-\sum_{k=1}^d U_{d-k}(c)\epsilon_{n-k+1}g_{n-k}.
\]
Move the term \(k=d\) to the left. Inductively bounding the terms with \(k<d\) gives the first inequality, already with the product through \(d-1\), by expanding a product as one plus the sum of each increment times the preceding product. Substitution in the full sum gives the second, now with the product through \(d\). In comparing products, count factors from the terminal end. Their weights are \(l+1\) at offsets \(0\le l<d\) with denominator index \(n-d+1+l\ge L_i-i+1+l\). This proves (6) even when \(i>n\).

For any of \(m=n,n+1,n+2\) and \(i\ge1\), the term involving \(g_{m-i}\) is therefore covered by (6), or is the unchanged state coordinate \(g_{n+1}\). With the extra multiplier \(1+\epsilon_{n+1}\) when present, the absolute error in that term against \(v_i p_{m-i}\) is at most
\[
       c^i V_i(2i+1)\big((1+A_i)B_i(1+e_{N+1})-1\big).
\]
Indeed, writing \(X=1\) or \(1+\epsilon_{n+1}\), use
\[
 a|qXg-p|\le a q X|g-p|+a(qX-1)|p|,\qquad a(qX-1)\le(1+A_i)X-1.
\] If \(i>m\) only the comparison term remains and \(A_i\ge1\). The zeroth terms match exactly, including in (4) by (3). For the sum in the numerator of (4) the factor \(c^i\) pays for division by \(c\). Each map consequently differs from \(M\) in norm by at most
\[
       \sum_{i\ge1} V_i(2i+1)\big((1+A_i)B_i(1+e_{N+1})-1\big)<1/6.  \tag{7}
\]
The product of (5) and (7) is less than one. Both maps are invertible.

The [rational checker](check_two.py) sums (5) and (7) through 50. For the rest, \(V_i\le16/2^i\) from \(V(2)<16\), bounding \(1/k\) by \(1/3\) for \(k\ge3\) in the exponent. Also \(B_i\le2i\) by using \(L_i=i\) as an upper bound on the product and telescoping with \(1+1/(l-1)\) for \(l\ge2\). Either summand is bounded by \(384i^3/2^i\), summed with its first remaining successive ratio.

## The initial rows

For \(2\le n<22,\ m=n+1,n+2\), the same checker evaluates the Sylvester resultant \(C(a)=\operatorname{Res}_x(P_n,P_m)\) exactly. The [width-two recurrence](../../../phase-nine/ordered/finite-width-recurrence.md) in these coordinates is, with \(D_x=x\partial_x\),
\[
 P_1=1,\quad P_2=1+a+2x,\quad
 P_{l+1}=(a+l+(a+1)D_x)P_l+l(2ax+(2x-a)D_x)P_{l-1}\quad(l\ge2).
\]
Thus \(\deg_a[x^k]P_l\le l-1-k\). With \(d=\lfloor n/2\rfloor,\ e=\lfloor m/2\rfloor\), each determinant monomial has \(e,d\) factors respectively and sum of mark indices \(de\), by column sums in the Sylvester matrix. Hence \(\deg C\le D=e(n-1)+d(m-1)-de\). Fraction-free integer determinants at \(0,\ldots,D\) and Newton interpolation yield \(D!C\). Every coefficient through degree \(D\) of
\[
             D!(1+u)^D C(u/(1+u))
\]
has the same strict sign for each pair. This includes the value at \(a=1\) through the top coefficient. The [run](../verification/two.log) records the signs and the hashes of the complete integer vectors. This excludes all remaining first contacts and proves the theorem.

## Two independent parameters

**Corollary.** For \(0<a,\eta\le1\) independent, the rows
\([w^n](1-w-xw^2U(\eta w))^{-a}\) have simple negative roots and
strict interlacing for both shifts when \(n\ge22\). In the geometric
part replace \(a\) by \(\eta\) in \(v=\eta w,\ b=-2x/\eta^2\) and in
the formulas for \(D,\alpha,T\). The estimate (1) needs only
\(\eta\le1\), while (2)–(7) use only the exponent \(a\).
Start at \(\eta=a\) and vary \(\eta\), using the same first-contact
argument since the degree and endpoint signs persist. The small-row
resultants above address only \(\eta=a\).

On the diagonal the [previous openness theorem](../../../phase-ten/ordered/quadratic-shape-boundaries.md)
at one now also gives the entire interval \(0<a<1+\delta\) for some
\(\delta>0\), with no numerical value claimed for \(\delta\).
