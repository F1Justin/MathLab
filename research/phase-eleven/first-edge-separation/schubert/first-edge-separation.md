# A uniform endpoint exclusion for adjacent Schubert rows with two columns

**Theorem.** There is an absolute integer \(N\) such that, for \(n\ge N\), no adjacent pair of two-column Schubert rows has a common real zero with \(n\theta\le12\), where \(\theta=\arccos |x|\) and \(x=(1+t)/(1-t)\). This holds for every \(1\le H\le K<n\), each admissible appended row and arbitrary finite nonnegative selected-column-set weights shared across both rows. In combination with the existing upper localization, every common root at large rank lies in a bounded angular window whose lower endpoint is strictly above \(12/n\). [Upper localization](../../angular-localization/schubert/mixed-extreme-interlacing.md)

At each scaled angle the proof uses one linear functional of the two limiting row values. It works simultaneously for every placement group, including when either height is bounded. The certificate covers both height parameters and the scaled angle by rational polynomial arithmetic.

## The separating functional

Use \(T=n\theta\), \(X=T^2/4\), and \(g(u)=2J_1(u)/u\), with \(g(0)=1\). For \(0\le s\le t\le1\), the one- and two-mark kernels at total scaled length \(\ell\) are
\[
\begin{aligned}
K_s(\ell)&=g(T\ell)-g(Ts)g(T(\ell-s)),\\
K_{s,t}(\ell)&=g(T\ell)-g(Ts)g(T(\ell-s))
  -g(Tt)g(T(\ell-t))+g(Ts)g(T(t-s))g(T(\ell-t)).
\end{aligned}
\]
The empty kernel is \(g(T\ell)\). For each group take \((F,Y)=(K(1),K'(1))\), with the derivative in \(\ell\) at fixed marks. Apply
\[
           \mathcal L_X(F,Y)=-Y-\frac{32}{375}X^4 F .
\]
For \(1\le X\le4\), the following three expressions are uniformly positive:
\[
\begin{aligned}
 &\mathcal L_X(g(T),Tg'(T)),\\
 &\frac1{\alpha^2}\int_0^\alpha
          \mathcal L_X(K_s(1),K_s'(1))\,ds \qquad(0<\alpha\le1),\\
 &\frac1{\alpha^2\beta}\int_0^\alpha\int_s^\beta
          \mathcal L_X(K_{s,t}(1),K_{s,t}'(1))\,dt\,ds
                              \qquad(0<\alpha\le\beta\le1).
\end{aligned}
 \tag{1}
\]
The normalization preserves a positive limit for a very short first column. Both quotients have continuous extensions to the faces \(\alpha=0\) and \(\beta=0\), using \(\alpha=\beta h\), \(0\le h\le1\), for the last expression.

## Exact verification on the continuum

Truncate the products of Bessel Taylor series by **total** \(X\)-degree at 12. The coefficient in \(X^k\) of \(g(Tu)\) is \((-1)^k u^{2k}/[k!(k+1)!]\). Differentiate the last segment length for \(Y\), retaining the same total-degree cutoff. In each nonempty kernel the coefficients are divisible by \(s\), by cancellation at \(s=0\) even before the integration. If \(s^p t^q\), \(p\ge1\), is a monomial from the pair kernel, its normalized integral is
\[
 \frac{\beta^{p+q-1}}{q+1}
 \left(\frac{h^{p-1}}{p+1}-\frac{h^{p+q}}{p+q+2}\right),
 \qquad \alpha=\beta h .
\]
For a singleton \(s^p\), the corresponding integral is \(\alpha^{p-1}/(p+1)\). Thus the expressions to check are a polynomial in \(X\), a polynomial on \([1,4]\times[0,1]\) and one on \([1,4]\times[0,1]^2\).

To bound the tails uniformly at the short-column faces, express a product with nonnegative segment lengths \(d_i\) as \(\mathbb E\cos(T\sum_i d_i V_i)\) for independent semicircle variables \(V_i\). At \(\ell=1\), the variable \(\sum_i d_i V_i\) has absolute value at most one. Differentiating in a mark contributes a difference of two semicircle variables, bounded by two. A derivative in \(\ell\) contributes one such variable, of absolute value at most one. The two \(s\)-dependent product tails in the nonempty kernel cancel at \(s=0\) against its constant terms. For the error of \(\mathcal L_X\) on that kernel divided by \(s\), it follows that
\[
 |\mathrm{error}|\ \le\
 4\sum_{k\ge13}4^{2k}\left(\frac1{(2k-2)!}
                         +\frac{8192/375}{(2k-1)!}\right)<10^{-6}.
\]
The empty kernel has a smaller bound from the same Taylor estimate. The integrals of \(s\) with the normalizations in (1) are at most \(1/2\), so subtracting \(10^{-6}\) from each polynomial covers the whole tail. The checker verifies the geometric tail bound with exact fractions.

Convert the three resulting polynomials to Bernstein coefficients on their indicated boxes. The conversion uses exact rational matrix products and rounds the final coefficients down on a dyadic lattice of denominator \(2^{100}\). Every Bernstein coefficient is positive on the three original boxes, without subdivision. The directed lower bounds exceed \(0.225\), \(0.091\) and \(0.030\) respectively. This proves (1). [Exact rational checker](check_first_edge.py) · [Guarded replay](../verification/first-edge.log)

## Separating functionals from four through twelve

For \(4\le T\le12\) truncate each kernel to total \(X\)-degree 25, integrate and normalize as in (1), and keep the \(F\) and \(Y\) components separate. Subdivide \(4\le X\le36\) into 64 equal tiles. At each endpoint choose a vector \((a,b)\) with coordinates that are integers divided by \(10^5\), both of absolute value at most one. Interpolation of the adjacent vectors gives \(\mathcal L_X(F,Y)=a(X)F+b(X)Y\) throughout a tile. A quadrature grid proposes the vectors, which are recorded in the replay. The exact check uses the entire closed tile and every height in the original boxes.

The same semicircle Taylor-tail bound, now with both coefficients of magnitude at most one, gives
\[
 4\sum_{k\ge26}12^{2k}\left(\frac1{(2k-2)!}+\frac1{(2k-1)!}\right)<10^{-7}.
\]
This applies to the nonempty kernels after dividing by \(s\). The empty kernel takes a smaller bound, and the integrals of \(s\) after normalization are at most one.

Convert the two components and their negatives to lower Bernstein bounds. The basis for each tile comes from de Casteljau subdivision with downward rounding. For a degree-\(p\) Bernstein expansion of one component, multiplying by an affine coefficient with endpoint values \(a_0,a_1\) gives the coefficient of index \(i\) as
\[
 \frac{p+1-i}{p+1}a_0 F_i+\frac{i}{p+1}a_1 F_{i-1},
\]
where terms with zero prefactor are omitted. Choose the component or its negative according to the endpoint sign. Add the \(Y\) terms and subtract the tail bound. All coefficients are then strictly positive in every tile, without any further subdivision. The lowest certified margins over the tiles exceed \(0.018\), \(0.034\) and \(0.020\) in the empty, singleton and pair cases. The earlier 32-tile replay for \(4\le T\le8\) gives a separate certificate with total \(X\)-degree 20. [Exact rational checker](check_second_edge.py) · [Radius 12 replay](../verification/phase20-continuation.log) · [Radius 8 replay](../verification/phase20-replay.log)

## Transfer to every height

Let \(A_m(\cos\theta)=\mathbb E(\cos\theta+i\sin\theta\,V)^m\) be the normalized Jacobi row. If \(T_n=n\theta\to T\) in the checked range, then uniformly for \(m\le n+1\) its value and its first two scaled differences approximate \(g(Tm/n)\), \(Tg'(Tm/n)\) and \(T^2g''(Tm/n)\). This follows by inserting zero, one or two factors \(n(\cos\theta+i\sin\theta V-1)\) inside the expectation.

For each singleton or pair mark set \(i\) or \(i,j\), compare the old row contribution and \(n\) times its adjacent difference, divided by \(i/n\), to \((F,Y)/s\) at \(s=i/n,t=j/n\). The error tends to zero uniformly, even when \(i\) is bounded. Indeed for any \(m\ge i\),
\[
 A_m-A_iA_{m-i}=(A_m-A_{m-i})+(1-A_i)A_{m-i}.
\]
For the first difference on the right telescope the scaled adjacent differences over \(i\) steps. For the second factor telescope \(1-A_i\) in the same way. The scaled adjacent difference of this identity uses the scaled second differences in the first telescoping sum. These steps also give the continuous divided difference of the limiting expression at \(s=0\). For two cuts use the exact difference of one-cut contributions
\[
 A_n-A_i A_{n-i}-(A_j-A_i A_{j-i}) A_{n-j},
\]
and apply the same estimates to its two factors and the derivative of the last factor.

In each nonempty group normalize by the sum of \(i/n\) over its placements. The resulting row vector is the weighted average of the limiting kernels divided by \(s\) at the placement sites, with weights proportional to \(i/n\). If both height proportions have positive limits, this is exactly the normalized continuum average occurring in (1), up to its positive mass factor. If the first height proportion goes to zero and the second tends to a positive \(\beta\), the first mark converges to zero in that weighted average, and the second mark becomes uniform on \([0,\beta]\) since \(H/K\to0\). This is the continuous boundary average of (1) divided by its mass. If the taller height proportion also goes to zero, every site converges to zero and the divided kernel has one continuous limit there. The masses in the normalized continuum quotients are \(1/2\) and \(1/2-h/3\in[1/6,1/2]\), so their positivity persists in all these weighted averages. A pair group with no feasible placement can be omitted.

When a new last-row singleton occurs, its value at this scale is \(A_{n+1}-xA_n=O(1/n)\). In a new pair with mark \(n\), the value is the adjacent singleton difference with \(x\) multiplying the old row and is \(O((i/n)/n)\), by the same divided-difference estimate. These add \(o(1)\) to the scaled adjacent difference after division by the old normalizers, since the new cell can occur only in a full-height column. Thus, alongside the empty limit, all active group vectors have strictly positive values under the common functional at the limiting angle. Their convex combinations cannot vanish. Sequential compactness excludes common roots uniformly for sufficiently large \(n\) whenever \(T_n\) has its limit in \([2,12]\). Smaller limiting angles are excluded by the existing signed endpoint comparison, since a common root requires \(n\tan\theta>2\). This proves the theorem. [Signed endpoint comparison](../../endpoint-comparison/schubert/endpoint-and-proportional-interlacing.md)
