# Exact total-positivity orders of all raised Gegenbauer covariance kernels

Let \(\lambda>0\). For each total degree \(k\) let \(p_j(t)\) be the degree-\(k-2t\) linearization probabilities of the product of the normalized Gegenbauer polynomials of degrees \(j,k-j\), \(1\le j\le d=\lfloor k/2\rfloor\). Put \(T_j(q)=\sum_{t>q}p_j(t)\), \(0\le q<d\). For every integer \(s\ge2\),
\[
 \left[\text{all minors of }T\text{ of orders }1,\ldots,s
                   \text{ are nonnegative in every total degree}\right]
 \quad\Longleftrightarrow\quad
     \lambda\text{ is a positive integer, or }\lambda>s-2.             \tag{1}
\]
This is also the complete classification for the raised covariance weights, obtained from \(T\) by positive row and column scalings. Taking the strict upper tail thus increases the maximal order by **exactly one** at every noninteger parameter. In particular all positive parameters give monotone likelihood-ratio order for the raised kernel, and the Schubert parameter \(3/2\) gives precisely order three. A [positive-resolvent argument](raised-covariance-order-three.md) proves the latter case independently. The [product-kernel classification](gegenbauer-consecutive-minors.md) gives the comparison before taking tails.

## A scalar function with a positive high derivative

Use \(x_t=t(k-t)\) and \(x=x_j\). Fix an integer \(1\le m\le d\). On physical rows \(j\ge m\) define
\[
       B_m(x_j)=\frac{1-\sum_{t<m}p_j(t)}{p_j(m)}
               =\sum_{t=m}^j\frac{p_j(t)}{p_j(m)} .
\]
Suppose \(\lambda\) is noninteger and write \(L=\lfloor\lambda\rfloor\). There is a real analytic continuation on \(x\ge0\) with
\[
                            B_m^{(L+1)}(x)>0.                           \tag{2}
\]

Indeed with \(G_m(z)=\Gamma(z+2\lambda)/\Gamma(z-m+\lambda)\) the [product formula](balanced-covariance.md) gives
\[
 \frac1{p_j(m)}
 =c_{k,m}\frac{G_m(j)G_m(k-j)}{\prod_{i=0}^{m-1}(x-x_i)},
               \qquad c_{k,m}>0 .
\]
Symmetry under \(j\leftrightarrow k-j\) makes it meromorphic in \(x\), also at the quadratic branch point, by the even local Laurent expansion in \(j-k/2\). The ratios \(p_j(t)/p_j(m)\), \(t<m\), are constants times
\(\prod_{i=t}^{m-1}(x-x_{i-\lambda+1})/(x-x_i)\). Their possible nonnegative poles are simple. At each integer \(j=i<m\), the continued \(p_j(m)\) has a simple zero and \(\sum_{t<m}p_i(t)=1\): the terms with \(t>i\) vanish by \(1/\Gamma(i-t+1)\), while the nonintegral parameter \(\lambda\notin\mathbb Z\) keeps the corresponding numerator finite. Hence all these nonnegative poles of \(B_m\) cancel.

The remaining poles are \(w_h=x_{-2\lambda-h}<0\), \(h=0,1,\ldots\). Each is simple. At \(j=-2\lambda-h\) the residue of \(\Gamma(j+2\lambda)\) has sign \((-1)^h\); \(1/\Gamma(-\lambda-m-h)\) has sign \((-1)^{L+m+h+1}\); the polynomial denominator has sign \((-1)^m\); the other gamma ratio and \(dx/dj\) are positive. Thus every residue \(b_h\) in the \(x\)-plane has sign \((-1)^{L+1}\).

