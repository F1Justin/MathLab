# The next constant on the first-half critical boundary

Use \(r,b_n,\alpha_n,\delta_n\) from the [logarithmic boundary theorem](first-half-boundary.md). Suppose \(\alpha_n\to\alpha\in(0,1/2)\) and \(b_n\to b=\sqrt{\alpha(1-\alpha)}\). Write \(a_n=b_n(1-2\alpha_n)\) and \(a=b(1-2\alpha)>0\).

**Theorem.** Put \(Y_n=\sqrt r\,\delta_n-\tfrac32 a_n\log r\). If \(\liminf Y_n>a\log a-2a\), every sufficiently late row has only simple negative zeros. If \(\limsup Y_n<a\log a-2a\), every sufficiently late row has at least \(c n/r^4\) simple nonreal zeros.

The term \(a_n\) in the centering keeps the assertion valid without a rate hypothesis on \(b_n,\alpha_n\). The new constant comes from the real part of a linear correction to the secondary Fourier saddle, together with the \(H\)-factor loss.

## The correction at the competing outer radii

The only new regime for the real-root proof is
\[
                            v=r-s=\tfrac32\log r+c
\tag{1}
\]
for bounded \(c\), with \(s\) the positive coefficient saddle. To see why, restrict first to \(v\le2\log r+C_0\), as in the logarithmic-boundary proof. Uniformly in that range
\[
 \sqrt r\,[b_s^2-\beta_s(1-\beta_s)]
                  =\sqrt r\,\delta_n-a_n v+o(1) .
\]
If \(v-\tfrac32\log r\to-\infty\), the unused phase allowance dominates the \(O(r^{-1/2})\) scaled saddle errors. The additional factorial curvature absorbs errors of order \(\rho^2\) as before. If \(v-\tfrac32\log r\to+\infty\), the positive \(H\) loss from equation (2) of the logarithmic-boundary proof contributes at least a positive constant times \(e^v/r^2\). Multiplied by \(\sqrt r\), it dominates the debit \(O(1+v-\tfrac32\log r)\). For farther saddles one uses absolute suppression. Thus only bounded \(c\) needs the refined calculation.

In (1) the factorial correction has relative size \(O(r^{-2})\), and \(d\asymp r^{7/2}/n\). For \(u=dh\), the central log interpolation satisfies
\[
                 d F(u/d)=-u^2/2+c_{3,n}u^3+O(r^{-1}),
                 \qquad c_{3,n}\in\mathbb R,\quad c_{3,n}=O(r^{-1/2})
\tag{2}
\]
on each fixed disk of the needed scaled variables. The central saddle inverse extends to \(|h|\le c_0\sqrt r/d\) with \(|w_0(h)|\ll |h|d/j\), by the variance derivative bound \(O(r\sigma^2)\) and contraction on \(|w_0|\le c_1/r\). On this larger disk the saddle-value second derivative is \(O(d)\). Cauchy's estimate gives the cubic and quartic bounds in (2), as in the [critical endpoint proof](../../../../papers/editions/growing-blocks/growing-blocks-proofs.tex). There the same inverse and variance bounds only use \(j\asymp r^{3/2}\) and \(s/r\to1\) for this calculation. Here the factorial higher terms and the Gaussian log prefactor are \(o(r^{-1})\) in (2).

At a secondary period \(\ell\) the real height loss at zero coefficient offset is, uniformly for bounded \(c\),
\[
                 d L_\ell=2\pi^2\ell^2
                       \left(b_s^2+\frac{e^c}{\sqrt r}\right)+o(r^{-1/2}).
\tag{3}
\]
The Bell part is \(2\pi^2\ell^2 b_s^2(1+O(1/r))\), since the \(H\)-fraction of the variance is \(O(r^{-3/2})\). The \(H\)-loss contributes \(2\pi^2\ell^2 d k V(s)/s^2\), with \(d k V(s)/s^2\sim e^c/\sqrt r\).

