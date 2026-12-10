# A first-cut normalization for the two-column Schubert signs

Write \(A_m=P_m^{(1,1)}/(m+1)\), let \(r=\cos h\) be a positive zero of \(A_n\), and let \(c\) be the corresponding positive zero of \(J_1\). The rank has short columns of heights 1 and 2 with arbitrary finite nonnegative weights and two distinguished heights \(1\le H\le K<n\). Set \(X=Hh\), \(Y=Kh\). The mixed two-column term groups feasible placements with \(a<j\le H\), \(j<k\le K\), with \(a=0,1,2,2\) for the empty and three raw short masks. The two original singleton short masks are added for one of the physical groups. [Mixed cut formula](../../../phase-nine/schubert/two-flag-theorem.md) · [Motzkin–rook model](https://www.symmetricfunctions.com/schubertMatroidZ.htm)

## Normalizing the exact diagonal summation

Use the [finite Fourier representation](../../../phase-ten/schubert/finite-fourier-triangle.md) of the signed triangle \(T_n(X,Y)\), so the exact empty group is multiplied by \(h^2\), and each exact marked group by \(h^2/(m_S\sin h)\), with \(m_S=1,2,1\). The sign of \(T_n\) to be established is \((-1)^i\) at Bessel index \(i\), because \(rA_{n-1}(r)\) has sign \((-1)^{i-1}\). This rank-index convention counts from the largest positive Jacobi root.

Let \(P_h(v)=1+ihv/2-(hv)^2/12\), where the \(i\) in this expression is the imaginary unit. The surrogate \(T_*(X,Y)\) replaces the finite Fourier density, phase and lattice factor by the quadratic density, corrected phase and \(P_h\) of that representation. Its exact counterparts before replacement use \(C_h(v)=hv\cot(hv/2)/2+ihv/2\). On \(0\le h\le1/10\), \(c\ge13\), the two pair measures have norm below \(4.5\), and their variation difference is below \(0.50h^4\). The reflected phase error \(5h^4/c^3\) fits the original \(0.058h^4\) bound on the reflected measure for every \(c\ge13\) (in particular \(0.055+1.003\cdot5/13^3<0.058\)). The frequency coordinates obey \(|\beta|,|\gamma|,|\beta+\gamma|\le2\).

**Lemma.** Normalize the empty group by \(X(X+h)\), and a marked group by \(X-ah\). For \(0<h\le1/10\), \(13\le c\le26\) and physical cutoffs, the normalized true value differs by less than \(20h^4\) from the corresponding divided difference of \(T_*\) in the first cut. The divided difference is of order two with knots \(-h,0,X\) for the empty group, and order one with knots \(ah,X\) for the marked group. These approximations extend without singularities through \(h=0\) and through coincident knots.

For marked masks \(T_n(ah,Y)=0\). The empty term vanishes at \(X=0\) and \(X=-h\). For the second zero note that \(C_h(\beta)\int_0^{-h}e^{i\beta s}\,ds=-h\). Substitution into the exact lattice sum leaves a function of \(\gamma\) alone. The projection of the pair measure onto \(\gamma\) is zero. Indeed at \(s=0\) the empty early factors have values \(A_0=1\) and \(A_n=0\), which cancel the entire empty pair integrand. Consequently both normalized true values are exactly the stated divided differences of \(T_n\).

To compare them, let \(R_C(v)\) denote the \(X\)-derivative of the single-atom triangle at \(X=v\):
\[
 R_C(v)=C_h(\gamma)C_h(\beta)\int_v^Y e^{i\beta v+i\gamma t}\,dt
       +C_h(\gamma)\frac{C_h(\beta)-C_h(\beta+\gamma)}{i\gamma}
                                 e^{i(\beta+\gamma)v}.
\]
Use \(R_P\) for the atom with both factors replaced by \(P_h\). The diagonal coefficient is bounded by the derivative bound in the continuous frequency \(\beta\); it has a removable value when \(\gamma=0\). The [lattice bounds](../../../phase-ten/schubert/finite-fourier-triangle.md) give
\[
\begin{aligned}
 |R_C(v)|&\le1.005|Y-v|+.542h,&
 |R_C-R_P|&<.047h^4(|Y-v|+1),\\
 |R_C'(v)|&\le2.010|Y-v|+1.005+1.084h,&
 |R_C'-R_P'|&<h^4(.094|Y-v|+.141).
\end{aligned}
\]
The derivative of the integral in \(v\) adds its lower endpoint and the multiplicative factor \(i\beta\) on the integrand. The derivative of the diagonal term has the factor \(i(\beta+\gamma)\). Hence
\[
 \begin{aligned}
 |\partial_X(T_n-T_*)(v)|&< h^4(.72|Y-v|+.25),\\
 |\partial_X^2(T_n-T_*)(v)|&<h^4(1.44|Y-v|+1.20).
 \end{aligned}
\]
For the first divided difference use \(ah\le v\le X\). For the second use \(-h\le v\le X\) and half the supremum of the second derivative. For every \(c\ge13\) the common bound is \(h^4[.72(c+h)+.60]\), below \(20h^4\) for \(c\le26\). The interpolation error now controls the normalized value even if the admissible first cutoff has only one possible row.

## The interval calculation

At lattice angle samples \(h_j=j/120\) for \(j=0,\ldots,12\), the existing polynomial sections in the first cut are built at terminal parameters \(z=c-Y\) on integer knots. The samples use a degree-168 Maclaurin polynomial for \(g(x)=2J_1(x)/x\) in the surrogate. The first-cut divided differences of each polynomial are evaluated by synthetic division. For the empty group this takes two steps, first at zero and then at \(-h\). For a marked group it takes one at \(ah\). Both operations can be made before the terminal interpolations, with no small denominator.

For clarity, the terminal \(z\)-interpolation uses degree nine on each unit strip, matching derivatives of orders zero through four at both endpoints. The angle uses the thirteen rational samples and degree twelve. The first cut uses ten equally spaced samples on tiles of width \(1/4\) and degree nine. The data are turned into lower Bernstein ordinates with rational inverse evaluation matrices. For each orientation \((-1)^i\), the verifier subtracts \(20h^4+1.1\cdot10^{-6}\) before subdivisions.

The extra debit follows from the following uniform bounds.

- On the real sample domain all arguments of the Bessel polynomial have absolute value at most \(27\). Through derivative order fourteen the Maclaurin replacement costs at most \(27^{155}/155!<10^{-50}\) per derivative. This follows by differentiating the semicircle representation and applying Taylor's theorem. The quadratic measure operator adds at most two derivatives. The marked finite differences have reciprocal sine at most \(121\) at nonzero angle samples and are evaluated directly by a derivative at zero. The terminal jets, the two divided differences and the lattice operators require fewer than fourteen derivatives of any factor in the original Bessel expression. Bounding every exact Bessel derivative by one, then applying the product rule and integrating over intervals of length at most \(27\), gives a sample error below \(10^{-35}\). Even multiplying by the interpolation norms \(3\cdot 2^{12}\cdot 2^9\) leaves this below \(10^{-25}\).
- For any real terminal derivative of order \(r\ge1\), taking one first-cut derivative eliminates the integration over \(v\), and the terminal differentiation multiplies the upper endpoint integrand by \((i\gamma)^{r-1}\). Taking another first-cut derivative adds \(i\beta\). The simplex formula for divided differences averages these derivatives with mass 1 or \(1/2\), respectively. Thus the tenth terminal derivative of the normalized surrogate is bounded by \(4.5(1.002)^2 2^9\). The unit-width Hermite remainder is bounded by this quantity divided by \(10!4^5\), below \(6.3\cdot10^{-7}\).
- On \(|h|\le1\), the quadratic surrogate's pair measure has complex variation below 900, as in the finite Fourier representation. The marked divided differences use points in the convex hull of \(ah,X\), and the empty differences use those of \(-h,0,X\). In both, \(|\operatorname{Im}v|\le2\), \(|Y-v|\le28\) and the Fourier exponential in the row integral has modulus at most \(e^8\); the diagonal one at most \(e^4\). Use \(|P_h|\le7/3,\ |P'_h|\le5/6\) in the row expression. For \(T_*''\), also include the boundary of its first integral and the factors \(i\beta,i(\beta+\gamma)\), then divide the absolute bound by two. Both normalized zeroth jets have modulus below
\[
 900\{(7/3)^2(28.5)e^8+(7/3)(5/6)e^4\}<4.3\cdot10^8.
\]
The normalized terminal derivatives through order four have modulus below \(900(7/3)^2 2^3 e^4<2.2\cdot10^6\). The absolute sum of Hermite endpoint weights at a Bernstein index is below three, so each terminal coefficient is holomorphic in \(h\) and bounded by \(5\cdot10^9\) on the unit circle. The Cauchy interpolation remainder on \([0,.1]\) is below \(2.5\cdot10^{-9}\) by the existing degree-twelve formula.
- For the tenth first-cut derivative of a normalized zeroth jet at real angles, the simplex formula differentiates \(T_*\) to order 11 or 12. Its row integral then differentiates to order 10 or 11. For \(I(v)=e^{i\beta v}\int_v^Y e^{i\gamma t}dt\), its \(k\)-th derivative has modulus at most \(2^k|Y-v|+k2^{k-1}\) by repeatedly differentiating the lower endpoint. The same bound works when \(v>Y\) by reversing the integration. Here \(|Y-v|<27\). Including the lattice coefficients, the diagonal and the simplex mass yields a bound below \(155,000\). For a normalized terminal jet of order \(1\le r\le4\), the upper endpoint estimate is below \(4.5(1.002)^2 2^{10+r-1}<37,100\). The sum of the Hermite weights on the positive-order jets is below two. Thus \(250,000\) bounds the tenth first-cut derivative of every terminal coefficient. Angle interpolation increases this by at most \(2^{12}\). The remaining degree-nine interpolation error on a tile of width \(1/4\) is bounded by
\[
 \frac{250000\cdot2^{12}}{10!}\frac{9!}{4\cdot36^{10}}<10^{-8}.
\]
Together these losses are less than the additional constant debit.

