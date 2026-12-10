# Two long columns through rank 512

For every admissible rank \(n\le512\), every \(1\le H\le K<n\), and any independent finite nonnegative weights on the columns of \(1^p,2^q,H,K\), the \(Z\)-polynomial has \(n\) simple negative roots. The new finite verification certifies every physical mixed group at every positive Jacobi node for \(88\le n\le512\) and \(3\le H\le K\), \(87\le K<n\). The [height-86 theorem](../../short-height-interlacing/schubert/double-through-86.md) and the inherited single-long-column theorem cover all other admissible parameters.

## Isolating every positive node

Write \(u=\sqrt{1-x^2}\) and \(d_j=u A_j'(x)/j\), with \(d_0=0\). The [Jacobi recurrence](../../../phase-nine/schubert/finite-certificate.md) is the rotation with entries \(x,u\) applied to \((A_j,jd_j/(j+3))\), starting at \((1,0)\). Its Euclidean operator norm is at most one. At scale \(2^{72}\), the program rounds the sine down and each product down. If \(s\) is the stored integer sine at a rational endpoint \(x=X/2^{72}\), two integer square limbs verify
\[
 X^2+s^2\le 2^{144}<X^2+(s+1)^2 .
\]
The rotation with the stored sine is also a contraction. Rounding \(jd_j/(j+3)\) costs less than one unit and the two final coordinates together cost at most \(\sqrt5\) units. Replacing \(u\) with the rounded sine costs less than one unit on an exact state. Thus \(6n\) units suffice to certify either strict endpoint sign. The candidate routine only proposes the centers. There are exactly \(\lfloor n/2\rfloor\) disjoint sign-changing brackets, explicitly checked in decreasing order inside \((0,1)\). Orthogonality and parity exhaust the positive zeros of \(A_n\).

To evaluate at an unknown root \(r\) inside its bracket, the code rounds the bracket midpoint to scale \(W=2^{55}\) and uses integer radius \(D\) about the rounded midpoint. The bracket right endpoint supplies a lower bound \(U/W\) for the sine throughout the enlarged evaluation from the rounded center to \(r\). In the case where the rounded center falls to the left of the bracket, the monotonicity of the sine keeps the same lower bound. Rounding each final coordinate only once gives center error \(4n/W\). The derivative bound \(|A'_j|\le j/u\) from the contraction gives a uniform error \(E/W\), where
\[
 E=4n+\left\lceil nDW/U\right\rceil+3D+5.
\]
The last terms allow the same error budget for the abscissa-dependent coefficients and for \(R=rA_{n-1}(r)\). The program checks \(E/W<1/100\) and certifies the sign of \(R\) independently at each root.

## Evaluating all height pairs

With \(b=(5r^2-1)/4\), \(y=(r^2-1)/4\), and \(\alpha=(2n+1)/(n-1)\), use the [true-node pair decomposition](../../../phase-nine/schubert/two-flag-theorem.md) as implemented in the [bounded-height verifier](../../../phase-ten/schubert/check_bounded_convolution.py). For each individual mask \(F\) and its corresponding constant \(d\), the summand after multiplication by \(R\) has the form
\[
 d+F_j A_{n-j}+F_k A_{n-k}-F_j A_{k-j} A_{n-k}.
\]
Here \(1\le j<k\le K,\ j\le H\), and the first admitted \(j\) is \(1,2,3,3\) for the four individual masks. The coefficients \(d\) are \(0,R,R\alpha b,R(1+\alpha y)\), respectively. In the combined physical group at \(j=2\) only the first short mask contributes. At \(j\ge3\) its two masks and two drifts are added before forming the products. For each \(k\), a running sum over \(j\) updates the whole prefix array. At \(H=K\) the prefix at \(H=K-1\) is exact because there is no pair with \(j=k\).

Each true \(A_j\) has modulus at most one. The bounds \(|b|\le1\), \(|y|\le1/4\), \(|R|\le1\), \(\alpha<3\) give \(|F_j|\le4\) and \(|d|\le4\) also for the combined group. Put \(e=E/W\). The two transformed mask products at scale \(W\) each cost less than \(2.21e\), so the mask error is below \(8e\). The drift error before its final conversion of scale is below \(10e\), by the bounds \(|\widehat{\alpha b}-\alpha b|<4e\), \(|\widehat{\alpha y}-\alpha y|<4e\) and the error \(e\) in \(R\). Each two-factor term costs less than \(13e\) and the three-factor term less than \(18e\) before their final conversions. These estimates follow by inserting the exact value of each factor in turn, using \(e<1/100\) and \(1/W\le e/5\). Converting the products and drift to scale \(S=2^{38}\) introduces at most one unit per conversion. The debit \(\lceil100eS\rceil+16\) per unordered pair therefore strictly bounds the rounded summand error, including at the exceptional first row of the combined group. Each stored pair contribution has modulus below \(20S\), which keeps even a complete prefix and its debit inside signed 64-bit range at the code's rank cap of 1500.

The verifier compares each oriented integer prefix with its full debit. In the guarded run, there were exactly
\[
 \sum_{n=88}^{512}\left\lfloor n/2\right\rfloor=63,644,\qquad
 \sum_{n=88}^{512}\left\lfloor n/2\right\rfloor
       \sum_{k=87}^{n-1}(k-2)=4,019,785,984
\]
positive nodes and node–height tuples, respectively, including the diagonal via the exact prefix identity. The least certified margin over the four physical groups was \(7,280,880/2^{38}\) at \(n=512\), node 256 from the right, \(H=3,\ K=87\), in the two-short mask. The strict node signs and the inherited signs for the remaining weight terms give \(n\) simple negative roots by the [alternating-node argument](../../../phase-nine/schubert/two-flag-theorem.md#exact-positivity-and-root-count), including the all-zero weights by Jacobi orthogonality.

On the [guarded runner](../../../phase-nine/run_on_kanako.py), compile with GCC and run

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra check_finite_all_angular.cpp -o check_finite_all_angular
./check_finite_all_angular 88 512 all
~~~

[Integer verifier](check_finite_all_angular.cpp) · [Guarded receipt](../verification/finite-all-angular-88-512-kanako.log)

The independent [100-bit rank-512 spot check](../verification/finite-all-angular-rank512-spot-kanako.log) used the [earlier rational-polynomial verifier](../../../phase-ten/schubert/check_bounded_double.py) at the minimum-margin tuple. It proved a lower bound of \(2^5\) on the positive normalized quotient at that root.

## Extension through rank 544

The same integer verifier exhausts **ranks 513 through 544**. It checks 8,448 positive Jacobi nodes and 1,139,598,672 node–height tuples. Its least lower margin in the four physical groups is \(6{,}257{,}065/2^{38}\), at rank 544, node 272 from the right, \(H=3,K=87\), in the two-short group. Combined with the first run, every two-long-column board in the theorem has simple negative roots for all ranks through 544. [Guarded receipt](../verification/finite-all-angular-513-544-kanako.log)

~~~sh
./check_finite_all_angular 513 544 all
~~~
