# Nonreal roots in the set-partition polynomial at logarithmic block thresholds

For every sufficiently large integer \(n\), let \(r>0\) be the solution of \(r e^r=n\), and take
\[
                          j=\lfloor 351r/100\rfloor .
\]
The polynomial \(P_{n,j}(t)=\sum_{\pi}t^{\#\{B\in\pi:\,|B|\ge j\}}\), where the sum is over ordinary set partitions of \([n]\), has a nonreal conjugate pair. The same holds with \(151/100\) in place of \(351/100\). This gives counterexamples to [Alexandersson's real-rootedness and interlacing conjectures](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials).

Let \(B(z)=\sum_{a\ge j} z^a/a!\). Marking the large blocks in the exponential formula gives \(P_{n,j}(t)/n!=[z^n]\exp(e^z-1+(t-1)B(z))\). If \(P_{n,j}\) had only real roots, all would be strictly negative, because its coefficients are nonnegative and its constant term is positive. For every \(x>0\) its modulus at \(x e^{i\omega}\) would then decrease as \(0\le\omega\le\pi\): each root \(-s\), \(s>0\), supplies a factor with squared modulus \(s^2+x^2+2sx\cos\omega\). We exhibit two angles in the opposite order.

## Five competing points in the coefficient integral

Put \(c=351/100,\ \mu=e^r,\ Q=\mu/r\), and \(x=40Q/B(r)>0\). Parametrize the coefficient circle by \(z=r e^{v/r}\) with \(\Re v=0,\ |\Im v|\le\pi r\), and let \(t=x e^{i\omega}\). After extracting the positive factor \(e^{\mu-1}r^{-n}/(2\pi r)\), the integral for \(P_{n,j}(t)/n!\) becomes \(\int e^{S_\omega(v)}\,dv/i\), with
\[
 S_\omega(v)=\exp(r e^{v/r})-\mu-\mu v+
           (40Q e^{i\omega}-B(r))\,\frac{B(r e^{v/r})}{B(r)} .
\]
Here \(n/r=\mu\) holds exactly. On every fixed complex disk,
\[
 S_\omega(v)=\mu(e^v-v-1)+Q\left[\frac{v^2e^v}{2}
                    +40e^{i\omega}e^{cv}\right]+o(Q),              \tag{1}
\]
including after any fixed number of derivatives on smaller disks. Indeed \(\exp(r e^{v/r})=\mu e^v(1+v^2/(2r)+O(r^{-2}))\) there. Write \(B(z)=z^jH(z)/j!\), \(H(z)=\sum_{\ell\ge0}j!z^\ell/(j+\ell)!\). The coefficients of \(H(r)\) termwise converge to \(c^{-\ell}\) and are bounded by \((r/(j+1))^\ell\). The same summable geometric majorant, with ratio slightly increased, works for \(v\) in any fixed disk and proves \(H(r e^{v/r})/H(r)\to1\) uniformly. Hence \(B(r e^{v/r})/B(r)\to e^{cv}\). In addition \(B(r)\le(er/j)^j/(1-r/(j+1))=o(Q)\) for every fixed \(c>1\), since \(c(1-\log c)<1\). Holomorphic convergence or Cauchy's inequalities give differentiated forms of (1). These facts allow either \(c=351/100\) or \(c=151/100\): (2) below is unchanged when their integer difference is removed.

On \(v=i y\), the real part of the leading term in (1) is \(-\mu(1-\cos y)\). At its peaks \(y_h=2\pi h\) the next-order real heights, in units of \(Q\), are
\[
               L_h(\omega)=-2\pi^2 h^2+
                               40\cos(\omega+2\pi c h).             \tag{2}
\]
Only \(h=0,\pm1,\pm2\) can contribute on the exponential scale of the maxima below. Indeed for \(5\pi\le |y|\le \pi r\), putting \(\theta=y/r\), the Bell loss is at least
\[
 \mu\{1-\exp[-r(1-\cos\theta)]\}
 \ \ge\ \mu\{1-\exp[-r(1-\cos(5\pi/r))]\}
          = (25\pi^2/2+o(1))Q .
\]
The marked term has modulus at most \(40Q+B(r)\) on this original circle by positivity of \(B\); the linear term \(-\mu v\) is imaginary. Thus the entire remote integral has modulus at most \(2\pi r\,e^{-80Q}\) for large \(n\). For \(|y|\le5\pi\) at distance at least \(r^{-1/3}\) from all \(2\pi h\), the leading loss \(\gg\mu r^{-2/3}\) dominates \(Q\). In each remaining window the leading real contribution is nonpositive, and the subleading term is \(Q[L_h(\omega)+o(1)]\) uniformly by (1). This bounds the modulus on the original circle from above at the largest of these heights.

At either angle used below the winning \(h\) is unique with fixed positive gap. Its local integral really has exponential size \(\exp[Q(L_h(\omega)+o(1))]\). Write \(v_h=2\pi i h\). By (1) there is an exact stationary point \(v^{*}=v_h+O(1/r)\), with \(S_\omega''(v^{*})=\mu(1+O(1/r))\), possibly complex. For example \(S'/\mu=e^v-1+O(1/r)\) on a fixed disk, and Rouché gives the local zero on a disk of radius \(C/r\) with sufficiently large fixed \(C\). At that zero \(S_\omega(v^{*})=S_\omega(v_h)+O(\mu/r^2)\), since \(S_\omega'(v_h)=O(\mu/r)\) and \(S_\omega''=O(\mu)\). In a sufficiently small fixed neighborhood \(|y-y_h|\le\delta\) shift the vertical to \(\Re v^{*}\), joining the original endpoints horizontally. Both connectors have \(\Re S_\omega\le-c_\delta\mu\) by (1) and \(\Re v^{*}=O(1/r)\). On the new segment the real part decreases from the stationary maximum by \(\gg\mu |v-v^{*}|^2\), since \(\Re S_\omega''\ge\mu/2\) there. The third derivatives are \(O(\mu)\). On scaling the vertical difference by \(\sqrt{\mu}\), Gaussian integration gives the local integral
\[
           e^{S_\omega(v^{*})}\sqrt{2\pi/S_\omega''(v^{*})}
                                         \,(1+o(1))
\]
with the principal square root. All remaining windows are exponentially smaller by (2), and the factors \(r,\sqrt\mu\) cost \(\exp(o(Q))\). Thus for the normalized coefficient integral at either of these angles the limit of its log modulus divided by \(Q\) is exactly the largest height.

## The two angles

At \(\omega_1=\pi/2\) the unique maximum is \(L_0=0\). For \(|h|=1\) one has \(L_h\le 40\sin(\pi/50)-2\pi^2<0\). For \(|h|\ge2\), \(L_h\le40-8\pi^2<0\). At \(\omega_2=3\pi/4\) the unique maximum occurs at \(h=1\) and is
\[
 L_1=40\cos(\pi/4-\pi/50)-2\pi^2>40/\sqrt2-2\pi^2>8 .
\]
The height at \(h=-1\) is strictly smaller because it uses \(\cos(\pi/4+\pi/50)\). The height at zero is negative, as are all heights with \(|h|\ge2\). Restoring the common positive normalization therefore gives
\[
 \lim_{n\to\infty}\frac1Q
       \log\frac{|P_{n,j}(x e^{3\pi i/4})|}{|P_{n,j}(ix)|}
                =40\cos(\pi/4-\pi/50)-2\pi^2>8 .
\]
For every sufficiently large \(n\) this contradicts the monotonicity forced by negative real roots. The coefficients are real, so a nonreal conjugate pair exists.

All limits also hold uniformly for \(\omega\) in sufficiently small fixed closed neighborhoods of the two displayed angles. Indeed the strict finite height gaps persist by continuity, every complex Taylor bound above is uniform in \(\omega\), and the local Gaussian estimates use a common lower bound on \(\Re S''/\mu\). In particular, for some fixed \(\epsilon>0\), uniformly for \(|s|\le\epsilon\), the log modulus at \(\omega_2+s\) exceeds that at \(\omega_1+s\) by at least \(7Q\) for sufficiently large \(n\).