Retain the linear term in the complex coefficient displacement. In the notation of the [strict-side proof](strict-real-region.md), the \(w\)-derivative at zero of \(e^{s e^{w+i\theta_\ell}}-e^{s e^w}\) is
\[
            e^s(i2\pi\ell-2\pi^2\ell^2+O_\ell(1/s)).
\]
This follows by expanding \(e^{i\theta_\ell}\exp(s(e^{i\theta_\ell}-1))\). The second derivative of the same difference is \(O_\ell(s e^s)\) for \(w=O(1/j)\). At \(w_0(h)=-u/j+O(1/(j\sqrt r))\), the resulting scaled linear displacement is
\[
                     \frac{b}{\sqrt r}(2\pi^2\ell^2-i2\pi\ell)\,u
                           +o(r^{-1/2}).
\tag{4}
\]
Here \(d e^s/j=(b+o(1))/\sqrt r\). The change of the \(H\)-term after subtracting its effect at \(h=w=0\) costs \(O(r^{-1})\) in scaled units, by \(k/\sigma^2=O(1/r)\) and the radial derivative bounds. Using the exact secondary angular saddle and its Gaussian prefactor changes (4) by \(o(r^{-1/2})\), since the scaled completed square costs \(O(r^{-1})\). As in (6) of the logarithmic-boundary proof, these are holomorphic expansions with differentiated bounds on smaller fixed disks.

## Comparing the outer Fourier terms

In the primary Fourier integral at real angle \(\omega\), the scaled index saddle is \(u=\gamma+i\omega+O(r^{-1/2})\), with \(\gamma=O(r^{-1/2})\) the tilt chosen to make the primary phase zero at \(\pi\). This size follows from (2) and the phase equation. To first order the cubic in (2) has purely imaginary value at any of the required real frequencies. Its real part and the change from displacing each saddle are \(O(r^{-1})\). The same is true on the real circle with tilt zero when establishing a nonreal crossing.

Near \(\omega=\pi\), the negative secondary has frequency \(q=\omega-2\pi\beta_s\), positive on a fixed neighborhood. With \(u=i q+O(r^{-1/2})\), the real part of (4) is \(-2\pi b q/\sqrt r+o(r^{-1/2})\) for \(\ell=-1\). At \(\pi\) this is \(-2\pi^2 a/\sqrt r+o(r^{-1/2})\). At the positive secondary the corresponding value at \(\pi\) is the same by conjugation. Thus, for each of the two secondary terms, the scaled real gap from the primary at \(\pi\), divided by \(2\pi^2\), is
\[
              b_s^2-\beta_s(1-\beta_s)+\frac{e^c+a}{\sqrt r}
                                +o(r^{-1/2}).
\tag{5}
\]
Away from a fixed neighborhood of \(\pi\) the phase advantage is strictly smaller. In that neighborhood both secondary gaps increase away from \(\pi\) to leading order on the upper semicircle, because their leading squared-frequency differences are affine with strictly positive slope in \(\pi-\omega\). The correction to this slope is \(O(r^{-1/2})\) by the differentiated estimates. Periods \(|\ell|\ge2\) continue to have fixed positive gaps.

Multiplying (5) by \(\sqrt r\) gives \(Y_n-a_n c+e^c+a+o(1)\). The function \(e^c-ac+a\) attains its minimum \(2a-a\log a\) at \(c=\log a\). If the strict lower limit in the theorem holds, the uniform positive gap in the bounded-\(c\) region lets the primary two-frequency count pass to the actual polynomial. Along with the other outer regimes and the fixed-amplitude inner count at equality, this gives real-rootedness and simplicity.

