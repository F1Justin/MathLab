# All Eulerian-square roots in the unit disk are real at every degree

For every integer \(n\ge1\), all zeros in \(|x|\le1\) of the genuine ordinary Eulerian-square row
\[
                  H_n(x)=\sum_{j=1}^n A(n,j)A_j(x)
\]
are simple. Their only nonnegative member is zero, whose linear coefficient is \(n!\), and every other member is strictly negative. With the convention \(A(0,0)=1\) the degree-zero row is the constant one. Thus any nonreal zero in a degree not covered by the [full-row eventual theorem](eventual_row_interlacing.md) must lie strictly outside the unit disk. The [effective central theorem](effective_quarter_bulk.md) also gives a contiguous set of at least \(\lfloor(n+1)/4\rfloor-1\) simple interlacing roots there. The all-degree assertion on the remaining roots of modulus greater than one is open.

We assume \(n\ge160\) until the final finite check. Put \(G(z)=z\sum_{j=1}^n j!A(n,j)z^j=n!\prod_{i=1}^{n+1}(z+\lambda_i)\), with \(\lambda_i\ge0\) including two zeros, as in the [factorization theorem](factorial_symbol.md). For real \(t\) let \(\Phi(t)=\sum_i\arg(-(1+e^t)/(t+i\pi)+\lambda_i)\) using the individual upper-half-plane arguments. It is strictly increasing. We shall count disks with \(\Phi(t)=h\pi\) for all \(-2.3\sqrt n\le t\le0.13\), then fill the first of these disks.

## Counts on the long intermediate range

On the upper semicircle \(x=e^{-T+i\alpha}\), \(0\le\alpha\le\pi\), write
\[
 \beta_l=\alpha+2\pi l,\qquad \zeta_l=\frac{1-x}{T-i\beta_l},
 \quad r=|\zeta_0|,\quad q_l=|\zeta_l/\zeta_0|,\quad
 u_i=\frac r{r+\lambda_i}.
\]
Here \(H_n(x)=\sum_l G(\zeta_l)\). Start with \(10\le T\le2.3\sqrt n\). In the factorial tilt, the ratio of the weight at \(n+1-j\) to that at \(j<(n+1)/2\) is at least \((rn/e)^{n+1-2j}\). Indeed the factors \(j+1,\ldots,n+1-j\) have geometric mean at least that of \(2,\ldots,n\). Removing matching outermost pairs from this last list increases its geometric mean, since the products of symmetric pairs increase towards its centre. The original geometric mean is \((n!)^{1/(n-1)}\ge n/e\). As \(r\ge(1-e^{-10})/\sqrt{5.29n+\pi^2}\), we have \(rn/e>1\). Symmetry as in the [central proof](effective_quarter_bulk.md) gives \(\sum_{\lambda_i>0}u_i\ge(n-1)/2\).

Write \(1-x=a-ib\), so \(b=e^{-T}\sin\alpha\). Direct subtraction gives
\[
 \Re\zeta_0-\Re\zeta_l=(1-q_l^2)
    \left(\Re\zeta_0-\frac b{\alpha+\beta_l}\right),               \tag{1}
\]
with coincident denominators understood by a limit. For \(l\ne0\) the positive-denominator case has \(\alpha+\beta_l\ge2\pi\); negative denominators only help. Since \(|\arg\zeta_0|\le\arctan(\pi/T)+2e^{-T}\), \(\Re\zeta_0>0.95r\); also \(e^{-T}/(2\pi)<0.001r\), using \(r\ge(1-e^{-T})/\sqrt{T^2+\pi^2}\). In particular the bracket in (1) exceeds \(r/2\). The squared factor modulus ratio is therefore at most \(1-(1-q_l^2)u_i\), by \(|\zeta_0+\lambda_i|\le r+\lambda_i\). Keeping the two zero factors gives
\[
 \left|\frac{G(\zeta_l)}{G(\zeta_0)}\right|
          \le q_l^2\exp[-(n-1)(1-q_l^2)/4].                        \tag{2}
\]

The sum in (2) over \(l\ne0,-1\) is below \(0.28\). Here are explicit bounds, also valid for \(n\ge128\). For \(l=1,-2,2\) respectively, replace \((\beta_l^2-\alpha^2)/n\) in the numerator of \(1-q_l^2\) by \(4\pi^2/n,8\pi^2/n,16\pi^2/n\) from below. In the exponent the denominator \((T^2+\beta_l^2)/n\) is at most \(5.29+9\pi^2/128,5.29+16\pi^2/128,5.29+25\pi^2/128\), respectively. The three resulting bounds total below \(0.251\). For \(|l|\ge3,\ |\beta_l|\le3\sqrt n\), use \((T^2+\beta_l^2)/n\le14.29\); the exponent is at most \(-0.68l^2\) for \(l\ge3\) and \(-0.68|l|(|l|-1)\) for \(l\le-3\). Both tails sum to less than \(0.021\) by their first terms and successive ratios. Where \(|\beta_l|>3\sqrt n\), we have \(1-q_l^2>0.62\), and the squared ratios over all omitted indices sum to at most \((5.29n+\pi^2)(1/24+(\pi^2/8-1)/\pi^2)<n\). Hence this tail is at most \(n e^{-0.155(n-1)}<0.001\).

