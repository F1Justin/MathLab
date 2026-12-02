# The all-radius real law holds for every cutoff at least seven

For each integer \(j\ge7\) the typical zero law \(\nu_j\) has support precisely \(( -\infty,0]\), and the iterated nonreal fraction of physical Gamma rows is zero, with row size sent to infinity before shape. This lowers the [cutoff-nine threshold](cutoff-nine-global-real.md). It gives another proof for the original \(j=9\) target using a single polynomial of degree six.

Use the notation of the cutoff-nine proof. At fixed radius \(r\) the first negative angle \(t_*\) is strictly below \(\pi/j\) and the imaginary coordinate at that first crossing is below \(\pi\). The [exact modulus comparison](cutoff-nine-global-real.md) reduces the global assertion to \(4r\sin^2(t_*/2)<1\), together with strict argument increase up to that angle. The latter follows once the chord inequality holds: for \(t\le t_*<\pi/7\),
\[
  \sigma^2 t^2\le rt^2\le[t/(2\sin(t/2))]^2<1.03,\quad
        |\varphi(t)|>0.485>1/\sqrt7\ge\sigma/\mu .
\]
Thus \(\gamma'>0\) by the centered characteristic bound. We establish the chord inequality below.

If \(r\le1/4\) it already follows from the angle bound. Otherwise put \(t_0=2\arcsin(1/(2\sqrt r))\). When \(jt_0\ge\pi\), one has \(t_*<\pi/j\le t_0\). In the remaining case \(t_0<\pi/j\le\pi/7\) and the boundary point is
\[
  w=re^{it_0}=(y+i/2)^2,\qquad y=\sqrt{r-1/4},\quad s=y^2 .
\]
If \(y\ge\pi\), then the earlier angle with imaginary coordinate \(\pi\) has negative imaginary part for \(Y_j\), by the truncated-polynomial argument in the cutoff-nine proof. At equality the same strict comparison holds at \(t_0\). Hence \(t_*<t_0\). Suppose \(y<\pi\). Since \(t_0=2\arctan(1/(2y))<\pi/j\), we have \(s>\tfrac14\cot^2(\pi/14)>9/2\). For the last inequality use \(\tan(\pi/14)<7/30<1/\sqrt{18}\), from \(\tan x\le x/(1-x^2/2)\).

Write \(P_6(w)=\sum_{l=0}^6 w^l/l!\). Direct expansion gives the real polynomial
\[
 Q(s)=\frac{\Im P_6((y+i/2)^2)}{y}
     =\sum_{l=1}^6\frac1{l!}\sum_{p=0}^{l-1}
          \frac{(-1)^p}{2^{2p+1}}\binom{2l}{2p+1}s^{l-p-1}.
\]
For \(9/2\le s\le\pi^2\) we claim
\[
        Q(s)>e^{15s/16-1/4}(1-s/10)
                     \ge e^{s-1/4}\frac{\sin\sqrt{s}}{\sqrt{s}}.       \tag{1}
\]
For the second inequality use the Euler product for sine, bounding all factors after the first by their exponentials. This gives \(\sinc(\sqrt s)\le(1-s/\pi^2)e^{-s(1/6-1/\pi^2)}\le(1-s/10)e^{-s/16}\), using \(48/5<\pi^2<10\).

For the first inequality, the following small rational polynomial certificate proves that \(Q(s)e^{-15s/16}/(10-s)\) is increasing on \([9/2,\pi^2]\). With \(z=s-9/2\), set
\[
 D(z)=(10-s)Q'(s)+(1-15(10-s)/16)Q(s).
\]
If \(D(z)=\sum_{h=0}^6 d_hz^h\), its rational coefficients have
\[
  d_0>6,\quad d_1>-1,\quad d_2>-3,\quad d_3>-1/5,\quad
                         d_4,d_5,d_6>0 .
\]
Further direct rational evaluations give
\[
 D''(1)>0,\quad D'''(1)>0,\quad
                  D(5/3)>1/2,\qquad 0<D'(5/3)<3/4 .
\]
These comparisons involve only the displayed finite polynomial: putting \(q_h=[z^h]Q(9/2+z)\) and zero outside its degree gives \(d_h=(11/2)(h+1)q_{h+1}+(1-h-165/32)q_h+(15/16)q_{h-1}\). Consequently \(D>0\) on \([0,1]\) by its coefficient bounds. On \([1,\infty)\), its third derivative increases and its second derivative is positive. Its tangent at \(5/3\) is strictly positive already at one and has positive slope, so \(D>0\) on this interval too. This proves the asserted increase. At the initial point \(Q(9/2)>32\) by its polynomial, whereas \(e^{127/32}(11/20)<55(11/20)<32\), proving (1).

Equation (1) gives \(\Im Y_7(w)<0\) at the parabolic boundary. For \(j>7\) every additional subtracted Taylor term \(w^l/l!\), \(7\le l<j\), has positive imaginary part since \(lt_0<\pi\). Thus \(\Im Y_j(w)<0\). The unwrapped argument \(jt_0+\arg F_j(w)\) lies in \((0,2\pi)\), by the positive beta integral and \(0<y\le\pi\). It has crossed \(\pi\) strictly before \(t_0\). This proves the chord inequality in all cases. The strict angular maximum, its radial increase, the two-branch density, and the genuine finite-row sign-change transfer follow from the two earlier all-radius proofs.

## The unit-chord criterion has sharp threshold seven

At **each** \(2\le j\le6\) the same sufficient condition fails at the fixed rational radius \(r=809/100\). Put \(y=14/5\); the unit-chord point \(w=(y+i/2)^2\) has real part \(759/100\) and imaginary part \(14/5\). At this point \(\Im Y_j(w)>0\). Indeed \(\sin(14/5)>1/3\) by the alternating sine lower polynomial through degree eleven, and \(e^{759/100}>e^{15/2}>1800\) by its positive Taylor sum through degree eighteen. On the other hand
\[
          \sum_{l=1}^5 \frac{(809/100)^l}{l!}<600 .
\]
Thus the imaginary part of the exponential exceeds the sum of the moduli of all nonconstant subtracted terms.

Up to this angular point \(t_0=2\arctan(5/28)<0.36\), the centered estimate for the argument applies since \(rt^2\le[t/(2\sin(t/2))]^2<1.02\), while \(\sigma/\mu\le1/\sqrt r<0.36\). The argument is strictly increasing. At \(t_0\) its unwrapped value is \(jt_0+\arg F_j(w)\in(0,2\pi)\), and the positive imaginary part places it below \(\pi\). Consequently \(t_*>t_0\). This gives an actual failure of the unit-chord bound at all five smaller cutoffs. It leaves open the stronger modulus comparison \(H(t_*)>1-\sigma^2/r\) there.
