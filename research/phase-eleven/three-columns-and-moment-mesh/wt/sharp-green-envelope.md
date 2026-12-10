# The sharp gain-to-loss envelope for a Green slit

Use the Green kernel in the [one-slit WT repair criterion](../../../phase-ten/wt/half-plane-cut-radii.md), with left half-plane bounded by \(s\), source hull \([A,C]\), evaluation point \(-e<A\), potential \(G\) and gain \(g=G(-e)\). Put \(M=\max_{[A,C]}G\). In the criterion \(M\) equals the maximum over the support, because \(G\) is convex on every gap in the support.

**Theorem.** For each fixed slit geometry the sharp bound on \(g/M\) over nonzero positive bounded source densities is
\[
 \omega(k,z)=\frac{\displaystyle\int_0^z\frac{dt}{\sqrt{(1-t^2)(1-k^2t^2)}}}
                   {\displaystyle\int_0^1\frac{dt}{\sqrt{(1-t^2)(1-k^2t^2)}}},
 \qquad k=\frac{s-C}{s-A},\quad z=\frac{s-A}{s+e}.                    \tag{1}
\]
In particular the log-amplitude loss obeys \(L\ge g(\omega^{-1}-1)\). The sharpness is for the ratio. The density cap and an independent lower bound on the gain can further constrain simultaneous attainment of the WT budgets. [Legendre elliptic integrals](https://dlmf.nist.gov/19.2.ii)

**Corollary.** All parameters satisfying (1) and (7) in the [one-slit Green and Gaussian criterion](../../../phase-ten/wt/half-plane-cut-radii.md#the-interval-of-radii-and-a-limit-on-universal-sampling) have radius ratio \(B>1.957\). This is a lower bound for that construction. The certified construction reaches \(B=1.96355\) and the unrestricted WT exponent remains open. [Existing upper radius](../../endpoint-comparison/wt/step-density-repair-radius.md)

## The extremizing charge in the half-plane

Reflect the coordinates about \(s\), so the half-plane is \(\operatorname{Re}w>0\) and the slit is \([a,b]=[s-C,s-A]\). Its Green kernel is \(\log|(w+x)/(w-x)|\) at source \(x\). The measure
\[
 d\sigma(x)=\frac{b\,dx}{\pi K(a/b)\sqrt{(x^2-a^2)(b^2-x^2)}},\qquad
 K(k)=\int_0^1\frac{dt}{\sqrt{(1-t^2)(1-k^2t^2)}},
\]
has constant potential one on the slit. To see this, for an unnormalized density \(c/\sqrt{(x^2-a^2)(b^2-x^2)}\), the derivative of the complex logarithmic potential is
\[
 -c\int_{a^2}^{b^2}\frac{du}{(w^2-u)\sqrt{(u-a^2)(b^2-u)}}
 =-\frac{\pi c}{\sqrt{(w^2-a^2)(w^2-b^2)}} .
\]
The last identity follows by the cosine substitution, first for real \(w>b\), then by analytic continuation to the slit domain. Its boundary derivative on the interior of the slit is purely imaginary, giving constant real potential there. The endpoint densities are integrable against the logarithmic kernel and the potential extends continuously to the endpoints. For example, the singular contribution from an interval of width \(\epsilon\) has uniform bound \(O(\sqrt\epsilon(1+|\log\epsilon|))\). Integrating the displayed derivative from real infinity and substituting \(t=b/w\) gives the normalized potential one at \(b\), and (1) at \(w=s+e\).

Both the source potential and that of \(\sigma\) vanish on the imaginary boundary and at infinity. By the maximum principle on the slit domain, \(G/M\) is bounded above by the potential of \(\sigma\). This proves the bound. Truncate the density of \(\sigma\) at successive finite levels. The resulting potentials are at most one on the slit by positivity of the Green kernel, and their values at the evaluation point increase to (1). Their ratios therefore approach (1). Scaling individual truncations to fit any fixed positive density cap preserves the ratio.

## A two-variable necessary condition for small radii

Suppose \(B\le B_0=1.957\), and put \(q_0=2-B_0=0.043\). The switching and left-truncation budgets give \(\tau/\rho>q_0\) and \(e>q_0\). The physical budget at \(A\) implies
\[
                     (A-1)(X-A)>q_0(A+q_0).                          \tag{3}
\]
Indeed in the kernel comparison of \(G(A)\) with \(G(-e)\), the arguments of \(2\operatorname{atanh}\) are \((s-v)/(s-A)\) and \((s-v)/(s+e)\) at each source \(v\). Since \(\operatorname{atanh}(x)/x\) is strictly increasing, \(G(A)-g>g(A+e)/(s-A)\). Apply the physical budget and increase \(s\) up to \(X\) in the resulting necessary inequality.

We may also increase \(s\) to \(X\) in the harmonic measure (1). Enlarging the half-plane with the same slit increases that harmonic measure by the maximum principle. Then decrease \(e\) to \(q_0\), which increases the numerator in (1). In these relaxed coordinates use \(U=X-A\), \(k=(X-C)/U\), \(z=U/(X+q_0)\). The horizontal budget \(\tau+L<b_{\rm cut}(X-u_1)\) with \(u_1>C\), and the lower bound for \(L\), imply the first of the following necessary conditions:
\[
 q_0<0.275381\,kU\omega(k,z),\qquad
 q_0<\left(q_0+X-1-\max\{0,1-(B_0-X)/0.437438\}^{2}\right)\omega(k,z). \tag{4}
\]
Here \(b_{\rm cut}/\rho<0.275381\) follows by bounding the second upper branch height by \(2.664069\), the first by \(\rho>2.0888430\). The Gaussian slope condition gives \(B-H>2\rho/(\rho+y)>0.437438\). The comparison at \(X\) then gives \(L/\rho<X-1-[(X-H)/(B-H)]^2\), and replacing the squared term by the smaller one in (4) proves the second condition. The stated branch enclosures follow by bracketing \(y\) in \((7.46148928,7.46148930)\), bounding \(y_2<13.87905610\) on the next positive sine lobe and applying the increasing height equation \(e^{2\rho}-(1+\rho)^2=y^2\). The [first-slit branch equations](../../row-cones-and-runner-thresholds/wt/longer-slit-repair.md#enclosing-the-first-two-branch-heights) and the checker give all directed comparisons.

## Excluding the continuum in (4)

It suffices to take \(X\in[1,B_0]\), \(k\in[0,1]\). Equation (3) bounds \(A\) below by the smaller quadratic root
\[
 A_0(X)=1+\frac{2q_0(1+q_0)}{X-1-q_0+\sqrt{(X-1-q_0)^2-4q_0(1+q_0)}} .
\]
An absent pair of positive roots precludes admissibility. On its domain \(A_0\) decreases, so the upper bounds \(X-A_0(X)\) for \(U\) and \((X-A_0(X))/(X+q_0)\) for \(z\) both increase. For fixed \(z\), \(\omega(k,z)\) decreases in \(k\): the ratio of the two integrands at a larger and a smaller modulus increases in \(t\), so the normalized distribution at the larger modulus has smaller cumulative probability up to \(z\). For a rectangle in \((X,k)\), use the right \(X\) endpoint and left \(k\) endpoint to bound \(\omega\), and the right \(k\) endpoint to bound the remaining factor \(k\) in (4). The Gaussian expression is bounded above by inserting the right \(X\) endpoint in the linear part and the left one in the subtracted square.

The checker bounds the denominator in (1) below by its positive series through degree 64 in \(k^2\). For the numerator use the first 15 integrated terms of the product of the binomial series, with the remaining coefficients before integration at most one by the binomial convolution at \(k=1\). Thus the numerator tail is at most \(z^{31}/[31(1-z^2)]\). At directed precision 128 bits, every rectangle is either excluded by the physical or Gaussian condition alone, excluded by a strict inequality against one of the two right sides in (4), or split into two smaller rectangles. The completed replay excludes the entire parameter rectangle. [Complete-integral series](https://dlmf.nist.gov/19.5.E1) · [Checker](check_green_radius_barrier.py) · [Directed replay](../verification/wt-green-barrier.log)
