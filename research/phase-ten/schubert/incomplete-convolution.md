# An endpoint primitive for the incomplete Bessel convolution

For \(g(t)=2J_1(t)/t\), extended at zero by \(g(0)=1\), put
\[
 \begin{split}
 P(a,b)={}&\frac{ab(a-b)}{(a+b)^2}
    [g(a)g(b)-g'(a)g'(b)]\\
 &-2\left(\frac a{a+b}\right)^3g'(a)g(b)
   +2\left(\frac b{a+b}\right)^3g(a)g'(b).
 \end{split}
\]

**Incomplete convolution identity.** For every \(C>0\) and \(0\le X\le C\),
\[
 \int_0^X g(t)g(C-t)dt=P(X,C-X)-2g'(C).                              \tag{1}
\]
In particular \(P(b,a)=-P(a,b)\). The two endpoint values are \(P(0,C)=2g'(C)\) and \(P(C,0)=-2g'(C)\), recovering the complete convolution \(g*g=-4g'\).

For a direct proof, along \(a+b=C\) write \(p=g(a)g(b), u=g'(a)g(b), v=g(a)g'(b), w=g'(a)g'(b)\). The Bessel equation \(g''=-g-3g'/t\) gives
\[
 p'=u-v,\quad u'=-p-3u/a-w,\quad v'=p+3v/b+w,\quad
 w'=u-v+3(1/b-1/a)w.
\]
With \(A=ab(a-b)/C^2,\ B=-2a^3/C^3,\ D=2b^3/C^3\) write \(P=A(p-w)+Bu+Dv\). The two mixed derivative coefficients vanish because \(B'=3B/a\), \(D'=-3D/b\). The \(p\) coefficient is \(A'-B+D=1\). The \(w\) coefficient is \(-A'-3(1/b-1/a)A-B+D=0\), using \(A'=(6ab-C^2)/C^2\) and \(a^3+b^3=C^3-3Cab\). Thus \((\partial_a-\partial_b)P=p\). Taking continuous endpoint limits proves (1).

There is a second exact primitive for \(g'g\). Use the notation
\[
 J(X,C)=P(X,C-X)-2g'(C),\qquad
 K(X,C)=g(X)g(C-X)-g(C)+\partial_C J(X,C),
\]
where \(X\) is held fixed when differentiating. Then \(K(X,C)=\int_0^X g'(t)g(C-t)dt\). Indeed the endpoint difference is the integral of \(g'(t)g(C-t)-g(t)g'(C-t)\). All terms in \(J,K\) are endpoint evaluations of \(g,g',g''\) and rational functions.

## Two independent cuts

At a positive zero \(c\) of \(J_1\), put \(q(t)=-g(c-t)/g'(c)\). The single prefixes are now explicitly
\[
 S(X)=2-P(X,c-X)/g'(c),\qquad T(X)=-K(X,c)/g'(c),\qquad L(X)=X+T(X).
\]
For the [two triangular tests](interior-triangle.md) both derivatives at fixed \(X\) are free of quadrature:
\[
 \partial_Y E_0=S(X)+q(Y)[Xg(Y)-J(X,Y)],\qquad
 \partial_Y E_1=L(X)+q(Y)[Xg'(Y)-K(X,Y)].                             \tag{2}
\]
Since \(\partial_X E_i(X,X)=0\), the same right sides evaluated at \(X=Y\) give the diagonal derivatives. An alternative uses a **single scalar integration at each prescribed \((X,Y)\)**, including regions where (2) can change sign. With \(Z=c-Y,\ f_0=g,\ f_1=g'\), set
\[
 I_i(X,Y)=-\frac1{g'(c)}\int_0^X f_i(s)
       [P(Y-s,Z)-2g'(c-s)]ds.
\]
Then
\[
 E_0=(Y-X)S(X)+X S(Y)-I_0,\qquad
 E_1=(Y-X)L(X)+X T(Y)+X^2/2-I_1.                                    \tag{3}
\]
At \(Y=c\), the value at the single corner \(s=c\) is interpreted by continuity. To obtain (3), use (1) at total length \(c-s\) on the final two segments of each triple product. The single-cut terms follow by counting their available second coordinate. These identities hold without a large-node or small-height assumption.

Applying the two energy bounds of the Bessel oscillator to these endpoint products proves strict positivity on the entire triangle for every \(c\ge160\). [Quantitative proof](fifty-interior-nodes.md)

## A single scalar function for the two signs

Use the independent nonnegative lengths \(a=X, b=Y-X, d=c-Y\). For a leading segment \(f\) let
\[
 \mathscr K_f(a,b,d)=\int_{0<s<a,\ s<t<a+b}
 [f(c)-f(s)g(c-s)-f(t)g(c-t)+f(s)g(t-s)g(c-t)]\,ds\,dt ,
 \qquad c=a+b+d.
\]
Then at every positive \(a,b,d\), and by one-sided continuity on their boundaries,
\[
             \mathscr K_{g'}(a,b,d)=\partial_a\mathscr K_g(a,b,d).
\]
In fact, increment \(a\) and translate both integration coordinates by the same increment. All interior segment lengths and the final segment stay fixed; the initial argument of each inclusion--exclusion term increases by that increment. The first-order boundary term is zero, since setting the first mark to zero in the empty integrand gives zero identically. This argument works for any fixed number of marked times with independent ordered upper bounds: increase the first interval length while keeping all successive differences and the terminal length fixed. Thus the paired tests at a node are the value and the derivative, in the first physical length, of a single off-node function:
\[
 E_0=\mathscr K_g/g'(c),\qquad E_1=(\partial_a\mathscr K_g)/g'(c).
\]
The off-node extension retains the full area times \(g(c)\) before differentiating.

## An algebraic transform in the three physical lengths

Let \(p,q,r>0\) denote the respective Laplace parameters of \(a,b,d\), and put \(u=\sqrt{1+p^2}-p\), \(v=\sqrt{1+q^2}-q\), \(w=\sqrt{1+r^2}-r\). The transform of \(g\) is \(2u\). The two- and three-segment transforms of \(g\) at the sum of their arguments are
\[
 D_2(p,q)=\frac{4uv}{1+uv},\qquad
 D_3(p,q,r)=\frac{8uvw}{(1+uv)(1+vw)(1+uw)}.
\]
These are ordinary divided differences. Indeed \(D_2=(2u-2v)/(q-p)\) and \(D_3=(D_2(p,q)-D_2(q,r))/(r-p)\), with the continuous values at repetitions. Define the unnormalized triple integral \(V_f=\int_{0<s<a,\ s<t<a+b}f(s)g(t-s)g(c-t)dsdt\). Its three-variable transform has the particularly short form
\[
    \widehat V_g=4(u^2+uv+u^2vw)D_3(p,q,r),\qquad
    \widehat V_{g'}=-(u/2)\widehat V_g .
\]
When \(t\le a\) the three successive nonnegative pieces of the first interval give the term \((2u)^2D_3\). When \(t\ge a\) the first two intervals are each split once; the term is \(2u D_2(p,q)D_2(q,r)\). Since \(D_2(p,q)D_2(q,r)=2v(1+uw)D_3\), their sum is the formula above. Replacing the leading \(g\) by \(g'\) changes its transform from \(2u\) to \(p(2u)-1=-u^2\). This also gives a product-series representation by expanding the three factors \((1+uv)^{-1},(1+vw)^{-1},(1+uw)^{-1}\), since \(u^k\) is the transform of \(kJ_k(t)/t\) for \(k\ge1\). The power-series bound on \(J_k\) gives absolute and locally uniform convergence after inversion on bounded physical lengths.
