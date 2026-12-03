# Interpolating both integer heights at the outer free angles

**Full free theorem.** For every integer pair \(3\le H\le K\), every \(0\le r\le1\), and every present mixed group of the two weighted long columns, \(Q^*_{G,H,K}(r)>0\). On \(63/64\le r\le1\) the empty group has positive second-height increments at all heights. The other three raw groups are positive pair by pair there. The protected verification at space mesh \(1/16\) and angular step \(3/200\) checked 1,055,340 slice vertices. Its smallest lower bound after the integration, table, and full-cell errors was \(250698938/10^9\). The single-worker peak was 42,668,032 bytes. The other angles have the [three rational band certificates and central proof](free-central-certificate.md). [All thirteen angular slices](../verification/free-angular-all.json)

Let \(0<\theta\le9/50,\ r=\cos\theta,\ u=\sin\theta\), and let \(V,W\) be independent standard semicircle variables on \([-1,1]\). Write \(A_j=P_j^{(1,1)}(r)/(j+1)\). For the free empty group let \(\Delta_{H,k}\) denote the increment when a second row \(k>H\) is added, with \(H\ge1\). There is one real analytic function \(\mathcal T(\theta,X,Y)\) on the compact triangle \(0\le X\le Y\le26,\ 0\le\theta\le9/50\) such that
\[
                    ru\theta\,\Delta_{H,k}=\mathcal T(\theta,H\theta,k\theta).       \tag{1}
\]
Its value at \(\theta=0\) is the [two-cut Bessel derivative](../../phase-nine/schubert/double-proportional.md). The three [raw decorated pair signs](free-outer-decorated-pairs.md) are already strict everywhere on \(63/64\le r\le1\). For the remaining empty group one sufficient condition is \(\mathcal T>0\) on \(17/20\le X\le Y\le26,\ Y\ge3,\ 0\le\theta\le9/50\). The number of tests for this condition is independent of both integer heights.

Indeed for \(r\ge63/64\) we have \(\theta<9/50,\ \theta/u<1.006\). The short-first result covers \(Hu\le17/20\), the first half-wave covers \(k\theta\le\pi\), and all empty increments with \(ku\ge25\) are positive. Otherwise \(X>17/20,\ Y<25.15\). The exact diagonal equality \(Q^*_{H,H}=Q^*_{H-1,H}\) and induction over the second height then prove the signs at all heights. The two starting heights \(H=1,2\) lie in the short-first range. [Three analytic exterior regions](free-scaled-polynomials.md)

## Exact continuation of the sums

Put \(L_v=\theta^{-1}\log(\cos\theta+i v\sin\theta)\), continuously \(L_v=i v\) at zero. Set \(f(s)=\mathbb E e^{sL_V}\), which is real on the real axis and satisfies \(f(j\theta)=A_j\). Define
\[
 D_\theta(z;X)=\left(\int_0^X e^{sz}\,ds\right)\frac{\theta z}{1-e^{-\theta z}}.
\]
Use the removable values at \(z=0\) or \(\theta=0\). For \(X=H\theta\) this equals \(\theta\sum_{j=1}^H e^{j\theta z}\). Consequently
\[
 \mathcal T=\Im\mathbb E D_\theta(L_V+i;X)
 +\sin Y\,\big\{X f(Y)-\mathbb E[e^{Y L_W}D_\theta(L_V-L_W;X)]\big\}.             \tag{2}
\]
Multiplication of the empty pair formula by \(ru\theta\) and summation give (1). Analyticity follows by local analytic continuation under the compact integrals. For real \(v\), write \(p(t)=(-\sin t+i v\cos t)/(\cos t+i v\sin t)\). Then \(L_v=\int_0^1p(t\theta)\,dt\), \(|p|\le1\), and \(\Re L_v\le0\). In particular both arguments of \(D\) have modulus at most two.

Set
\[
 \phi(s,Y)=f(s)\sin s-\sin Y\,f(s)f(Y-s),\quad
 T_2=X\sin Y f(Y)+\int_0^X\phi(s,Y)\,ds
       +\tfrac{\theta}{2}[\phi]_0^X+\tfrac{\theta^2}{12}[\partial_s\phi]_0^X .
\]
Then
\[
                         |\mathcal T-T_2|<10^{-4}.                                \tag{3}
\]
To see this expand \(w/(1-e^{-w})=1+w/2+w^2/12+\cdots\). For \(m\ge2\) its \(w^{2m}\) coefficient has modulus \(2\zeta(2m)/(2\pi)^{2m}<4/(2\pi)^{2m}\), as follows from the logarithmic derivative of the product for \(\sinh(w/2)/(w/2)\). After evaluation of the integral the endpoint difference has modulus at most two, also in the convolution since \(0\le X\le Y\). Each of the two terms has remainder bounded by \(64(9/50)^4(2\pi)^{-4}/[1-(0.36/(2\pi))^2]<1/20000\). Formula (3) follows.

## A bounded mesh certificate

