# Exact higher minors of the degree-balancing Gegenbauer kernel

Fix \(k\) and \(\lambda>0\), set \(a=\lambda-1\), and let \(p_j(q)\) be the probability of degree \(k-2q\) in the normalized Gegenbauer product with degrees \(j,k-j\), where \(0\le j\le\lfloor k/2\rfloor\). Write \(x_t=t(k-t)\) for real \(t\). On the common positive support of \(r\) consecutive columns \(q,\ldots,q+r-1\), the sign of every \(r\)-row minor in increasing row index is
\[
       \operatorname{sgn}\prod_{d=0}^{r-2}(a-d)^{r-1-d}.              \tag{1}
\]
Here \(r\ge2\), the row indices are distinct, at least \(q+r-1\), and at most \(\lfloor k/2\rfloor\). Thus for every \(1<\lambda<2\) the balanced product probabilities have positive order-two but strictly negative order-three minors on consecutive common-support columns. For integral \(a\ge0\) all such minors of order \(a+2\) and above vanish, consistently with the polynomial dependence of each interior entry after row and column scaling. Formula (1) concerns consecutive columns on common support; the triangular support boundary can change the sign.

In the Schubert case \(\lambda=3/2\), the raised covariance weights themselves also fail total nonnegativity. They have a strictly negative minor of order four, already at total degree 14. This obstructs an all-order variation-diminishing argument for repeated changes of sign in the raised Jacobi sequence. The [order-two comparison](balanced-covariance.md) remains available.

More generally there is a sharp classification for the **full product probability matrix**, including its zeros outside the triangular support. Fix an integer \(s\ge2\). For every total degree \(k\), all minors of \(p\) of order at most \(s\) are nonnegative if and only if **\(\lambda\) is a positive integer or \(\lambda>s-1\)**. In particular the kernel has nonnegative minors of all orders at every degree exactly at the positive integer parameters. The raised covariance kernel inherits this sufficient condition for nonnegativity of order \(s\); the converse for the raised kernel does not follow from the product classification.

## A rational interpolation determinant

