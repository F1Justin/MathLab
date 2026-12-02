# Outward integer enclosures for the second actual half-wave

This is the derivation of the [one-dimensional tables and finite sum test](../schubert/check_true_second_wave.py). Let \(s=j\theta,\ t=k\theta,\ 0<\theta\le1/4,\ n\theta>12.9,\ k<n\). The [analytic part](../schubert/true-second-wave.md) settles the empty increment through \(t=4.96\). The test covers the original normalized marked pairs for \(\pi\le t\le2\pi\) and the remaining empty prefix for \(317/64\le t\le2\pi\).

For \(\lambda=3/2,5/2\), write \(a_\lambda(x)\) for the cosine transform of the density proportional to \((1-v^2)^{\lambda-1}\) on \([-1,1]\). The [positive dilation formula](../schubert/positive-bessel-dilations.md) writes every normalized forward polynomial as \(T\int a_\lambda((m+\lambda)\theta\sqrt v)\,d\mu(v)\), \(T=(\theta/u)^\lambda\ge1\), where \(\mu=\delta_1+\nu\), \(\nu\ge0\). At \(m=0\), use \(a_\lambda(x)\ge1-x^2/[2(2\lambda+1)]\). This gives
\[
 T\mu([0,1])\le(1-c_\lambda\theta^2)^{-1},\qquad
 c_{3/2}=9/32,\quad c_{5/2}=25/48 .
\]
Since the unit atom already has coefficient at least one, replacing the normalized polynomial by \(a_\lambda((m+\lambda)\theta)\) costs at most \(c_\lambda\theta^2/(1-c_\lambda\theta^2)\). Each polynomial also has absolute value at most one. The derivative of the dilation expression in \(s=m\theta\) is bounded **above** by \(0.13/(1-9\theta^2/32)<0.133\) for \(\lambda=3/2\), by the [one-sided derivative bound](../schubert/free-outer-decorated-pairs.md). Its integral between two lattice sites is a bound on their exact forward difference. Differentiating this continuous extension only uses the compact positive measure and bounded Bessel derivative.

For the original masks use exactly
\[
 {D_{i,1}\over u}=-{(i-1)u\over4} B_{i-2},\qquad
 {D_{i,12}\over u}={D_{i,1}\over u}+{u\over4}A_{i-2},\qquad
 {D_{i,2}\over 2u}=\tfrac12\left({D_{i,12}\over u}+r{D_{i-1,1}\over u}\right).
\]
The first formula has the zero value at \(i=1\). An admitted first mask starts at \(i=2\), the other two at \(i=3\). Enclosures on additional sites in the test impose stronger numerical inequalities. For each admitted \(i\) every polynomial argument is nonnegative. At \(s=i\theta\) the arguments for the raised polynomial and the second shifted forward polynomial are \(s+\theta/2\) and \(s-\theta/2\). The reverse factors \(R_i=uV_i\) use the rotation remainder and stretch bound of the analytic proof. For \(s\le\pi\) positive matching also gives \(R_i\ge\sin s\).

For a marked pair write \(f_i=D_{i,S}/(m_S u)\), with \(m_S=1,2,1\). Its numerator divided by \(m_S\) is
\[
       r C_S/m_S+f_jR_j+(f_k-f_jA_{k-j})R_k.
\]
The code evaluates this grouping and the equivalent grouping with \(f_j(R_j-A_{k-j}R_k)\). One common drift lower bound is \(r(1-5\theta^2/4)\): the first drift is one, the second is \(\alpha(1-5u^2/4)\) with \(\alpha=2+3/(n-1)\), and the two-short drift is \(1-\alpha u^2/4\). Here \(n\ge3\) gives \(2\le\alpha\le 3.5\).

For the empty pair the scaled numerator is \(A_jR_j+(A_k-A_jA_{k-j})R_k\). Intersect its direct covariance interval with the [short covariance bound](../schubert/angular-two-cut.md) and
\[
 A_k-A_jA_{k-j}\le 0.133s+\max(0,A_{k-j})
                 {s(s+3\theta)\over4(1+r)} .
\]
The first term bounds \(A_k-A_{k-j}\) and the second uses \(1-A_j\le j(j+3)(1-r)/4\). Interchanging the two forward lengths gives another bound.

For \(0<s\le1/2,\ 4.9375\le t\le2\pi\), the scaled empty pair exceeds \(0.3s\). The dilation gives \(A_j\ge1-(1/2+3/8)^2/8>0.90\), and \(\sin s>0.95s\). At the complementary length \((k-j)u>(4.9375-0.5)(1-1/96)>4.39\), so \(|A_{k-j}|<2/(4.39)^{3/2}<0.22\) by the [Jacobi energy envelope](../schubert/free-frequency-cutoff.md). The covariance thus lies between \(-s/2\) and \(0.17s\). In the reverse bound at \(t\le2\pi\), \(\gamma_k<2.74,\ \eta/(1-\eta)<0.124\), giving \(-3.09<R_k<0.34\) since \(\sin t\le0\). The retained margin exceeds \(0.90(0.95)s-\max(3.09\cdot0.17,0.34/2)s>0.3s\). When the last table cell extends above \(2\pi\), this extra inequality is used only for the claimed true angles; every other bound extends directly to the enclosing cells.

The tables use integer scale \(2^{20}\), spatial sites \(z/128\), and eight angular subintervals of width \(1/32\). At each site the first 22 alternating terms enclose \(\sin\), \(a_{3/2}\), or \(a_{5/2}\) by outward integer division and the first omitted absolute term. The later terms decrease up to \(x=8\). For the two normalized Bessel functions their series are \(\sum_m p!(-x^2/4)^m/[m!(m+p)!]\) with \(p=1,2\). Between tabulated sites the distance to a nearest one is at most \(1/256\). The derivative bounds are one for sine and at most \(1/2\) for the two cosine transforms by the variance of their representing variables. Stretch upper bounds use the integer square root of the squared rational times \(2^{40}\), rounded upward. All other arithmetic uses enclosing integer endpoints.

For the empty sum, integrate the piecewise constant value of each actual lattice row on \(((j-1)\theta,j\theta]\). At a point \(v\) of integration the sample site lies between \(v\) and \(v+\theta\), and below \(t\). The checker encloses all these sample sites over each subinterval of the \(v\)-mesh. Its integral lower function is linear within each such subinterval. In initial cells with upper sample site at most \(1/2\) positivity follows from the \(0.3s\) estimate and a lower density \(0.3v\). Thereafter a strict cumulative lower bound at every mesh endpoint implies the same for every partial endpoint by linear interpolation. This proves the signs for every admissible first-height prefix.


The integer run inspected 808 angle-frequency strips. Its 122,816 marked cells returned lower numerators 284423, 343331 and 337372, in original mask order, over denominator 1048576. Its 62,264 empty integration cells returned a least retained positive prefix lower numerator 1482256 over denominator 134217728. The first tested empty strip has left endpoint \(634/128=317/64<4.96\): on the grid beginning at 402 in steps of four, 634 is the first site greater than or equal to the threshold 632. The final site \(805/128\) exceeds \(2\pi\). The analytic and finite ranges therefore overlap. The run completed on Kanako with a 16,486,400-byte peak. [Kanako command output](true-second-wave.log)