For real \(s\ge0\), \(|f^{(a)}(s)|\le1\) for all integers \(a\ge0\). A common mesh of step \(h\) in \(X,Y\) evaluates the two integrals defining \(T_2\) by composite trapezoids with total error at most \(8Xh^2/12\). This uses the two exponential arguments of modulus at most two when differentiating twice in \(s\).

For the triangle between the sites the bounds
\[
   |(T_2)_{XX}|\le5,\qquad |(T_2)_{XY}|\le5,\qquad |(T_2)_{YY}|\le8X+1           \tag{4}
\]
suffice. In fact \(|\partial_s^a\phi|\le2^{a+1}\). Differentiating the convolution integrand times \(\sin Y\) in \(Y\) costs at most a factor two per derivative, via its representation with exponent \(L_W+i\). This gives the middle bound \(2+2+4(0.09)+8(0.0027)<5\) and the last bound \(8X+8(0.09)+16(0.0027)<8X+1\). In each square use its two coordinate-ordered triangles, which preserve \(X\le Y\) on the diagonal. The barycentric average of either squared coordinate displacement is at most \(h^2/4\), and the average absolute mixed displacement is at most the same by Cauchy–Schwarz. Taylor's theorem makes the contribution of (4) at most \(h^2(2+X_* )\), where \(X_*\) is the largest first coordinate in that cell.

For \(\theta\)-interpolation use
\[
       |(T_2)_{\theta\theta}|\le 180+3X(0.29Y^2+0.71Y).                            \tag{5}
\]
Indeed \(p'=-(1-v^2)/(\cos t+i v\sin t)^2,\ p''=-2pp'\). Thus \(|L_v'|<0.53,\ |L_v''|<0.71\), where now the primes differentiate \(\theta\). In each of the three main exponentials the sum of the durations is at most \(Y\). A first derivative costs at most \(A=0.53Y\) and a second at most \(G=0.29Y^2+0.71Y\). The two end differences cost in total at most
\[
 4A+0.36G+\tfrac86+0.24(1.06+2A)
                   +0.0108(1.42+2.12A+2G)<180\qquad (Y\le26).
\]
Here one \(s\)-derivative inserts an argument \(z\) of modulus at most 2, with first and second \(\theta\)-derivatives bounded by \(1.06,1.42\). The interpolation in \(\theta\) adds at most (5) times \(h_\theta^2/8\). The bounds apply throughout the prism including \(\theta=0\); no inverse angle occurs in the error.

The one-dimensional tables \(f,f'\) can themselves be certified by the order-48 Gauss rule for the semicircle measure. On the Bernstein ellipse of parameter two in \(v\), \(|v|\le5/4,\ |\Im v|\le3/4\). The real part of \(\cos(t\theta)+iv\sin(t\theta)\) exceeds \(0.98-0.75(0.18)\) for \(t\in[0,1]\). Hence \(|L_v|<1.8\) by the integral representation, and \(\Re L_v\le5/4\) from \(|\cos\theta+i v\sin\theta|\le1+(5/4)\theta\). Both integrands \(e^{sL_v}\) and \(L_ve^{sL_v}\) have modulus below \(2^{51}\) for \(0\le s\le26\). Truncating their Chebyshev expansions after degree 95 has uniform error at most \(2\cdot2^{51}2^{-95}\). The Gauss rule has positive weights summing to one and is exact through this degree, so its error for either integral is below \(2^{-41}\). Its sites and weights are respectively \(\cos(\ell\pi/49)\) and \((2/49)\sin^2(\ell\pi/49)\), \(1\le\ell\le48\).

The thirteen angular samples, including both endpoints, passed the finite condition (3)–(5) on the rational prism \(0\le\theta\le9/50,\ 13/16\le X\le Y\le26,\ Y\ge3\). Its least lower enclosure occurs at the \((13/16,3)\) vertex on the \(\theta=0\) face. This proves the positive increments used above. The [finite-rank transfer](free-all-to-finite.md) retains explicit positive margins at the genuine Jacobi nodes.

The [one-slice checker](check_free_angular_increment.py) uses exact Python integers after the one-dimensional Arb tables. For \(S=2^{22}\), each entry of \(f,f',\sin,\cos\) differs from its integer divided by \(S\) by \(\eta=2/S\) or less, including the Gauss-rule error. All four true functions are bounded by one. Thus a product of two or three entries has rounding error at most \(3\eta\) or \(4\eta\), respectively. The main trapezoid and the \(X\sin Y f(Y)\) term cost at most \(10X\eta\) and the edge and derivative terms together less than \(2\eta\). The checker uses \(12(1+X)\eta\). The trapezoid coefficients are positive and its weights sum to \(X\). For each vertex put \(X_*=\min(26,X+h)\), covering all simplices sharing that site. The spatial error debit is \((2+X_*)h^2\), the pure angular debit is \((180+645X_*)h_\theta^2/8\). Barycentric and one-dimensional interpolation both use positive weights, so subtracting these vertex debits proves the least resulting lower endpoint on both adjoining angular slices and all incident simplices, once all their vertices have been checked.