Take circles \(|j-k/2|=R_N=N+k/2+2\lambda+1/2\). Their images in \(x\) are circles about \(k^2/4\) of radius \(R_N^2\). Uniformly there \(B_m(x)=O_{k,m,\lambda}(R_N^{2\lambda})\). To see this, each gamma ratio in the right half-plane costs \(O(R_N^{m+\lambda})\) by the sector estimate. For a left-half-plane ratio reflect its two gamma factors; the reflected ratio has the same power bound and the sine quotient is bounded whenever \(|\Im j|\ge1\). Near the negative real intercept with \(|\Im j|\le1\), the real part of the left variable plus \(2\lambda\) differs from \(-N-1/2\) by \(O(R_N^{-1})\), so the sine denominator stays bounded away from zero there as well. The explicit polynomial costs \(R_N^{2m}\) in the denominator. The subtracted rational ratios are uniformly bounded. [Gamma ratio estimate](https://dlmf.nist.gov/5.11.E12) · [Reflection identity](https://dlmf.nist.gov/5.5.E3)

For \(p=L+1\), the circle integral of \(B_m(z)/(z-x)^{p+1}\) tends to zero, since \(\lambda<p\). The residue theorem therefore yields
\[
       B_m^{(p)}(x)/p!=(-1)^p\sum_{h\ge0}\frac{b_h}{(x-w_h)^{p+1}}>0.
\]
All terms have the same strict sign after the prefactor. This proves (2); in fact \(B_m^{(p)}\) is strictly completely monotone on \(x>w_0\). [Independent residue and contour check](../verification/raised-residues-review.md)

## Initial differences on the actual degree lattice

Set \(a=\lambda-1\). For the row grid \(X_i=x_i\), write \(b_{m,h}=B_m[X_m,\ldots,X_{m+h}]\), using ordinary divided differences. Define
\[
 D_m=k-2m+a,\qquad
 H_m=\frac{(m+\lambda)(k-m+\lambda)}
                {(m+1)(k-m-1+2\lambda)} .
\]
Here the constants \(D_m,H_m\) are used where \(m+h\le d,\ h\ge1\). Directly,
\[
 \begin{split}
 b_{m,0}&=1,\qquad b_{m,1}=\frac{H_m}{\lambda(D_m+1)},\\
 \frac{b_{m,h}}{b_{m,h-1}}
  &=\frac{\lambda+1-h}{(a+h)(m+h)(k-m+2\lambda-h)}
                          \qquad (h\ge2,\ m+h\le d).                  \tag{3}
 \end{split}
\]
In particular these initial differences are positive through \(h=L+1\).

For the calculation, the actual tail recurrence is \(B_m=1+(p_j(m+1)/p_j(m))B_{m+1}\) on \(j\ge m+1\). The ratio is \(c_m(x-X_m)/(x-x_{m-a})\), \(c_m=H_m(D_m-1)/(D_m+1)\). Thus \((x-x_{m-a})(B_m-1)=c_m(x-X_m)B_{m+1}\) on the physical lattice, with both sides zero at its first site (interpret the right there as zero). Taking the first two sites gives the stated \(b_{m,1}\) since \(X_{m+1}-x_{m-a}=\lambda(D_m-1)\). On the first \(h+1\) sites with \(h\ge2\), the Newton coefficient of this equation gives
\[
 (X_{m+h}-x_{m-a})b_{m,h}=c_m b_{m+1,h-1}-b_{m,h-1}.
\]
One can obtain it by multiplying the Newton basis by \(x-x_{m-a}\), while the initial factor \(x-X_m\) on the right shifts the basis to \(X_{m+1},X_{m+2},\ldots\). For completeness, dividing the first term on the right by \(b_{m,h-1}\) using the preceding ratios gives
\[
     \frac{(m+1+\lambda)(k-m-1+\lambda)}
                {(m+h)(k-m+2\lambda-h)} .
\]
Subtracting one leaves numerator \((\lambda+1-h)(D_m-h)\); the left coefficient is \((a+h)(D_m-h)\). This proves (3) inductively, with positive denominators on the needed grid.

On *any* ordered choice of grid points at or above \(X_m\), every divided difference of \(B_m\) of orders zero through \(L+1\) is strictly positive. The top order follows from (2) by the divided-difference mean-value formula. Descend one order at a time. Positivity one order higher implies that a divided difference increases when one grid knot is replaced by a larger fresh knot, since the difference equals the knot displacement times the extended divided difference on the union of the knots. Any ordered knot list of a given length can be reached from the initial list by moving its knots from right to left while keeping them distinct. The initial value is positive by (3). On a shorter grid the highest available divided difference is its unique full-grid difference, positive by (3); the same descent then applies. [Independent check of the grid algebra and necessity](../verification/raised-covariance-classification-review.md)

## Clearing the top-order consecutive minor

For \(r=L+2\) consider consecutive tail columns \(q,\ldots,q+r-1\) and put \(m=q+1\). If the first of the chosen rows is less than \(m\) the determinant is zero. Otherwise subtract successive columns to obtain \(p(m),\ldots,p(m+L),T(q+r-1)\). Divide every row by \(p(m)>0\) and multiply it by
\[
             D(x)=\prod_{i=0}^{L-1}(x-x_{m+i-a}).
\]
All of its roots lie strictly below \(X_m\) since \(a>L-1\). At \(L=0\), the product is one. After removing positive column constants, the first \(L+1\) columns are the polynomials
\[
       P_s(x)=\prod_{i<s}(x-X_{m+i})
                \prod_{s\le i<L}(x-x_{m+i-a}),\qquad 0\le s\le L .
\]
This representation also gives the correct zero entries when \(j<m+s\), by a vanishing numerator factor. Their ascending coefficient determinant is strictly positive: evaluation at \(X_m,\ldots,X_{m+L}\) gives a lower triangular matrix with strictly positive diagonal, divided by a positive Vandermonde. The last column differs from \(D B_m\) by a linear combination of these first columns.

On any \(L+2\) selected rows the determinant is therefore a positive factor times the order-\(L+1\) divided difference of \(D B_m\). The divided-difference product rule writes it as a sum of \(D[x_0,\ldots,x_i]B_m[x_i,\ldots,x_{L+1}]\) for increasing sites \(x_0,\ldots,x_{L+1}\). All divided differences of \(D\) through its degree are positive on \(x\ge X_m\), by the positivity of each linear factor and its derivatives; higher ones vanish. Every required divided difference of \(B_m\) is positive, and the \(i=0\) term is strictly positive. This proves every consecutive top-order minor on its active first rows.

The [product classification and tail summation](gegenbauer-consecutive-minors.md) already give all orders up to \(L+1\), including order one when \(L=0\). Each consecutive column block has a strict minor on the rows of its positive triangular diagonal. Smoothing by a strictly totally positive matrix on the left and applying the consecutive-column criterion from the same proof gives all top-order minors on arbitrary columns. At each positive integer parameter, the product and the strict tail already have nonnegative minors of all orders. This completes the sufficient direction of (1).

## Sharpness at the diagonal of the physical array

Let \(0<\lambda\notin\mathbb Z\). Choose integers \(M=M(k)\) with \(M/k\to\gamma\in(0,1/2)\). At \(j=M+O(1)\), the adjacent linearization ratios give for each fixed \(a\ge0\)
\[
  \frac{p_j(j-a)}{p_j(j)}\longrightarrow\frac{(\lambda)_a}{a!}.
\]
Indeed for \(1\le v\le a\) the successive ratio \(p_j(j-v+1)/p_j(j-v)\) tends to \(v/(v+\lambda-1)\): both degree fractions away from the diagonal tend to one, as do the fixed-column factors at \(j-v\), with \(k-2j\) of order \(k\). Thus a strict tail with integer offset \(v=j-q-1\) divided by \(p_j(j)\) tends to \(b_v=(\lambda+1)_v/v!\) if \(v\ge0\), and vanishes for \(v<0\).

Take \(r=L+3\), rows \(M+2,\ldots,M+r+1\), columns \(M,\ldots,M+r-1\). Their row-normalized determinant tends to \(\det(b_{1+i-h})_{0\le i,h<r}=\binom{\lambda+1}{r}<0\). To verify the determinant formula, expand the upper Hessenberg determinant along its first column (or transpose and expand along its first row). Its leading principal determinants \(d_r\) satisfy \(d_0=1,\ d_r=\sum_{t=1}^r(-1)^{t-1} b_t d_{r-t}\), since its superdiagonal is \(b_0=1\). The generating function is the reciprocal of \(\sum b_t(-z)^t=(1+z)^{-\lambda-1}\). Exactly one factor is negative in \(\binom{\lambda+1}{L+3}\). Therefore actual minors in every sufficiently large total degree are negative at this order. This proves necessity and (1).
