# Three terminal sections for the fourth Jacobi node

**Theorem.** At the fourth positive Jacobi node from the right, every present two-long-column mixed group has the strict outward sign for every integer $n\ge11200$ and all $1\le H\le K<n$. The group signs include all original nonempty short masks individually.

Put \(c=j_{1,4}\), \(d=g'(c)\), and define \(F_f(X,z)=dE_i(X,c-z)\), with \(f=g\) for \(i=0\) and \(f=g'\) for \(i=1\). Write \(a_f=0,d\), respectively. The remaining angular interval above the [first three half-waves](true-third-wave.md) has \(0\le z<3.90\). The following reduction tests all its second heights from only three one-dimensional sections \(z=0,2,4\). It compares the complete signed triangle with the [finite Jacobi transfer error](fourth-node-aggregate.md), including the actual fourth-wave negative pairs.

Set \(Y=c-z\) and
\[
 M_f(s,t)=a_f-f(s)g(c-s)-f(t)g(c-t)+f(s)g(t-s)g(c-t).
\]
This gives \(\partial_X F_f=\int_X^Y M_f(X,t)\,dt\). Use analytic continuation with the oriented integral if \(Y<X\). For fixed \(X\) and \(r\ge1\),
\[
 \partial_X\partial_z^r F_f(X,z)=(-1)^r\partial_t^{r-1}M_f(X,Y).
\]
When \(r=10\), the two terms involving \(t\) each have ninth derivative bounded by \(2^9\), by the unit semicircle derivative bound and the product rule. Hence \(|\partial_z^{10}F_f|\le1024X\). Let \(P_f(X,z)\) be the degree-nine Hermite interpolant at both endpoints, with multiplicities five, on each interval \([0,2]\), \([2,4]\). Its uniform error is at most \(1024X/10!\), since the product of the two endpoint distances is at most one.