Suppose \(\Phi(-T)=h\pi\). With \(Q=G(\zeta_{-1})/G(\zeta_0)\) and \(y=\pi-\alpha\), (2) gives
\[
 1-|Q|\ge1-\exp\!\left[-\frac{(n-1)\pi y}{T^2+4\pi^2}\right]>0.32
         \qquad\left(y\ge0.18T^2/n\right).
\]
On \(y\le0.18T^2/n\), the conjugate-reflection identity at \(\pi\) gives \(Q(\pi)=1\) and \((\arg Q)'(\pi)=0\), as in the central proof. For either pole \(0,-1\), logarithmic differentiation of its numerator and denominator gives \(|\zeta_l'/\zeta_l|\le1.001/T\), \(|\zeta_l''/\zeta_l|\le2.01/T^2\), where primes refer to \(\alpha\). These use \(T e^{-T}/(1-e^{-T})<0.0005\), \(T^2e^{-T}/(1-e^{-T})<0.0046\), and \(|T-i\beta_l|\ge T\). Both poles have positive real parts there, since \(aT>|b\beta_l|\), giving \(|\zeta_l/(\zeta_l+\lambda)|\le1\). Each logarithmic second derivative of a factor is bounded by \(3.02/T^2\). Taylor expansion yields
\[
 |\arg Q|\le3.02(n+1)y^2/T^2
            \le3.02(1+1/128)(0.18)^2(2.3)^2<0.53 .
\]
Consequently \(\Re Q>0\) on this remaining segment. With the omitted-pole bound this gives \(\Re(H_n(x)/G(\zeta_0))>0\) on the whole semicircle. Its real endpoints are positive and its net argument change is zero. The principal factor changes argument by exactly \(h\pi\), hence reflection gives exactly \(h\) enclosed roots, with no boundary zeros. The central proof already gives the same counts for \(0\le T\le10\).

## Continuing past the unit circle