The geometry uses \(X\le Y,\ X\ge(a+1)h,\ z\ge2.49h\). In fact the [same-index bracket](../../../phase-nine/schubert/sturm-transfer.md#same-index-spectral-comparison) gives \(0\le(n+\tfrac32)h-c\le h/(n+\tfrac32)\), and \(K\le n-1\). This gives the last inequality for every rank in the continuum part and implies \(n h<c\). The [three half-wave theorem](../../../phase-ten/schubert/true-third-wave.md) covers \(Y\le3\pi\) directly. The checker therefore covers the band beyond it by all integer strips up to \(\lceil c-3\pi\rceil\), clipped by \(X+z\le c\). All clipped inequalities use outward rational endpoints. There is no first-cut corner exclusion.

At ranks below the continuum threshold, [the integer checker](check_lower_ranks.py) uses the [existing true Jacobi brackets and product error](../../../phase-ten/verification/fourth-low-ranks.md). It checks the four physical groups through the streaming exact sum, including addition of the two distinct short singleton masks. The [bounded-height theorem](../../short-height-interlacing/schubert/double-through-86.md) supplies the ranks and heights with \(K\le86\).

## The fifth and sixth positive nodes

**Theorem.** For every rank in which the fifth or sixth positive Jacobi node exists, and every choice \(3\le H\le K<n\), each present mixed group has the strict outward sign at that node. This applies to \(1^p,2^q,H,K\) for arbitrary \(p,q\) and finite nonnegative weights. Together with the earlier results, the first six positive nodes now have the required signs across all ranks and both height parameters.

For the fifth node the algebraic check covers ranks 88 through 169 for \(K\ge87\). The Bessel root is below \(16.471\), so every rank from 170 has \(h<.1\). For the sixth the algebraic check covers ranks 88 through 199 for \(K\ge87\); the Bessel root is below \(19.616\), and every rank from 200 has \(h<.1\). The low-rank ranges cover 387,942 and 784,672 pairs of heights, respectively. For \(K\le86\), the earlier all-rank result applies. The interval runs give strict positivity for all four raw groups on eight and eleven terminal bands respectively. The smallest lower ordinate over the eight runs is \(354529068350/2^{50}\), at the sixth node's empty short mask. This is a bound for the normalized signed quantity. The replay contains the receipt for every mask. The other positive Jacobi nodes still enter the full real-rootedness question. [First three nodes](../../../phase-ten/schubert/true-third-wave.md) · [Fourth node](../../../harvest/2026-12-09/schubert-fourth-node.md) · [Fifth node, empty mask](../verification/node5-mask0.log) · [Remaining interval and integer checks](../verification/nodes5-6.log)