For the nonreal assertion choose the coefficient index whose saddle has \(v=\tfrac32\log r+\log a+O(r^3/n)\), by rounding as before. Under the strict upper-limit hypothesis the secondary real height at \(\pi\) exceeds the primary real height by at least \(c_2/\sqrt r\) in scaled units. As the angle decreases, the leading secondary advantage decreases at nonzero speed, and the negative secondary crosses first. The crossing is at a deficit \(a_r=\pi-\omega_c\gg r^{-1/2}\), tending to zero. On a complex disk of radius a sufficiently small constant times \(a_r\), the positive secondary and the primary alias have real loss of order \(a_r\). This uses the conjugate equality of the secondary real actions at \(\pi\) and their different slopes, with their analytic errors differentiated as in (7) of the logarithmic-boundary proof. The exact two-term comparison there gives \(\gg a_r/d\ge c n/r^4\) simple nonreal zeros at this crossing.

## The next constant on the second half

**Theorem.** Suppose \(1/2<\alpha<1\), \(\alpha_n\to\alpha\), \(b_n\to b=\sqrt{\alpha(1-\alpha)}\), and set \(a=b(2\alpha-1)\). There is a unique \(u_0>0\) with \(a u_0^2=b(u_0+1)\). Put
\[
                        C=a-a\log(1+u_0)-b/u_0 .
\]
If \(\liminf\sqrt r\,\delta_n>C\), every sufficiently late row has only simple negative zeros. If \(\limsup\sqrt r\,\delta_n<C\), every sufficiently late row has at least \(c n/r^{5/2}\) simple nonreal zeros.

Now the phase drift is stabilizing. The only new outer regime is \(v=r-s\) in a compact subset of \((0,\infty)\). As \(v\to+\infty\) up to \(2\log r+C_0\), the phase improvement \((a+o(1))v/\sqrt r\) dominates the \(O(r^{-1/2})\) saddle errors and any bounded negative contribution to \(\sqrt r\,\delta_n\). As \(v\to0\) in the outer regime, \(\rho\sqrt r\asymp1/v\) from the saddle equation and \(kd\to\infty\). The positive factorial term in (2) of the logarithmic-boundary proof dominates the retained \(O(r^{-1/2}+\rho^2)\) error. This establishes the real-side comparisons outside the compact regime.

For bounded \(v\) away from zero, use \(K=d+\psi'(k+1)\) in (2)–(4). Here \(k\sim(1-e^{-v})n/j\), \(\sigma^2\sim n r e^{-v}\), and
\[
                  \sqrt r\,\rho
                     =\frac{1+o(1)}{b(e^v-1)}
\]
uniformly on the compact set. The second term of the unmarked variance gives a negligible \(H\)-loss at the \(1/\sqrt r\) scale. Thus \(K L_{\pm1}/(2\pi^2)=b_s^2+b/((e^v-1)\sqrt r)+o(r^{-1/2})\). At \(\pi\) the positive secondary now has principal frequency \(q=\pi(2\alpha-1)+o(1)\). The real contribution of (4) for \(\ell=+1\) is \(2\pi^2 a/\sqrt r+o(r^{-1/2})\), a gain for that secondary. The negative secondary has the same real correction by conjugation. The variational gap at \(\pi\), divided by \(2\pi^2\) and multiplied by \(\sqrt r\), is therefore
\[
                 \sqrt r\,\delta_n+a v+\frac{b}{e^v-1}-a+o(1).
\]
The minimum over \(v>0\) is attained at \(v=\log(1+u_0)\), since the derivative vanishes exactly at \(a u_0^2=b(u_0+1)\), and the function diverges at both ends. Its value is \(\sqrt r\,\delta_n-C+o(1)\). The real-side proof follows by the same contour comparison as above.

For the nonreal side choose the rounded coefficient index at this minimizing \(v\). The positive secondary crosses the primary at deficit \(\gg r^{-1/2}\), while the negative secondary and primary alias lose by order of that deficit. In this regime \(d\asymp r^2/n\). The same two-term count therefore gives at least \(c n/r^{5/2}\) nonreal zeros.
