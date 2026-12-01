# Two independent Bessel cutoffs

The [endpoint-convolution proof](fifty-interior-nodes.md) strengthens the threshold below from 1600 to 160, leaving at most fifty fixed Bessel nodes and covering positive Jacobi indices starting at 51 in the finite-rank consequence. The small-first strip at every node and the reflection identity are proved here.

**Theorem.** Let \(c>0\) be a zero of \(J_1\). Both mixed Schubert edge tests are strictly positive for every \(0<X\le Y\le c\) whenever \(c\ge1600\). At every positive node both tests are strictly positive whenever \(X\le1/256\), with unrestricted \(Y\), and along the entire side \(Y=c\). Since the 510th positive zero exceeds \(510\pi>1600\), the remaining continuum sign question concerns at most 509 fixed triangular domains. All estimates below are independent of the Jacobi rank and of the heights.

Write \(g(t)=2J_1(t)/t\), \(q(t)=-g(c-t)/g'(c)\), \(S(X)=\int_0^X gq\), \(T(X)=\int_0^Xg'q\), and \(L(X)=X+T(X)\). On \(0<s<X,\ s<t<Y\) the empty and decorated integrands are
\[
 e_0=g(s)q(s)+[g(t)-g(s)g(t-s)]q(t),\qquad
 e_1=1+g'(s)q(s)+[g'(t)-g'(s)g(t-s)]q(t).
\]
Denote their triangular integrals by \(E_0,E_1\). They are the [two surviving scaled mixed coefficients](../../phase-nine/schubert/one-small-double.md). Put \(f_0=g, f_1=g'\), and define
\[
 B_i=Xf_i(Y)-\int_0^X f_i(s)g(Y-s)ds,\qquad
 \partial_Y E_0=S(X)+q(Y)B_0,\quad \partial_Y E_1=L(X)+q(Y)B_1.       \tag{1}
\]
The partial derivative with respect to \(X\) vanishes on the diagonal. Thus on a band of \(Y\) on which the displayed derivatives are positive for all \(0<X\le Y\), diagonal positivity propagates by integrating the same derivatives along the diagonal. Integrating once more at fixed \(X\) covers the triangle.

There is also an exact rectangle formula for the empty case. Set \(Z=c-Y\), reflect the last segment by \(b=c-t\), and write \(a=s\). The empty integrand becomes \(g(a)q(a)+g(b)q(b)-g(a)g(b)q(a+b)\), symmetric in the two outside segments. Hence
\[
 E_0(X,Y)=E_0(X,c)-Z S(X)-X S(Z)
             +\int_0^X\int_0^Z g(a)g(b)q(a+b)\,db\,da.                  \tag{2}
\]
In particular this last integral is symmetric under \(X\leftrightarrow Z\). The [full-second formula and interval run](full-second-boundary.md) give the side \(Y=c\) at every node.

## A strip at every node

Take \(0<s\le X\le1/256\). For \(0\le\beta\le s\le t\le c\) one has
\[
                 |q(t)g^{(k)}(t-\beta)|\le16\qquad(0\le k\le2).          \tag{3}
\]
Indeed \(1/|g'(c)|\le c^{3/2}\) by the Bessel energy bound. For \(c\le6.1\), the semicircle integral bounds every derivative by one. Otherwise one of \(t-\beta,c-t\) is at least \((c-1/256)/2>3\). On that factor use \(|g^{(k)}(w)|\le5w^{-3/2}\) for \(k\le2\), from \(|g|\le2w^{-3/2}, |g'|\le3w^{-3/2}\) and the differential equation. Here \(5(2c/(c-1/256))^{3/2}<16\).

Taylor's formula at \(t\), (3), and \(|1-g(s)|\le s^2/8\) show
\[
 |q(t)[g(t)-g(s)g(t-s)-s g'(t)]|\le10s^2 .
\]
The [origin comparison](full-second-boundary.md) yields \(q(s)\ge\sin s\), \(q(s)\le1.12s\), and \(g(s)q(s)\ge s(1-s^2/3)\). Since \(|g'(s)|\le s/4\), the two pointwise lower bounds are
\[
                  e_0\ge s L'(t)-11s^2,\qquad e_1\ge L'(t)-5s.
\]
On this short first interval \(g'\le0\), whence \(L(s)\le s\). At every Bessel node \(L(Y)>Y/8\) by the [decorated prefix theorem](../../phase-nine/schubert/large-rank-theorem.md). For \(Y\ge16X\) integration therefore gives
\[
 \frac{2E_0}{X^2Y}\ge\frac18-\frac{2X}{3Y}-\frac{22X}{3}>0,\qquad
 \frac{E_1}{XY}\ge\frac18-\frac{X}{2Y}-\frac{5X}{2}>0.
\]
If \(Y\le16X\le1/16\), then \(L'(t)\ge1-0.28t^2\) throughout. The same two pointwise lower bounds are positive for \(s>0\). This covers the origin and arbitrarily thin triangles.

## Prefix margins when \(c\ge1600\)

Let \(G(t)=\int_0^t g(s)\sin s\,ds=2(1-J_0(t)\cos t-J_1(t)\sin t)\). The [free prefix theorem](../../phase-nine/schubert/double-proportional.md) gives \(G>1/5\) at \(t\ge1\) and \(G\ge11/10\) at \(t\ge3\). Put \(\gamma(t)=(1-t/c)^{-3/2}\), \(a(t)=(3/4)((c-t)^{-1}-c^{-1})\). The reverse oscillator gives \(|q(t)-\gamma(t)\sin t|\le\gamma(t)(e^{a(t)}-1)\); throughout \([0,c/2]\) both \(|q|,|q'|<3\). In particular \(|q-\sin|\) up to \(t=3,12,25,36,64\) is less than \(0.003,0.012,0.025,0.036,0.065\), respectively, by \(\gamma(t)e^{a(t)}-1\) at \(c=1600\). At \(t\le1\) it is less than \(0.002t\). Each bound follows also with \(e^a\le1/(1-a)\). [Reverse comparison](full-second-boundary.md)

For all \(t>0\), \(|G(t)-2|\le3/\sqrt t\), and for \(t\ge3\) it is at most \(2/\sqrt t\). In fact the energy of \(w=\sqrt t J_1(t)\) gives \(w'^2+(1-3/(4t^2))w^2\le2/\pi\). Also \(t(J_0^2+J_1^2)=(w'+w/(2t))^2+w^2\). For \(t\ge9/4\) this is at most \((2/\pi)(1+1/(2t)+1/(4t^2))/(1-3/(4t^2))<1\). Below \(9/4\) use \(J_0^2+J_1^2\le1\).

Abel integration gives, for \(12\le X\le c/2\),
\[
 |S(X)-2|\le \frac{2\gamma(X)}{\sqrt X}
      +3\int_0^{c/2}\frac{\gamma'(t)}{\sqrt t}\,dt
      +5\,2^{3/2}(e^{3/(4c)}-1)<0.9.                                  \tag{4}
\]
Here \(\int|g|<5\), and the middle integral without its coefficient equals \(4/\sqrt c\), using \(z=\sqrt{t/(c-t)}\). The first term has its maximum at 12 or \(c/2\), since its logarithmic derivative changes from negative to positive at \(c/4\). It is less than \(0.585\) for \(c\ge1600\). The final term is less than \(0.007\).

On \([3,12]\), comparison with \(G\) gives \(1.04\le S(X)\le2.96\), since \(\sqrt{J_0^2+J_1^2}<0.45\) from 3 onward. On \([0,3]\) we have \(0\le G\le2\), since \(g,\sin\ge0\) there. On \([1,3]\) we get \(S>0.19\), strengthened to \(S>0.49\) on \([2,3]\) using \(G(2)\ge(1-2^2/8)(1-\cos2)>1/2\). On \([0,1]\) the origin estimate gives \(S(X)\ge35X^2/96\). The exact reflection \(S(c-X)=4-S(X)\) follows from symmetry of \(g(t)q(t)\) and \(g*g=-4g'\). In particular \(S(X)>1\) on the full interval \(3\le X\le c\). Equation (4) gives the stronger \(S(X)>1.1\) for \(12\le X\le c/2\).

## The first half of the triangle

We prove positivity for \(Y\le c/2\). On replacing \(q\) by \(\sin\), write the derivative in (1) as \(G(X)+\sin(Y)B_0\). For \(X\le1,\ Y\le64\) the free pair integrand is at least \(11s/48\). The perturbation is bounded by \(0.002s+0.065(3s/8+s^2/8)\), by the semicircle bounds on \(g',1-g(s)\). Thus it remains pointwise positive. For \(1\le X\le Y\le25\) the free derivative has certified lower bound \(0.22075879\). Here \(|B_0|\le3.7\): \(X|g(Y)|\le2\), and Cauchy--Schwarz bounds the convolution by \(\int_0^\infty g^2=16/(3\pi)<1.7\). The last identity follows by Plancherel from the semicircle density \(2\sqrt{1-v^2}/\pi\). The perturbation of the derivative is at most \((5+3.7)(0.025)=0.2175\). [Free pair bound and certified derivative](../../phase-nine/schubert/double-proportional.md)

For \(25\le Y\le64\), first assume \(X\ge3\). Splitting at \(Y/2\) and using \(\int|g|<5\) gives \(|B_0|\le2/\sqrt Y+57/Y^{3/2}\). Thus the free derivative is at least \(1.1-0.856\) up to 36 and at least \(1.1-0.598\) from 36 onward. The perturbations are bounded by \((5+0.856)(0.036)\) and \((5+0.598)(0.065)\), respectively. For \(1\le X\le3\) use \(|B_0|\le6/Y^{3/2}+6/(Y-3)^{3/2}<0.107\). Since \(S(X)>0.19\) and \(|q(Y)|<1.065\), (1) is positive here too.

For \(64\le Y\le c/2\) and \(X\ge12\), (1) is positive by \(S(X)>1.1\) and \(3(2/\sqrt Y+57/Y^{3/2})<1.085\). For \(1\le X\le12\), instead use \(|B_0|\le2X/Y^{3/2}+2X/(Y-X)^{3/2}\). Multiplication by 3 costs less than \(0.08\) for \(X\le3\) and less than \(0.34\) up to 12. For \(0<X\le1\) first take the difference under the integral defining \(B_0\). The mean-value theorem and \(|1-g(s)|\le s^2/8\) give \(|B_0|\le(3+1/4)X^2/[2(Y-1)^{3/2}]\), sufficiently small against \(S(X)\ge35X^2/96\). These estimates and diagonal propagation prove \(E_0>0\) up to \(c/2\).

For \(E_1\), the free pair integrand is at least \(1/64\), and at \(t\ge12\) it is at least \(1-3/12^{3/2}-(3/8)(13/8)\). The second estimate uses \(|\sin s-g(t-s)\sin t|\le13/8\) from the [free pair proof](../../phase-nine/schubert/double-proportional.md). Replacing the sine by \(q\) costs at most \(3(3/8)\) times the supremum of \(|q-\sin|\) through \(t\). The bounds \(0.012\) and \(0.025\) suffice through 12 and from 12 to 25, respectively. For \(25\le Y\le c/2\), (1) is positive since \(L(X)>X/4\), \(|q(Y)|<3\), and
\[
 |B_1|/X\le
 \begin{cases}
 [3+(3/8)2^{5/2}]/Y^{3/2},&X\le Y/2,\\
 [3+142/Y]/Y^{3/2},&X\ge Y/2 .
 \end{cases}
\]
For the second line split the absolute convolution at \(Y/2\). The large factor has envelope \(2(Y/2)^{-3/2}\) or \(3(Y/2)^{-3/2}\), and the short factor has integral less than 5. The sum is less than \(71/Y^{3/2}\) before division by \(X\ge Y/2\). Diagonal propagation proves the claim.

## The reflected half

Suppose \(Y\ge c/2\ge800\). Let \(I_0,I_1\) denote the subtracted triple terms with first factors \(g(s),g'(s)\). The single terms combine exactly to give
\[
 E_0=(Y-X)S(X)+X S(Y)-I_0,\qquad
 E_1=(Y-X)L(X)+X T(Y)+X^2/2-I_1.                                    \tag{5}
\]
The uniform bounds \(|I_0|<780, |I_1|<1170\) follow by choosing a longest segment among \(s,t-s,c-t\). With its length at least \(c/3\), the node-normalized factor costs at most \(2\cdot3^{3/2}\) for \(g\) and \(3\cdot3^{3/2}\) for \(g'\). Each other factor has half-line absolute integral less than five. In each of the three cases the other two lengths are independent integration coordinates with Jacobian one. Also \(|T(Y)|<30\), by splitting at \(c/2\), using the reverse bound 3 on the large argument and integrating \(|g'|\) or \(|g|\) on the other.

At \(X\ge3\) both single prefixes in \(E_0\) exceed one, giving \(E_0>Y-780\). For \(1\le X\le3\) we instead have \(|I_0|<60X\). Indeed
\[
 \int_s^Y |g(t-s)q(t)|dt\le 5(2+2)\left(\frac{2c}{c-s}\right)^{3/2}<60
 \qquad (s\le3).
\]
In this expression the two long-factor constants 2 are each multiplied by the short-factor integral bound 5. At least one of \(t-s,c-t\) is at least \((c-s)/2\). Hence (5) is positive using \(S>0.19\) on \([1,2]\) and \(S>0.49\) on \([2,3]\). For \(X\le1\), combine the second and triple terms of the original integrand before estimating. For \(0\le\beta\le s\le1\) the same long-factor argument gives
\[
 \int_s^Y |g'(t-\beta)q(t)|dt<72,\qquad
 \int_s^Y |g(t-s)q(t)|dt<58.
\]
Here the respective bounds are \(5(3+2)(2c/(c-1))^{3/2}\) and \(5(2+2)(2c/(c-1))^{3/2}\). Upon telescoping \(g(t)-g(t-s)\), integration over \(s\) gives \(E_0\ge(Y-X)S(X)-(72+58/8)X^2/2>0\). For the first term this uses \(g(s)q(s)\ge0\) at \(s\le1\).

At \(X\ge100\), expanding \(L\) in (5) gives \(E_1\ge Y(X/2-30)-1170>0\). At \(X\le100\) the long-factor argument for \(t-s,c-t\) yields \(\int_s^Y|g(t-s)q(t)|dt\le20(2c/(c-s))^{3/2}<63\). Thus \(|I_1|<24X\), because \(|g'|\le3/8\). With \(L(X)>X/4\), (5) gives \(E_1\ge X[(Y-X)/4-30-24]>0\). This proves both assertions throughout the reflected half and completes the theorem.

**Finite-rank spectral consequence.** There is an absolute \(K_0\) such that for all \(n>K\ge K_0\), every \(1\le H\le K\) and every positive Jacobi node of index at least 510 counted from the upper endpoint, all present double-column grouped node quotients are strictly positive (with \(H\le2\) absorbed into the short columns). Indeed, if \(K\to\infty\) supplied failures, bounded \(H\) is covered by the [fixed-height lemma](full-second-boundary.md). For \(H\to\infty\) with \(H/n\to0\), use the [small-first theorem](../../phase-nine/schubert/one-small-double.md). If instead \(H/n\to h>0\), the divergent frequencies follow from its high-frequency mixed theorem. A bounded frequency converges after extraction to a Bessel zero of the same index by Sturm comparison. Its index is still at least 510, so the continuum theorem above supplies the two strict limiting signs. This conclusion concerns those node signs; the root count of a whole board also uses the remaining nodes.