Dividing successive columns of the [classical Gegenbauer product formula](https://dlmf.nist.gov/18.18.E22) shows that, apart from positive column factors,
\[
     \frac{p_j(l+1)}{p_j(l)}
       =c_l\frac{(j-l)(k-j-l)}{(j-l+a)(k-j-l+a)}
       =c_l\frac{x_j-x_l}{x_j-x_{l-a}},\qquad c_l>0 .
\]
Only ratios through \(l\le q+r-2\) are used, so all denominators there are positive even for \(0<\lambda<1\). Put \(\alpha_i=x_{q+i}\), \(\beta_i=x_{q+i-a}\), \(0\le i\le r-2\). Divide each row by its first entry and take out the accumulated positive column factors. On multiplying the row at \(x\) by \(\prod_i(x-\beta_i)\), the \(m\)th column, starting at zero, becomes the degree-\((r-1)\) polynomial
\[
       P_m(x)=\prod_{i<m}(x-\alpha_i)\prod_{m\le i\le r-2}(x-\beta_i).
\]
The evaluation determinant at any ordered points \(x_{j_1},\ldots,x_{j_r}\) is their Vandermonde times
\[
                     \prod_{0\le i\le l\le r-2}(\alpha_i-\beta_l).
\]
Indeed this factor is the determinant of the polynomial coefficient matrix in ascending powers. Evaluate instead at \(\alpha_0,\ldots,\alpha_{r-2},t\), divide by the Vandermonde and take \(t\to\infty\). The first \(r-1\) rows are lower triangular and the last diagonal coefficient tends to one after division by \(t^{r-1}\). Canceling the Vandermonde among the \(\alpha\)'s gives the stated product. Its factors have the sign of \(a-(l-i)\), since \(t\mapsto t(k-t)\) is strictly increasing up to \(k/2\), including negative \(t\). When \(a<0\) all arguments still lie below \(k/2\) on the stated common support. Collecting the equal signs proves (1).

## From consecutive columns to every minor

Suppose \(a>s-2\). For any order \(2\le r\le s\), every consecutive \(r\)-column block beginning at \(q\) has nonnegative minors on **all** increasing \(r\)-row lists. If the smallest row index is below \(q\), that row vanishes. Otherwise the rational determinant above remains valid with the triangular zeros: all poles \(x_{q+l-a}\), \(0\le l\le r-2\), are strictly below \(x_q\). The zero factor \(x_j-x_j\) supplies every vanishing entry to the right of its physical support. Every factor of the determinant is positive, so all these minors with first row index at least \(q\) are strictly positive. In each such column block there is at least one strict minor, for example the one on its identically indexed rows.

Here is an elementary criterion converting this result into nonnegativity on arbitrary columns. First, in a matrix for which every minor on consecutive columns and arbitrary rows up to order \(s\) is strictly positive, all minors up to that order are strictly positive. To see it, fix any \(r\le s\) rows and divide each column by its positive entry in their first row. Subtract successive columns and discard the constant first row to form an \((r-1)\)-row difference matrix. On any subset of these rows each consecutive-column minor of the difference matrix is the normalized original minor on the same rows extended by the first row and one extra column. Thus these minors are strictly positive. By induction all minors of the difference matrix are strictly positive. For any original column set \(i_1<\cdots<i_r\), the normalized determinant is a sum of the \((r-1)\)-minors of this difference matrix, choosing one column in each of the nonempty gaps \([i_t,i_{t+1})\). This follows by telescoping successive selected columns, then expanding multilinearly. Every term is positive.

For the triangular matrix, multiply on the left by \(G_\epsilon(i,j)=\exp(-(i-j)^2/\epsilon)\). All minors of \(G_\epsilon\) are strictly positive: positive row and column scales reduce it to \((e^{2i/\epsilon})^j\), whose consecutive-column minors on arbitrary rows are positive Vandermondes; now apply the strict criterion. Cauchy–Binet gives strictly positive consecutive-column minors up to order \(s\) for \(G_\epsilon p\), because every summand is nonnegative and the identically indexed rows give a strict summand. Apply the criterion again and let \(\epsilon\downarrow0\). This proves all the required weak minors of \(p\).

At integral \(a=m\ge0\), remove the positive row and column factors in the product formula. The remaining triangular matrix is
\[
 D_m(j,q)=\mathbf1_{j\ge q}\prod_{h=1}^m(x_j-x_{q-h}),\qquad
 D_0(j,q)=L(j,q)=\mathbf1_{j\ge q}.
\]
Indeed the two gamma ratios on the common support reduce to \(\prod_{h=1}^m(j-q+h)(k-j-q+h)\). For \(m\ge1\) the exact column difference is
\[
 D_m(j,q)-D_m(j,q+1)=(x_q-x_{q-m})D_{m-1}(j,q).
\]
It also holds at \(j=q\) and below the diagonal. Telescoping gives \(D_m=D_{m-1}\operatorname{diag}(x_q-x_{q-m})L\), where every diagonal entry is positive. Every minor of \(L\) is zero or one: subtract successive selected columns, which leaves an ordered family of disjoint index intervals in the selected rows, with the final column their last upper ray. Cauchy–Binet proves total nonnegativity at every integer parameter. For nonintegral \(a\ge0\), the common-support minor of order \(\lfloor a\rfloor+3\) in (1) is strictly negative whenever \(k\) is large enough to supply the rows. At \(-1<a<0\) the order-two sign is already strictly negative. This proves necessity and sharpness. Right multiplication of \(p\) by the strictly lower triangular step matrix, a translated submatrix of \(L\), takes upper tails. The positive row and column factors in the raised weights do not change minor signs, proving the stated inheritance.

## Two exact finite obstructions

At \(k=8,\lambda=3/2\), the rows \(j=2,3,4\) and columns \(q=0,1,2\) of \(p\) have determinant \(-2/347633\). For the covariance kernel use \(k=14\), \(j=4,5,6,7\), and \(q=0,1,2,3\). Before multiplication by its positive row and column factors the raised kernel is the strict upper tail \(T_j(q)=\sum_{m>q}p_j(m)\). On the indicated indices it is exactly
\[
 \begin{pmatrix}
 7457/10005&163/345&534/2185&630/7429\\
 7717/10005&3422/6555&11418/37145&1098/7429\\
 149197/190095&61099/111435&668/1955&72/391\\
 1529989/1938969&744199/1337220&10477/29716&2911/14858
 \end{pmatrix},
 \qquad \det T=-322543/1318261040819850 .
\]
For direct rational reproduction, start the unnormalized row at one and multiply successively by
\[
 \frac{k+\lambda-2l-2}{k+\lambda-2l}
 \frac{k+\lambda-l}{k+\lambda-l-1}
 \frac{\lambda+l}{l+1}
 \frac{k-l-1+\lambda}{k-l-1+2\lambda}
 \frac{(j-l)(k-j-l)}{(j-l+\lambda-1)(k-j-l+\lambda-1)}
\]
for \(0\le l<j\), then divide by the row sum. The actual covariance weights multiply the upper tail by \(2(k-2q+\lambda-1)/(j(k-j))\), a positive column factor times a positive row factor. The fourth-order obstruction is therefore on the actual covariance mixture. The [all-parameter strict-tail theorem](raised-covariance-classification.md) proves order three for the Schubert kernel and determines its exact order at every Gegenbauer parameter.
