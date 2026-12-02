# The typical Gamma zero law is completely real at every cutoff

For every integer \(j\ge2\), let \(N_{n,j,\kappa}\) count the nonreal zeros, with multiplicity, of the Gamma row with positive shape \(\kappa\). Then
\[
        \lim_{\kappa\to\infty}\limsup_{n\to\infty}
             \frac{N_{n,j,\kappa}}{\lfloor n/j\rfloor}=0 .
\]
In the marking \(s=x/\kappa\), the iterated limiting distribution \(\nu_j\) has support **exactly** \((-\infty,0]\). With \(Y_j(w)=e^w-\sum_{k=0}^{j-1}w^k/k!\), let \(\theta_j(r)>0\) be the first angle at which \(Y_j(r e^{i\theta})\) is negative and \(v_j(r)=|Y_j(r e^{i\theta_j(r)})|\). Then \(v_j\) increases strictly from zero to infinity and \(\theta_j\) decreases strictly from \(\pi/j\) to zero, with
\[
                  \Pr_{\nu_j}\{|s|\le1/v_j(r)\}
                               =j\theta_j(r)/\pi .
\]
For \(j=9\) this describes the same family as the original row-18420 counterexample. For every fixed \(j\ge6\), each sufficiently large *finite* shape still gives a positive limiting nonreal fraction on a rarer scale. [Nonreal finite-shape layer](large-shape-complex-edge.md)

## Proof at every cutoff

At \(j\ge7\) the truncated-Poisson characteristic function satisfies a differential inequality on the entire circle. The degree-six polynomial on the unit-chord boundary puts the principal negative preimage before any possible return to its modulus. All other image directions have a unique angular maximum on the principal arc. [Uniform proof for \(j\ge7\)](cutoff-seven-parabolic-bound.md)

At \(j=3,4,5,6\) the two-point beta integral orders the moduli on an enlarged right-hand strip, and monotonicity of the real tilted mean excludes the remaining middle-radius competitors. The increasing relative variance of the tilted Poisson law bounds the outer radii. The exact positivity obligations in these deductions are discharged below. At \(j=2\), the real and imaginary parts of \(e^w-1-w=-a\) give a direct negative-ray inverse parametrization and strictly separate its nearest conjugate pair. [First strip and the left half-plane](first-angular-strip.md) · [Reduction at three through five](lower-cutoff-strip-reduction.md) · [Reduction at six](cutoff-six-strip-reduction.md) · [Explicit quadratic law](quadratic-typical-angle.md)

At every cutoff the negative-ray pair is simple, has a uniform gap to all other denominator zeros on each compact subinterval, and its upper angle decreases strictly with the inverse radius parameter. The jump of the logarithmic potential has mass \((j/\pi)|d\theta|\) there. Its endpoint variation already accounts for a full probability measure. For the physical rows, analytic continuation on a compact subinterval at sufficiently large finite shape retains the simple conjugate pair. Expansion at the two dominant singularities and alternating signs of the cosine phase give at least \(n|\theta_1-\theta_2|/\pi-o(n)\) distinct negative real zeros in the iterated limit. Exhausting the ray proves the real-root count stated above. At \(j=2\) every fixed shape even has all-real sufficiently large rows. [Uniform perturbation and sign counts](high-cutoff-typical-pareto.md) · [Radial argument and exact distribution](high-cutoff-global-real-law.md) · [Fixed-shape quadratic theorem](quadratic-bounded-shapes.md)

## The low-degree inequalities and their directed receipt

The cosine minorant for \(m=j-1\) is
\[
 P(b)=(2-b)^{2m}\int_0^1 (1-v^2u^2)^m T_{14}(A b u)\,du,\quad
 v=b/(2-b),\qquad \tfrac12\le b\le1 ,
\]
where \(T_{14}(y)=\sum_{k=0}^7(-1)^k y^{2k}/(2k)!\), and \(A\) is the stated width at that cutoff. A direct bound on the derivative of the **unscaled integral** is \(8m/3+A<19\). Indeed \(v'\le2\), \(0\le v\le1\), and \(|T_{14}|,|T_{14}'|<2\) on \(0\le y\le11/2\) by Taylor remainder at the first omitted even or odd power. Thus a midpoint lower enclosure minus 19 times its cell half-width bounds the integral on the whole cell. Since \((2-b)^{2m}\ge1\), this also gives a positive lower bound for \(P\).

The checker expands the product at dyadic midpoints as a 48-term sum at most. Each nonnegative magnitude is bounded outward before addition or subtraction. Every integer converted to binary64 is below \(2^{53}\). Widths, midpoints, and cell half-lengths have exact binary representations. For the real tilted mean the upper geometric Taylor tail and the remaining quotient are again rounded outwards. On each \(1/64\)-cell the lower left-end mean and the upper right endpoint of the radius term give a lower bound for the required square gap. The polynomial branch permits at most 511 midpoint visits per cutoff. The actual run finished with depths 7–8, all four lower bounds above \(1/512\), and positive middle-radius gaps at all four cutoffs. It used ordinary binary64 arithmetic with a two-second CPU cap and no high-precision arithmetic. [Verifier](check_low_cutoff_binary64.py) · [Raw hexadecimal lower endpoints](../verification/low-cutoff-binary64.log) · [Independent rounding and endpoint audit](../verification/low-cutoff-binary64-independent-review.md)

The [large-cutoff Pareto law and its subcritical transition](pareto-transition-layer.md) describe how this family of negative-axis distributions changes as the cutoff itself goes to infinity.

A second analytic argument proves the negative-axis comparison at every cutoff, and describes the inverse away from its cut. [Negative-mark comparison](negative-mark-comparison.md) · [Analytic inverse](inverse-truncated-exponential.md).
