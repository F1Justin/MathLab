# Every actual first half-wave for two long columns

Let \(r=\cos\theta>0\) be any zero of \(A_n\). For every \(1\le H\le K<n\) with
\[
                              K\theta\le\pi,                         \tag{1}
\]
every present mixed group of \(1^p,2^q,H,K\) has its strict outward sign there, for every choice of short columns and finite nonnegative weights in the node-sign decomposition. This holds in every rank, without a proportion condition on either height. At \(K\ge26\) and every node of index \(i\ge4\) from the right, the contribution of each admissible pair \(j<k\) is itself strictly positive in the empty mask and in each original nonempty mask. Condition (1) concerns the node being tested. A whole-board assertion also requires the signs at its other nodes.

The [all-rank bounded heights](double-large-height.md) handle \(K\le25\); the [Dyck proofs](dyck-interior-nodes.md) handle the first three actual nodes at every height. Heights below three may be absorbed into the short columns. For the rest, write \(u=\sin\theta,\ s=j\theta,\ t=k\theta\). Since \(K\ge26\), we have \(\theta\le\pi/26<1/8\) and \(r>1-1/128>63/64\). The [uniform comparison with the angular center](positive-bessel-dilations.md) gives
\[
 n\theta\ge\sqrt{(17\pi/4)^2-1.101}-3\theta/2>13.
\]

## The true reverse wave

Put \(V_k=A_{n-k}/A_{n-1}=\gamma_k W_{k-1}\), where \(\gamma_1=1,\ \gamma_{k+1}/\gamma_k=1+3/[2(n-k)]\). The [positive matching expansion](reverse-chebyshev-measure.md) gives \(W_{j-1}\ge U_{j-1}\) through \(j\theta\le\pi\). For any \(t=k\theta\le\pi\), variation of the free recurrence gives
\[
 \big|u W_{k-1}-\sin t\big|\le\epsilon_t/(1-\epsilon_t),\qquad
 \epsilon_t=\frac{3k}{4u(n-k)^2}
    \le\frac{0.754t}{(13-t)^2}.
\]
Indeed the perturbation is \(\delta_l W_{l-1}\) in the recurrence for \(W_{l+1}\), with \(\delta_l=3/[(2n-2l+1)(2n-2l+3)]\). In its free convolution \(|U_m|\le1/u\); taking the supremum through \(k-1\) costs at most \(\epsilon_t\) times the corresponding supremum of \(|uW_{l-1}|\). Also \(\theta/u\le(1-\theta^2/6)^{-1}\). The error is below \(0.026\) throughout and below \(0.013\) when \(t\le2\).

Summing \(1/(n-l)\) against its integral gives
\[
   \gamma_k\le(1-t/13)^{-3/2},\qquad
   \gamma_k/\gamma_j\le R(s):=
         \left(1+\frac{\pi-s}{13-\pi}\right)^{3/2}.
\]
In particular \(0\le uV_k<1.27\) on (1). To see this maximum explicitly let \(G(t)=(1-t/13)^{-3/2}\sin t\). At its unique interior maximum,
\(t-\pi/2=\arctan(3/(2(13-t)))\). The derivative of the tangent on the left exceeds that of \(3/(2(13-t))\) throughout \((\pi/2,\pi)\). Substituting \(t\le\pi\), then \(t<1.725\) in this critical equation gives \(t<1.705\), so \(G<1.24\). Up to \(t=2\) the extra error is below \(1.29(0.013)\). Beyond two \(G\le G(2)<1.29(0.91)\), and the error is below \(1.52(0.026)\). These bounds give the assertion.

## Empty pairs

