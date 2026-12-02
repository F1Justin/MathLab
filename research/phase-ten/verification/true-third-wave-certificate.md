# Signed slope bounds beyond the second half-wave

The [third-wave checker](../schubert/check_true_third_wave.py) uses the same integer scale, degree-shifted Bessel dilation, and raw masks as the [second-wave proof](true-second-wave-certificate.md). It uses three changes.

* For \(\theta\le3/8\) and Jacobi index \(i\ge4\), the angular bracket gives \(N=n\theta>\sqrt{(17\pi/4)^2-1.101}-9/16>12.7\). The [telescoping perturbation](../schubert/reverse-summed-perturbation.md) therefore gives
\[
 |u W_{k-1}-\sin t|\le{\sigma\over1-\sigma},
 \qquad \sigma={0.770\,t\over12.7(12.7-t)},\qquad t=k\theta.
\]
Indeed \(3\theta/(4u)\le(3/4)/(1-9/384)<0.770\). The same stretch upper bound is now \((1-t/12.7)^{-3/2}\).
* In the forward interpolation \(\widetilde A(s)=T\int g((s+3\theta/2)\sqrt v)\,d\mu(v)\), including the unit atom at \(v=1\), the derivative differs from \(g'(s+3\theta/2)\) by at most \((3/8)c\theta^2/(1-c\theta^2)\), \(c=9/32\). This follows by differentiating the compact mixture: the residual measure has nonnegative coefficients and total mass at most \(c\theta^2/(1-c\theta^2)\), and the extra factor \(\sqrt v\) is at most one. The bound \(\|g'\|_\infty\le3/8\) and the identity \(g'(x)=-x a_{5/2}(x)/4\) give a signed interval for the derivative on every subinterval. For \(s=j\theta\) and \(t=k\theta\), the scaled covariance is
\[
 {A_k-A_j A_{k-j}\over s}
  ={1\over s}\int_{t-s}^t\widetilde A'(v)\,dv+
       {1-A_j\over s}A_{k-j}.
\]
The coefficient of \(A_{k-j}\) in the last term belongs to \([0,(s+3\theta)/(4(1+r))]\). The code intersects both orders of this slope enclosure with the direct product interval and the short semicircle bound.
* For the originating cells \(0<s\le1/2\), divide the entire empty pair by \(s\). The first contribution is bounded below by \((1-(1/2+3\theta/2)^2/8)(1-(1/2)^2/6)\), by positive dilation and the first-quadrant comparison. The other term is the signed slope times \(uV_k\). A positive origin bound \(b\) for a given angular and frequency cell supplies integral density at least \(bv\) for integration abscissa \(v\) whenever its possible lattice endpoint is at most \(1/2\). Subsequent cumulative bounds are checked at every endpoint of the \(v\)-mesh.

The frequency mesh spans the enclosing interval \([804/128,1207/128]\), and all Bessel sites lie below \(1284/128\). The 22 Taylor terms still have a decreasing omitted tail throughout that interval. The accelerated one-dimensional range lookup stores the extrema on intervals of \(2^h\) sites: the two length-\(2^{\lfloor\log_2 m\rfloor}\) subintervals at the opposite ends cover all \(m\) discrete sites. The nearest-site derivative debit and directed integer products are unchanged.

## Keeping the positive leading Bessel multiple

For \(\lambda=3/2,5/2\) and \(0\le\theta\le3/8\) write \(z=\theta^2,\ c_\lambda=\lambda^2/[2(2\lambda+1)]\). The separate atom and remainder of the positive dilation obey
\[
  1+\lambda z/6\le T=(\theta/\sin\theta)^\lambda\le1+b_\lambda z,\qquad
  0\le T(\mu([0,1])-1)
     \le {c_\lambda z\over1-c_\lambda z}-{\lambda z\over6},
  \qquad b_{3/2}=0.27,\quad b_{5/2}=0.46.                 \tag{1}
\]
The upper estimate on the last quantity is increasing in \(z\). For the first lower bound use \((1+z/6)(1-z/6+z^2/120)\le1\) and the alternating sine series, followed by Bernoulli's inequality. For the upper bound, integrate the derivative of \((1-z/6)^{-\lambda}\) over \(0\le z\le9/64\); its supremum is at most \((\lambda/6)(128/125)^{\lambda+1}<b_\lambda\). Combine the \(m=0\) mass estimate with the lower bound on \(T\) for the last inequality.

Consequently high-frequency forward values can be enclosed as \(T a_\lambda(x)\) plus a remainder bounded by the last term of (1). The same enclosure holds for \(T g'(x)\) with the remainder multiplied by \(3/8\), because its integral includes an additional factor \(\sqrt v\le1\). Separating this coefficient prevents the \(T-1\) error from being charged against a unit-sized function when the Bessel value or its derivative is small.

## Integer first heights and actual node bands

The first [continuous-box pilot](../schubert/check_true_third_wave.py) extended the unconditional two-half-wave result through \(K\theta\le900/128\). Across its full requested range the first unproved lower bound occurs in the strip beginning at \(900/128\). Its worst marked boxes use \(s\) within \(16/128\) of \(t\) at \(\theta\ge44/128\), whereas actual distinct indices satisfy \(t-s\ge\theta\). Across the full test the lower endpoints in the three marked groups were \(-1052702,-926834,-1035897\) in units \(2^{-20}\); the integrated empty lower numerator was \(-146997280\) in units \(1/(128\cdot2^{20})\). These are failures of interval lower bounds. Genuine endpoint increments with the opposite sign are separately known [near \(k=n\)](../schubert/two-height-increments.md).

The [node and integer-row checker](../schubert/check_true_third_nodes.py) keeps the leading Bessel multiple of (1) in every forward and derivative estimate. With \(N=n\theta\), for the actual \(s=j\theta\) one also has
\[
   \max\left(1,\left({N+\theta\over N-s+2\theta}\right)^{3/2}\right)
          \le\gamma_j\le(1-s/N)^{-3/2}.
\]
For the lower bound multiply \(1+3/(2m)\ge[(m+2)/(m+1)]^{3/2}\) over \(m=n-j+1,\ldots,n-1\); the factor inequality follows by integration or by \(\sqrt{(m+2)/(m+1)}\le(m+1)/m\). The lower ratio decreases in \(N\) and \(\theta\) at \(s\ge\theta\) and increases in \(s\). If the lower site bound is less than the upper angular mesh size, use one. At node indices \(4,5,6,\ge7\), the angular bracket confines \(N\) to
\[
 [12.70,13.36],\quad[15.80,16.50],\quad[19.00,19.64],
       \quad[22.10,\infty)
\]
respectively: for \(b=(i+1/4)\pi\), \(\sqrt{b^2-1.101}-9/16<N\le b\). The code tries the whole range \(N\ge12.70\) first and only needs these bands for a strip whose common enclosure is insufficient.

There is a joint bound for the early and late reverse factors. Write \(e_j=uW_{j-1}-\sin s\), and \(E_k=\sigma/(1-\sigma)\) as in the telescoping estimate. In the free convolution the shared source at \(\ell\le j-2\) contains \(\sin((k-\ell-1)\theta)-\sin((j-\ell-1)\theta)\), of magnitude at most \(t-s\). Each new source \(j-1\le\ell\le k-2\) has sine of magnitude at most \(t-s\) as well (indices start at one). Multiplying by the source bound \(1+E_k\) and telescoping gives \(|e_k-e_j|\le(t-s)E_k\). Also \(\log(\gamma_k/\gamma_j)\le(3/2)\log[(n-j)/(n-k)]\le3(t-s)/(2(N-t))\), by integration, so \(\gamma_k-\gamma_j\le3\gamma_k(t-s)/(2(N-t))\). Together they yield
\[
     |R_k-R_j|
       \le\gamma_k(t-s)(1+E_k)\left(1+{3\over2(N-t)}\right).
\]
Intersect the old range of \(R_j-A_{k-j}R_k\) with the symmetric interval of radius equal to this bound plus \(|R_k|(t-s)(t-s+3\theta)/(4(1+r))\).

At \(\theta\le1/8\) the piecewise integral need only extend up to \(H\theta\le t-\theta\). If a mesh cell crosses the actual endpoint, every point below that endpoint still has its right lattice site below \(t-\theta\), which justifies truncating the sample-site enclosure. A partial last quadrature interval uses its linear cumulative bound as before.

At \(\theta\ge1/8\), fix the integer \(k\ge26\); every smaller second height already has the complete [bounded-height theorem](../schubert/double-large-height.md). If \(t\in[c/128,d/128]\), then \(\theta=t/k\) and \(s=jt/k\). Outward integer divisions give enclosing sites for every \(j=1,\ldots,k-1\). The \(\theta\)-enclosure uses even grid endpoints so that the half-degree shifts are exact. Sum the empty lower bounds in the physical row order and check every prefix; the strictly positive lower value is multiplied by the lower \(\theta\)-endpoint for the recorded integral units. Use the true first allowed row for each original marked mask. No quadrature debit is needed in these finite first-height sums.


The [Kanako execution](true-third-nodes.log) reached its final frequency \(1207/128>3\pi\) with 4,204 tasks and zero spectral-band refinements. It returned lower numerators \(629486,127667,217212,185572\) for the short-row slope and three raw marked groups over \(2^{20}\), and \(1509440\) for the positive empty prefix over \(128\cdot2^{20}\). Peak memory was 70,537,216 bytes. Thus the broad comparison \(N\ge12.70\), the finite admissible first rows for the larger angles, and the new Bessel and reverse-factor estimates suffice throughout. This proves the [three-half-wave theorem](../schubert/true-third-wave.md). The [original continuous-box output](true-third-wave-obstruction.log) is retained as a comparison of sufficient enclosures.
