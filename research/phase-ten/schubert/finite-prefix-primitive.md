# An exact discrete primitive at finite Jacobi rank

Let \(D(z)=1-2rz+z^2\), \(S(z)=\sqrt{D(z)}\) with constant term one, and \(b_j=[z^j]S(z)\). Define \(P_{ij}=\sum_{k=0}^i b_k b_{i+j-k}\) for \(i,j\ge0\). For \(m=i+j\ge3\) one has the following endpoint formula:
\[
 m(m-1)(m-2)P_{ij}
 =[x^i y^j]\,
 \frac{3(1-r^2)y(x-y)(1-xy)
       (xD(y)+yD(x))(x+y-r(1+xy))}
      {D(x)^{5/2}D(y)^{5/2}}.                                      \tag{1}
\]
The numerator has bounded degree independently of the indices. Thus the right hand side is a fixed finite combination of products of the Gegenbauer polynomials \(C_{i-a}^{5/2}(r)C_{j-b}^{5/2}(r)\), with negative subscripts assigned zero. It gives an exact formula at every finite rank and every Jacobi argument, including off-node arguments.

The original excursion generating function satisfies \(A(z)=2(S(z)-1+rz)/((1-r^2)z^2)\), so for \(|r|<1\) its partially summed two-piece segment is exactly
\[
 \sum_{k=0}^H A_k(r)A_{n-k}(r)
 =\frac4{(1-r^2)^2}\{P_{H+2,n-H+2}-b_{n+4}-b_1b_{n+3}\}.          \tag{2}
\]
The formula extends to \(r=\pm1\) by polynomial continuity after clearing the denominator. The first two omitted terms come from the linear part of \(S\). The short-mask polynomials are fixed linear combinations of a few shifts of \(A_k\) apart from their initial terms, so (2) applies term by term. In the triangular three-piece contribution with \(j<k\), it sums out the first cut at total length \(k\), with upper limit \(\min(H,k-1)\). Only the remaining column cut has to be summed. [Finite board identity](../../phase-nine/schubert/two-flag-theorem.md)

**Proof.** The bivariate series for the partial convolution is
\[
 G(x,y)=S(x)\sum_{p,j\ge0} b_{p+j}x^p y^j
       =\frac{xD(x)-y S(x)S(y)}{x-y}.
\]
The differential operator \(E=x\partial_x+y\partial_y\) annihilates each homogeneous rational function of degree zero. Consequently \(L=E(E-1)(E-2)\) applied to the first term \(xD(x)/(x-y)\) vanishes, since \(D\) has degree two. This calculation may be performed in the field of fractions of the formal series ring; multiplying back by \(x-y\) gives an identity of ordinary series.

For \(F=S(x)S(y)\), \(LF\) is its third derivative along radial dilation, evaluated at dilation one. Use \(S'=(z-r)/S,\ S''=(1-r^2)/S^3,\ S'''=-3(1-r^2)(z-r)/S^5\). Writing \(X=D(x),Y=D(y)\), the numerator of \(LF\) over \((XY)^{5/2}\), after removing \(3(1-r^2)\), is
\[
   (x^2Y^2-y^2X^2)\big((y-r)yX-(x-r)xY\big).
\]
The factors \(xY-yX=(x-y)(1-xy)\) and
\((y-r)yX-(x-r)xY=(y-x)(x+y-r(1+xy))\) cancel the apparent pole of \(-yLF/(x-y)\). Coefficient extraction proves (1), since \(L\) multiplies total degree \(m\) by \(m(m-1)(m-2)\). Substituting \(A_k=2b_{k+2}/(1-r^2)\) proves (2).

More generally let \(F=D^\alpha, H=D^\beta\) with \(p=\alpha+\beta\) a nonnegative integer. For the partial convolution of their coefficients the same generating function is \((xD(x)^p-yF(x)H(y))/(x-y)\). Apply \(\prod_{h=0}^{2p}(E-h)\). The diagonal polynomial is annihilated. Clearing the separate denominators in the resulting derivatives leaves a polynomial vanishing at \(x=y\), since the radial derivative of order \(2p+1\) of \(D(x)^p\) is zero. Polynomial division removes the remaining pole and gives a fixed finite endpoint expansion for every total degree greater than \(2p\). Equations (1) and (2) are the symmetric square-root instance. The signs needed for arbitrary finite double-column boards do not follow from the endpoint identity alone.
