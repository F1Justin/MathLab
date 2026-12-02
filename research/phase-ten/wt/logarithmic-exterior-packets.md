# How many exterior intervals carry positive signed mass at a fast WT rate

Suppose the complete normalized windows of radius \(R\) have excess \(\Delta\le e^{-\gamma R+o(R)}\), \(\gamma>\rho/2\), as in the [hard-tail theorem](cost-forced-net-tails.md). There are \(c_1,c_2,\epsilon>0\) and \(\delta_0\in(0,1)\) such that for each fixed \(0<\delta<\delta_0\), at every sufficiently large radius on the sequence there are at least
\[
                          c_1\log(1/\delta)
\]
intervals inside \([ (\gamma/\rho+\epsilon)R,R]\), of lengths at most \(2\delta R\) and with gaps at least \(\delta R\), each containing an actual subinterval \(I\) with
\[
                      \int_I e^{\rho t}V(t)dt\ge e^{c_2 R}.             \tag{1}
\]
All packets are tested at the same physical tilt. The constants may depend on the given fast sequence, and the starting radius can depend on \(\delta\).

Take a subsequential locally uniform Laplace profile \(k(s)=\lim R^{-1}\log m(s)\), \(m(s)=\int e^{st}V(t)dt\). The [single-Laplace theorem](single-laplace-exponent.md) gives a fixed \(k_0>0\) with \(k(\rho)\ge k_0\) in all such limits. The profiles are 1-Lipschitz. On a fixed interval \(J_0\) of positive length about \(\rho\), all have \(k(s)>k_0/2\) and \(|s-\rho|<k_0/8\). Shrink \(J_0\) inside the interval of the [spectral curvature bound](tilted-spectral-gap.md), which gives, for small fixed \(h>0\),
\[
          k(s+h)-2k(s)+k(s-h)\ge c e^{-C/h}
\]
with the same constants on the sequence. The hard-tail theorem also gives \(u=k'(s)\ge(\gamma+k(s))/s\) at differentiability points on \(J_0\). Taking \(J_0\) smaller if needed, this is greater than \(\gamma/\rho+2\epsilon\) for fixed \(\epsilon>0\) uniformly over these profiles. The justification of this last bound is uniform: the contribution of the cut reference to the fixed smoothed exponential integral near \(u\) has rate at most \(|s-\rho|\), below every \(k(s)>k_0/2\), while its true uniform error has rate at most \(s u-\gamma\).

For differentiability points \(s<t\) separated by at least \(2h\) in a compact subinterval of \(J_0\), convexity at their midpoint \(v\) gives
\[
        k'(t)-k'(s)\ge
                  [k(v+h)-2k(v)+k(v-h)]/h\ge c e^{-C/h}/h .            \tag{2}
\]
Choose \(h=2C/\log(1/\delta)\). For small \(\delta\) the last quantity exceeds \(3\delta\). Since a convex function is differentiable almost everywhere, one can choose at least \(c_1\log(1/\delta)\) differentiability points in that subinterval with mutual gaps \(\ge2h\), for example on separate subintervals about a grid of mesh \(3h\). The corresponding \(u_i=k'(s_i)\) have mutual gaps larger than \(3\delta\). Form \(I_{i,R}=[(u_i-\delta)R,(u_i+\delta)R]\cap[-R,R]\), with \(\delta<\epsilon\). By [localization of the actual signed transform](cost-forced-net-tails.md), for every fixed \(i\) its signed mass at \(s_i\) is \((1+O(e^{-d_iR}))m(s_i)>0\).

To return all tests to \(\rho\), write \([A,B]=I_{i,R}\), \(h_i=s_i-\rho\), and \(d\mu=e^{\rho t}V(t)dt\). For \(h_i\ge0\),
\[
 \int_{[A,B]}e^{h_i t}d\mu=e^{h_iA}\mu([A,B])
                   +\int_A^B h_i e^{h_i z}\mu([z,B])dz .
\]
For \(h_i<0\), the analogous sum uses \(e^{h_iB}\mu([A,B])\) and \(\int_A^B(-h_i)e^{h_i z}\mu([A,z])dz\). In both cases these positive weights sum to at most \(e^{|h_i|R}\). Some sharp subinterval therefore has \(\rho\)-tilted signed mass at least \((1-O(e^{-d_iR}))e^{-|h_i|R}m(s_i)\), which exceeds \(e^{c_2R}\) with, for example, \(c_2=k_0/4\) at large radii on the subsequence. The number of selected \(i\)'s is fixed after \(\delta\) is fixed. If the assertion failed at infinitely many radii for that \(\delta\), extracting a profile from exactly those radii and applying this argument would be a contradiction. This proves (1).

## Consequences for a signed background and for the set of locations

If one removes intervals of width at most \(\delta R\) so that on every remaining interval the \(\rho\)-tilted signed integral has magnitude \(e^{o(R)}\), at least \(c_1\log(1/\delta)\) such removals are needed. Indeed each interval from (1) must meet a removed interval, and one removed interval cannot meet two indicated subintervals with gaps greater than \(\delta R\). In particular any fixed number of packets of width \(o(R)\) with this signed-primitive condition on the background precludes a rate above \(\rho/2\). The previously known [finite-packet obstruction](finite-exterior-packets.md) assumed small tilted **absolute** mass on the entire background. The half-height realizing family has bounded tilted absolute mass and satisfies both criteria.

There is a scale-independent description for each limiting profile. Push normalized Lebesgue measure on a compact subinterval of \(J_0\) forward by \(s\mapsto k'(s)\) on the differentiability points; call the probability measure \(\sigma\). By (2), any source interval of length \(d\) has a preimage of diameter \(O(1/\log(1/d))\) for small \(d\), using \(h=2C/\log(1/d)\). Its \(\sigma\)-mass obeys the same bound. Consequently the closure of the associated physical locations has positive Hausdorff measure for the gauge \(g(d)=1/\log(1/d)\) at sufficiently small \(d\): each interval cover projecting onto these locations has \(1\le C\sum g(d_i)\). This is a quantitative restriction on possible concentration sets; a power-law dimension lower bound would require stronger curvature information.
