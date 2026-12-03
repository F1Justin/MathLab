# How balancing the two degrees orders the Gegenbauer covariance

Fix \(k\ge2,\ \lambda\ge1,\ 1\le j\le\lfloor k/2\rfloor,\ d=k-j\). In the [convex representation of the covariance](true-second-wave.md), the probability vector \(w_j(q)\) on \(0\le q<j\) moves to the right in monotone likelihood-ratio order as \(j\) increases. Equivalently, for every \(q<q'\),
\[
              w_{j+1}(q')w_j(q)\ \ge\ w_{j+1}(q)w_j(q').
\]
An old missing probability is assigned zero. In terms of the degrees \(k-2q-2\) of the raised polynomials this is movement to the left as the two original degrees become more equal. This is an exact finite-degree assertion.

Write \(p_j(q)=\Pr(L=k-2q)\) for the original product distribution. For fixed \(k,q\), its dependence on \(j,d\) is proportional to
\[
 {j!d!(\lambda)_{j-q}(\lambda)_{d-q}\over
      (2\lambda)_j(2\lambda)_d(j-q)!(d-q)!}.
\]
This is the normalized coefficient of the classical [Gegenbauer linearization formula](https://dlmf.nist.gov/18.18.E22). Consequently the consecutive ratio \(p_{j+1}(q)/p_j(q)\), up to a positive factor independent of \(q\), is
\[
     {z+a\over z}\,{y\over y+a},
   \qquad a=\lambda-1,\quad z=j+1-q,\quad y=d-q\ge z.
\]
On the old support its logarithmic derivative in \(q\) equals \(a/[z(z+a)]-a/[y(y+a)]\ge0\). The newly admitted index is at the right. This proves the same likelihood-ratio order for \(p_j\). For \(0<\lambda<1\) these adjacent determinants of the original \(p\) are strictly negative on its common support if \(y>z\) and two old sites occur, for instance \(j=1,\ k=5\). Thus the stated parameter condition is sharp for the underlying product probability order. The [higher-minor classification](gegenbauer-consecutive-minors.md) determines when the product kernel has nonnegative minors through any prescribed order and gives a negative fourth minor of the Schubert raised kernel.

Taking upper tails preserves the order. In detail, for two ordered rows \(p,p'\), expand the determinant of \(\sum_{m>q'}p_m,\sum_{m>q}p_m\) and their primed versions. Terms with both indices \(>q'\) cancel. The remaining sum consists of \(p'_\ell p_i-p'_i p_\ell\ge0\) for \(q<i\le q'<\ell\). Finally \(w_j(q)\) is the upper tail \(\sum_{m>q}p_j(m)\) times the positive factor \(2(k-2q+\lambda-1)/(jd)\). The factor separates into a row and a column factor, proving the assertion.

It follows that any vector \(b(q)\) whose nonzero signs change at most once, from negative to positive as \(q\) increases, has expectations \(\sum_q w_j(q)b(q)\) which can change sign in that direction only, again ignoring zeros. It suffices to start from a strictly positive expectation. Its row contains a positive site, so all newly admitted rightmost sites are nonnegative. If the old row also contains a negative site, choose a positive threshold between the likelihood ratios at the last negative and first positive sites. Multiplication by the actual likelihood ratios then gives an expectation at least the threshold times the old one, before adding the new nonnegative sites. If the old row has no negative site, the strictly positive old site still has positive new weight. Thus a strictly negative last expectation forces all previous expectations to be nonpositive.

## A single sign change across first cuts

On a Schubert node \(r=\cos\theta\), or at any \(0<\theta<\pi/2\), suppose
\[
                         (k+1/2)\theta\le 5.1+\pi .
\]
Then \(A_j A_{k-j}-A_k\), as \(j\) increases from one to \(\lfloor k/2\rfloor\), changes sign at most once, from negative to positive after zero entries are omitted. For each \(m\le k-2\), let \(B_m\) be the normalized \((2,2)\) Jacobi polynomial. Its first positive angular zero (when present) has scaled position \((m+5/2)\theta_1>5.1\), by the [raised Bessel positivity proof](true-second-wave.md). Consecutive angular zeros are farther apart than \(\pi/(m+5/2)\). Indeed \(v=(\sin\theta)^{5/2} B_m(\cos\theta)\) solves
\[
 v''+\left[(m+5/2)^2-15/(4\sin^2\theta)\right]v=0.
\]
Multiplication by \(v\) and integration between zeros, followed by the Dirichlet Poincaré inequality, proves the strict gap. No such \(B_m\) has a second zero before \(\theta\). Interlacing in \(m\) makes its first zero decrease in angle. Thus \(B_{k-2q-2}(r)\) can change sign only from negative to positive as \(q\) increases. Apply the likelihood-ratio result to the exact covariance mixture at \(\lambda=3/2\).

More precisely the same single-change conclusion holds whenever \((k+1/2)\theta\le j_{2,2}\), the second positive zero of \(J_2\), or whenever the second angular zero of the actual \(B_{k-2}\) (if present) exceeds \(\theta\). For the latter version the second zeros in degree are ordered by interlacing. For the uniform Bessel version, scale the angular eigenvalue problem on \((0,\theta)\) to \((0,1)\); its potential is \(15\theta^2/(4\sin^2(\theta v))>15/(4v^2)\). By Dirichlet min-max its second eigenvalue is larger than \(j_{2,2}^2\), the second eigenvalue for the smaller Bessel potential with regularity at zero. At a second angular root of \(B_m\) that eigenvalue is \((m+5/2)^2\theta^2\) by Sturm oscillation. Thus \(B_m\) cannot have its second zero by \(\theta\) under the stated uniform bound. Both singular-end problems use the Friedrichs form, equivalently the regular solution behaving as \(v^{5/2}\).

In particular \(j_{2,2}>67/8\). The normalized \(a_{5/2}=8J_2/x^2\) is positive through \(5.1\) and negative at \(67/8\), by the rational Taylor upper sum through index 14 there. The regular Bessel solution \(\sqrt x J_2(x)\) has potential \(15/(4x^2)\), so its successive zero gaps exceed \(\pi\) by the same integral inequality. A third zero before \(67/8\) is impossible, and the negative endpoint lies strictly between its first and second zeros.

In particular, if \(A_{\lfloor k/2\rfloor}A_{\lceil k/2\rceil}<A_k\), then all \(A_j A_{k-j}\le A_k\) by this one-cut test and symmetry. Whenever the actual \(V_k\) is positive, every empty increment at this \(k\) is then strictly positive by the single-prefix theorem.

For a concrete interval entirely within the third half-wave, suppose \(7.5\le k\theta\le8.25,\ \theta\le1/4\), at an actual node of index at least four. The central-product test holds throughout. Put \(g=2J_1/x\). On \([3.75,4.625]\), \(|g|<0.14\) by its decrease through \(5.1\) and its endpoint values. On \([7.5,8.625]\), \(g>0.03\). For this last bound the two endpoints exceed \(0.03\) and there are no two zeros in an interval shorter than \(\pi\), by the same Poincaré argument applied to \(x^{3/2}g(x)\) with potential \(3/(4x^2)\). Since both endpoints are positive, the interval is positive. Then \((x^3g')'=-x^3g<0\), so its minimum occurs at an endpoint. Each claimed endpoint bound follows using the rational alternating series for \(g\): truncate after the term with index \(13\) for a lower bound and after \(14\) for an upper bound. The remaining terms decrease at all four endpoints.

For \(\theta\le1/4\), [separating the leading Bessel multiple](../verification/true-third-wave-certificate.md) gives \(1\le T<1.017\) and residual mass \(<0.0024\). At \(m=k\) the argument \((m+3/2)\theta\) is in \([7.5,8.625]\), so \(A_k>0.0276\). At either middle index the argument lies in \([3.75,4.625]\), giving \(|A_m|<0.145\). Their product is smaller than \(A_k\). Also \((k+1/2)\theta\le67/8<j_{2,2}\). Finally \(n\theta>12.7\) and the [telescoping reverse estimate](reverse-summed-perturbation.md) at \(k\theta\le8.25\) has \(\sigma/(1-\sigma)<0.13\), while \(\sin(k\theta)>0.91\). Hence \(V_k>0\). This proves the true empty increment sign for every \(1\le H<k\) on this interval using only the middle pair of degrees.

## Why the first marked covariance needs another argument

Write \(D_{i,1}=A_i-rA_{i-1}=-(i-1)u^2B_{i-2}/4\). Normalizing \(D_{k,1}-D_{j,1}A_d\) in the same way leads to
\[
 T_{j,d}={(k-1)B_{k-2}-(j-1)B_{j-2}A_d\over d},
 \qquad k=j+d,\quad T_{j,d}(1)=1 .
\]
For the allowed row pair \(j=4,\ k=6\), its **constant Gegenbauer coefficient is \(-9/140\)** in the original \(A_\ell\) basis. Thus even on physical integer rows the identical convex-expansion mechanism fails for this marked factor.

In detail, \(B_2=(1+14A_2)/15\) and \(B_4=(1+14A_2+55A_4)/70\), obtained directly from the normalized Gegenbauer recurrence. The constant coefficient of \(A_2^2\) is \(1/14\): by the spherical addition formula its zonal square has integral the reciprocal of the dimension \(14\) of degree-two spherical harmonics in \(\mathbb R^5\). Consequently \(T_{4,2}=(5B_4-3B_2 A_2)/2\) has constant coefficient \((5/70-3/15)/2=-9/140\). The same value follows by integrating its quartic with the normalized weight \(1-r^2\) on \([-1,1]\). A nonnegative expansion into the \(B_\ell\) of degrees at most four would in turn give nonnegative original constant coefficient, by the two displayed connections and \(B_0=1\). The full marked pair also includes its drift and its early reverse term; this obstruction concerns only the proposed expansion of its late forward factor.