The ten Bernstein coefficients on \([z_0,z_1]\) require only the first five jets at either end. At the left the first five are
\[
 b_k(X)=\sum_{r=0}^k {k\choose r}
       (z_1-z_0)^r\frac{(9-r)!}{9!}\partial_z^rF_f(X,z_0),
       \qquad 0\le k\le4 .
\]
At the right replace \(z_1-z_0\) by its negative and reverse the five coefficients. This follows by differentiating the degree-nine Bernstein basis at an endpoint and inverting successive differences. One-dimensional midpoint integration of \(b_k'(X)\) obtains the complete signed cumulative values, with \(b_k(0)=0\).

For the zeroth jet, write \(A_f(v)=\int_0^v f(t)g(c-t)dt\), \(C=c-s\). Then
\[
 \partial_X F_f(s,z)
 =(Y-s)[a_f-f(s)g(c-s)]-A_f(Y)+A_f(s)
       +f(s)[-2g'(C)-P(z,C-z)].
\]
Here \(P\) is the [two-Bessel endpoint primitive](incomplete-convolution.md), whose last expression follows by subtracting \(J(z,C)=P(z,C-z)-2g'(C)\) from the full convolution \(-4g'(C)\). The same endpoint formula and its \(C\)-derivative evaluate \(A_g,A_{g'}\). Its differentiated identity continues across \(C-z=0\) by real analyticity. The certificate stops at \(s=13<c\), so its rational denominator \(C\) is positive. Only the three terminal sections need these endpoint evaluations.

## Numerical enclosure

Use the [scalar-section verifier](check_fourth_sections.py) with mesh \(h=1/128\) in \(X\). It reuses the rigorous Taylor evaluations of \(g,g',\ldots,g^{(4)}\) from the [full-height boundary verifier](check_full_second.py). At constant \(Y\), \(|F_{XX}|\le3+4|Y-X|<57\), \(|F_{XXX}|\le12+8|Y-X|<119\). Indeed \(|M_f|\le3\), \(|M_s|,|M_t|\le4\), \(|M_{ss}|\le8\); the third derivative includes \(-2M_s(X,X)-M_t(X,X)\) from the moving endpoint. For \(r\ge1\), differentiating the displayed endpoint jets once or twice more in \(X\) costs at most \(4\cdot2^{r-1}\) or \(8\cdot2^{r-1}\). The sum of the four positive Bernstein weights with the factors \(2^{r-1}\) is less than two, attaining its largest value at \(k=4\). Thus the second and third derivatives of every \(b_k\) have magnitudes below 65 and 140. At \(X=mh\) each computed coefficient has quadrature error at most \(140Xh^2/24\).

The checker subtracts the Hermite error and the appropriate cost below from every Bernstein coefficient. The cost has degree at most one in \(z\), so each coefficient is its value at its own affine Bernstein abscissa. The second \(X\)-derivative of every adjusted coefficient is below 71 in magnitude. An extra \(71h^2/8\) at the mesh endpoints therefore covers all intervening \(X\) by linear interpolation. Two exact de Casteljau bisections at each band produce its four half-unit subintervals; coefficients for a subinterval need checking only when its left endpoint \(z_l\) satisfies \(X-h+z_l\le c\). This includes both \(X\)-endpoints of every cell meeting the physical domain. Subdivision and interpolation preserve lower bounds because their coefficients are convex averages. No evaluation at interior terminal abscissae is used.

For \(\theta_* = 0.0012\) the three costs compared against \(F_f\) are
\[
 \begin{array}{c|c|l}
 f&\text{first-coordinate range}&\text{cost}\\ \hline
 g&X\le1.01&26\theta_* X^2\\
 g&X\ge1&\theta_*X[5.26(Y-X/2)+1.5]\\
 g'&X>0&\theta_*X[8(Y-X/2)+2.9].
 \end{array}
\]
The two latter estimates are the absolute signed transfer bounds. For the first use the exact mass cells \(a_j=\theta\sqrt{j(j+1)}\). Set \(J=M_g(s,t)/s\). Through \(s\le1.02\) one has \(|J|<.89,\ |\partial_s J|,|\partial_t J|<1\). Indeed the early quotient \(g(c-s)/s\) is bounded by \(3/8\) and its derivative by \(1/8\). The forward difference quotient \([g(t)-g(t-s)]/s\) has \(s\)-derivative at most \(1/8\) and \(t\)-derivative at most \(1/4\); the extra \((1-g(s))/s\) is bounded by \(s/8\) and its derivative by \(1/8\). The same divided-difference comparison used on the first cell in the finite transfer proof now costs less than \(1.1\theta\): the two forward means cost \(0.376\theta\) each, the additional forward factor costs at most \((1.02/8)(.563)\theta\), and the early forward replacement costs at most \((.563)(.376)\theta\). The reflected quadratics fit the remaining margin. The lattice error is bounded by \([(1.1+1+1)Y+.89]\theta a_H^2/2<26\theta a_H^2\). If \(H\theta<1\), then \(a_H<1.001\), with \(a_H\le Y\) for \(H<K\).

## The origin and final corner

The three terminal sections also enclose \(L_d(Y)=dY-A_{g'}(Y)>.21\). Its tenth terminal derivative is bounded by 512, giving Hermite error \(512/10!\). For \(s\le1/8\), the Bessel equation first gives \(|g''|<.024\) on \([c-s,c]\) from \(|g'|\le.034+.25s\), and then \(|g'|<.037\), \(|g''|<.014\). Consequently \(-g(s)g(c-s)\ge ds-.012s^2\). The forward covariance differs from \(s g'(t)\) by at most \(s^2/4\), by Taylor's theorem and \(1-g(s)\le s^2/8\). Also \(d-g'(t)g(c-t)<.035\) on \(0\le t\le s\). Using \(\int_0^\infty |g|<5\), integration yields
\[
 F_g(X,z)\ge\int_0^X s[L_d(Y)-1.45s]\,ds>.044X^2
                   \quad(0<X\le1/8).
\]
For the marked row use \(|g'(s)|\le s/4\) and
\(\int_s^Y|g(t-s)g(c-t)|\,dt\le\int_0^\infty g^2=16/(3\pi)<1.7\) by Cauchy–Schwarz. This yields \(F_{g'}(X,z)\ge X[.21-.25X]>.178X\), since the row error is at most \([.035+(.037sY+1.7)/4]s<.5s\). Both origin estimates exceed their stated transfer costs.

For \(X\ge13\), \(Y-X\le c-13<.324\). The [fourth-node diagonal certificate and quadratic corner estimates](fourth-diagonal-primitive.md) cover this range for \(\theta\le.0012\). The finite third-wave theorem covers \(Y\le3\pi\). On the remaining domain the preceding one-dimensional test therefore establishes all present fourth-node mixed signs for every \(n\ge11200\), all \(H,K\), since \(\theta<13.36/n\le.0012\). Kanako certified the 1,664 one-dimensional panels. The signed lower slacks exceeded 0.00122365259 for empty and 0.02475724600 for marked after all debits. Its separate terminal lower bound was $L_d>0.2965036291$. Peak memory was 43,630,592 bytes. [Worker receipt](../verification/fourth-sections.log)