The [positive Bessel dilation](positive-bessel-dilations.md) gives a lower bound on every forward entry through (1):
\[
                         A_j(r)\ge g(s+3\theta/2)>0.                 \tag{2}
\]
Indeed \(s+3\theta/2\le\pi+3/16<3.34\). On this interval \(g\) is positive and decreasing. The alternating series gives \(-4g'(x)/x\ge1-x^2/12>0\), and
\[
            g(x)\ge1-x^2/8+x^4/192-x^6/9216>0.
\]
All dilates of \(g\) in (1) of that proof are therefore positive, with unit mass at the largest scale. The outside factor \((\theta/u)^{3/2}\) is at least one.

The true empty pair has numerator \(A_jV_j+(A_k-A_j A_{k-j})V_k\) before division by \(r>0\). The semicircle covariance [two estimates](angular-two-cut.md) give
\[
             |A_k-A_j A_{k-j}|\le\min(ju/2,\ j(k-j)u^2/4).
\]
For the second, difference both powers in the independent-copy covariance formula, using variance \(1/4\). At \(s\le1\), (2) gives \(A_j\sin s\ge [1-(19/16)^2/8](5/6)s>0.68s\). The possible loss after multiplication by \(u\) is at most \(1.27ju/2\le0.635s\). Since \(uV_j\ge\gamma_j\sin s\), this proves strict positivity.

For \(s\ge1\), use the second covariance estimate. Since \(\sin t\le\pi-t\),
\[
 (t-s)(\sin t+0.026)\le(\pi-s)^2/4+0.026(\pi-s).
\]
At \(1\le s\le\pi/2\), \(\sin s\ge2s/\pi\), so it suffices to bound \(A_j\) below by
\[
             \frac{\pi}{8} R(s)[(\pi-s)^2/4+0.026(\pi-s)].
\]
On \(1\le s\le5/4\) this is below \(0.64\) and (2) exceeds \(0.73\). On \(5/4\le s\le\pi/2\) it is below \(0.50\) and (2) exceeds \(0.60\). The upper expression is decreasing; the lower bounds here use \(g(x)\ge1-x^2/8\).

At \(\pi/2\le s\le\pi\) use \(\sin s\ge2(\pi-s)/\pi\). Since \(j<k\), \(s<\pi\), so the sufficient lower target for \(A_j\) becomes \(B(s)=\pi s R(s)(\pi-s+0.104)/32\). The following rational bounds keep positive gaps.

| interval for \(s\) | \(g(s+3\theta/2)\) exceeds | \(B(s)\) below |
| --- | ---: | ---: |
| \(\pi/2\) to \(2.3\) | \(0.39\) | \(0.33\) |
| \(2.3\) to \(2.6\) | \(0.28\) | \(0.25\) |
| \(2.6\) to \(2.8\) | \(0.21\) | \(0.19\) |
| \(2.8\) to \(3\) | \(0.15\) | \(0.14\) |
| \(3\) to \(\pi\) | \(0.10\) | \(0.08\) |

For the left column use the cubic in \(x^2\) of (2) at the right endpoint plus \(3/16\); it decreases through \(x=3.34\). For the first upper bound maximize the quadratic by \((\pi+0.104)^2/4\) and use \(R(\pi/2)<1.25\). On all other intervals both its factors decrease, so use the left endpoint. All endpoint bounds follow with \(3.141<\pi<22/7\), squaring the positive expressions for \(R\). This proves the claimed strict sign throughout the empty half-wave.

## Original marked pairs

In this half-wave the [raw mask signs](free-scaled-polynomials.md) give \(D_{j,1},D_{j,2},D_{j,12}\le0\) at every admissible index, and all \(A_{k-j}>0\). Thus the triple term \(-F_j A_{k-j}V_k/r\) contributes nonnegatively. For the two singles we have
\[
        |D_{j,1}|/u <(3/8)(\theta/u)^{3/2}<0.377 .
\]
Indeed the [differentiated finite comparison](free-outer-decorated-pairs.md) bounds its left side divided by \((\theta/u)^{3/2}\) by \([(3/8)(j+1/2)+2\theta]/(j+2)\), using \(\|g'\|_\infty\le3/8\). Here \(2\theta<1/4< (3/8)(3/2)\). The exact shifts \(D_{j,12}=D_{j,1}+u^2 A_{j-2}/4\), \(D_{j,2}=D_{j,12}+rD_{j-1,1}\) and the half-wave signs give \(|F_j|/(m_Su)<0.377\) for every original mask with \(m_S=1,2,1\).

Before division by \(r\), the normalized raw drift is at least \(r(1-5u^2/4)>(1-1/128)(1-5/256)>0.97\). Each pair of singles costs at most \(2(0.377)(1.27)<0.958\). Strict positivity follows for all three original masks, starting the \(\{1\}\) mask at \(j=2\) and the other two at \(j=3\). Summing their admissible pairs proves all grouped signs in the stated range.