Let \(T=-t\) with \(0\le t\le0.13\). On all these upper semicircles \(r\ge2/\pi\) by projecting \(\int_0^1 e^{tv+i\alpha v}dv\) along \(e^{i\alpha/2}\). At \(t=0\) the bracket in (1) is nonnegative: its first term is \(\sin\alpha/\alpha\), and a positive denominator in the second term is at least \(2\pi\). For \(t>0\), \(|\partial_t\zeta_0|\le e^{0.13}/2<0.57\), and the adverse change in the second term is at most \(1.14t/(2\pi)\). Negative denominators contribute favorably. Thus the bracket is at least \(-0.752t\). Moreover \(\Re\zeta_0/r\ge-0.57(\pi/2)t>-0.117\), hence \(|\zeta_0+\lambda|^2\ge0.4415(r+\lambda)^2\). Directly,
\[
 \frac{r^2+2\lambda(\Re\zeta_0-b/(\alpha+\beta_l))}
      {|\zeta_0+\lambda|^2}\ge u^2-1.35t.
\]
Indeed the adverse term is at most \((1.504/(0.4415r))t u(1-u)\le1.35t\). Symmetry gives \(\sum_{\lambda_i>0}u_i^2\ge(n-1)/4\), so the product estimate now reads
\[
       |G(\zeta_l)/G(\zeta_0)|\le q_l^2
                \exp[-0.037(n-1)(1-q_l^2)] .
\]
For omitted indices \(l\ne0,-1\), \(q_l^2<0.112\) and their sum is less than \(0.65\). For positive indices the worst possible ratio is the maximum of the values at \(\alpha=0,\pi\) since its derivative changes sign only from negative to positive; for negative indices it increases with \(\alpha\). For the sum use the inverse-square bound above with \(T^2\le0.13^2\). Thus the total omitted contribution is less than \(0.65e^{-0.037(159)(0.888)}<0.0036\). For the remaining ratio \(Q\), when \(y\ge1/n\) we have \(1-|Q|\ge1-e^{-0.037(159/160)4\pi/(0.13^2+4\pi^2)}>0.011\). When \(y\le1/n\), both numerators have modulus at least \(1.99\), derivatives at most \(1.14\), and the inverse denominators have modulus below \(1/3\); in particular \(|\zeta_l'/\zeta_l|\le4/3,\ |\zeta_l''/\zeta_l|<1.9\). Their arguments have absolute value at most \(\pi/2+0.05+1/n\), by \(|T|\le0.13\), \(|\beta_l|\ge\pi-1/n\), and the numerator angle near the negative axis. Hence \(|\zeta_l/(\zeta_l+\lambda)|\le2\). The same reflection bound \(|\arg Q|\le11(n+1)y^2<0.09\) applies at every integral phase. The winding count therefore continues over the full claimed range.

At the negative-real endpoint of each such circle, \(r=(1+e^t)/\sqrt{t^2+\pi^2}\ge2/\pi\). The factorial-tilted mean is increasing in \(r\), by the variance identity. The [tilt at \(2/\pi\)](effective_quarter_bulk.md) consequently gives \(\sum_i u_i>0.7(n+1)\). By the derivative formula there and Cauchy–Schwarz,
\[
           \Phi'(t)\ge \frac{\pi\sum_i u_i^2}{t^2+\pi^2}
                        >0.155(n+1),\qquad 0\le t\le0.13 .
\]
The phase increment exceeds \(\pi\) for \(n\ge160\). In particular a counted circle has radius strictly larger than one.

## Filling the innermost counted disk

The smallest integer phase \(h_0\pi\) at or past \(t=-2.3\sqrt n\) satisfies
\[
              h_0\le J=\left\lceil\frac{n+1}{2.3\sqrt n}\right\rceil ,
\]
since each factor angle at that point is at most \(\arctan(\pi/(2.3\sqrt n))\). It suffices to show that the first \(J-1\) nonzero roots by complex modulus are simple negative.

Use \(g(i)=(i-1)/\log i\) with \(g(1)=1\), \(b_i=n!g(i)^{n+1}\), and \(a_i=[x^i]H_n(x)\). The [coefficient bounds](effective_inner_ranks.md) imply
\[
 a_i/b_i\le1.001\quad(1\le i\le n),\qquad
 a_i/b_i>0.978\quad(1\le i\le J).
\]
For completeness the upper Eulerian pole error at any \(2\le i\le n\) is at most
\[
 \frac{\log^2 n}{12}\exp\!\left(-\frac{2\pi^2(n-1)}
                                         {\log^2 n+4\pi^2}\right)<0.001 .
\]
Keep two powers of the pole ratio for summation and use \(\log(1+v)\ge v/(1+v)\) on the others. For \(n\ge128\) we have \(\log^2 n\le n^{2/3}\) and \(\log^2 n+4\pi^2\le2.6 n^{2/3}\); the resulting upper bound \(n^{2/3}e^{-7.5n^{1/3}}\) decreases there. The binning correction at \(i\le J\le0.53\sqrt n\) is at most
\[
 1.001\,i(n+1)e^{-(n+1)/(2i)}
        <0.54 n^{3/2}e^{-0.94\sqrt n}<0.020 ,
\]
using the derivative bound for \(\log g\) in the coefficient note. The last quantity decreases for \(n\ge128\).

At the radius \(s_i=\sqrt{b_{i-1}/b_{i+1}}\), \(2\le i\le J\), the neighboring reference terms have ratio to the central one equal to \([g(i-1)g(i+1)/g(i)^2]^{(n+1)/2}<0.325\). To check the strict bound, for \(i\ge32\) and \(i-1\le v\le i+1\),
\[
 -(\log g)''(v)
 =\frac1{(v-1)^2}-\frac{1/\log v+1/\log^2 v}{v^2}
 \ge\frac{0.62}{(i+1)^2}.
\]
Also \(n+1>5.24(i-1)^2\) from \(i\le J\). Integration against the standard triangular kernel gives log-curvature exceeding \(0.62\cdot5.24(31/33)^2>2.25\). For \(2\le i\le31\) the [rational checker](check_effective_inner_ranks.py) takes the smallest \(n\ge160\) with \(100(n+1)^2>23^2(i-1)^2 n\); later degrees only improve the bound. Its rational upper enclosure for \(q=g(i-1)g(i+1)/g(i)^2\) gives \((n+1)(1-q)>2.25\). Hence in both cases the desired square-root ratio is below \(e^{-2.25/2}<0.325\).

Reference log-concavity makes each further outward ratio no larger. The total of both genuine tails divided by \(b_i s_i^i\) is thus below \(2(1.001)(0.325)/(1-0.325)<0.978\), smaller than the genuine central term. Rouché gives exactly \(i\) zeros including zero in the disk of radius \(s_i\). From the first count and the simple zero at zero, then each successive count, conjugation gives the first \(J-1\) nonzero roots as simple real negatives.

The innermost phase disk had exactly \(h_0\le J\) zeros including zero, so all of them are simple and real. Each consecutive pair of integral-phase circles isolates one further zero with multiplicity, necessarily simple and real by conjugation. The last circle exceeds radius one. Finally the checker isolates every root of the integer rows through 160 exactly, and the four initial rows are given in the central proof. This completes the all-degree disk theorem.
