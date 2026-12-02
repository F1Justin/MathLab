# The first sign change of the Gaussian-smoothed WT ramp root

Let \(W\) be the canonical even ramp root, \(\widehat W=g=\sqrt{\widehat A}\) on the real axis, and \(G_\sigma(x)=(2\pi\sigma)^{-1/2}\exp(-x^2/(2\sigma))\), where \(\sigma\) is the variance. Write \(y+i\rho\) for the first branch point with positive real and imaginary parts. The first negative value of the smoothed window has location
\[
 \inf\{x>0:(W*G_\sigma)(x)<0\}
       =(\rho+y)\sigma+\frac{\log\sigma}{y}+O(1)
             \qquad(\sigma\longrightarrow\infty).                    \tag{1}
\]
In particular for every \(S<\rho+y\), uniformly in \(|s|\le S\),
\[
 \frac{(W*G_\sigma)(\sigma s)}{G_\sigma(\sigma s)}
                  =g(is)+O_S(\sigma^{-1}),\qquad g(is)>0.             \tag{2}
\]
The branch value at \(is\) is obtained by continuation along the imaginary axis. This gives a positive convolution with a Gaussian shoulder even for slopes greater than the absolute Laplace-integrability threshold \(\rho\). Formula (1) describes where that particular positive approximation necessarily changes sign. It concerns a noncompact smoothing kernel.

## The two singularities and the central Gaussian integral

The zeros of the ramp transform and of its reflection reduce, after a rotation and reflection, to the nonzero solutions of \(e^w=1+w\). For \(w=u+iv,\ v>0\), one has \(\sin v>0,\ u=\log(v/\sin v)>0,\ u=v\cot v-1\). The function
\[
       (v/\sin v)e^{-v\cot v}
\]
has strictly positive logarithmic derivative \(((v\cot v-1)^2+v^2)/v\) on every such interval. Its value at \(0+\) is \(e^{-1}\). On each \((2k\pi,(2k+1)\pi)\), \(k\ge1\), the endpoint values are zero and infinity. Thus the first positive \(v=y\) is in \((2\pi,3\pi)\), and all later ones exceed \(4\pi\). There are no nonzero real solutions. All these roots are simple, since the derivative of \(e^w-1-w\) equals \(w\) at a root. Consequently throughout the upper half of \(|\operatorname{Re}z|<4\pi\) the only branch points are \(z=\pm y+i\rho\). The entire function \(\widehat A(is)=\int e^{st}A(t)\,dt\) is strictly positive on the imaginary axis, so the continuation \(g(is)\) is positive at every real \(s\). The canonical branch, first-zero height and local square-root expansion are also derived in the [ramp-root proof](https://github.com/F1Justin/MathLab/blob/48457ced4426d5b3e2db0fe31da29bab92d1e0c2/research/phase-eight/wt/ramp-root.md).

By evenness take \(s\ge0\). The Fourier integral for \(F_\sigma=W*G_\sigma\) has integrand \(g(z)\exp(-\sigma z^2/2+i\sigma sz)/(2\pi)\).
First fix \(S<\rho+y\). Choose \(0<h_0<\rho,\ 0<L<y\) with \(S-h_0<L\). Up to \(s=h_0\) shift the whole real contour to height \(s\). For larger \(s\le S\) shift the entire line to height \(h_0\), then shift just its central segment \(|\operatorname{Re}z|\le L\) to height \(s\). There are no branch points inside this central rectangle. The two vertical sides and remaining horizontal tails have size at most \(O(e^{-\sigma s^2/2-c\sigma})\), since for \(z=u+it\) the exponential modulus divided by \(e^{-\sigma s^2/2}\) is \(\exp[-\sigma(u^2-(s-t)^2)/2]\). At height \(h_0\), \(g\) is bounded on the line, by the explicit ramp transform and its \(O(1/|u|)\) decay there. On the central shifted line Taylor expansion of \(g(u+is)\) at \(u=0\) and symmetry of the Gaussian give \(G_\sigma(\sigma s)[g(is)+O(\sigma^{-1})]\). All bounds are uniform on the compact \(s\)-range. This proves (2).

## The first branch contribution

Set \(s_*=\rho+y\). Fix a small \(\delta>0\). On \(|s-s_*|\le\delta\) choose \(h_0<\rho\) and \(y<L<4\pi\) so that \(L>s_*+\delta-h_0\) and \(s-\rho>y/2\). Move the contour in that central rectangle around the two upward vertical slits from \(\pm y+i\rho\) to height \(s\). On the central top interval around the imaginary axis the branch is the same positive one as in (2). The pieces with \(|u|\) bounded below are exponentially smaller than the Gaussian saddle regardless of their branch value. The slit endpoints on the top line are at distance \(y\) in real part from the saddle.

At \(y+i(\rho+t)\) the jump of \(g\), including the fixed contour orientation and inversion constant, is \(c_0 t^{1/2}(1+O(t))\) with \(c_0\ne0\) for small \(t>0\). Above that small fixed strip the jump is bounded on the remaining compact part. The full exponential at this point is
\[
 \exp\{-\sigma I(s)+i\sigma y(s-\rho)\}\,
 \exp\{-\sigma(s-\rho+iy)t+\sigma t^2/2\},
 \qquad I(s)=\tfrac12(y^2-\rho^2)+\rho s .
\]
On \(0\le t\le s-\rho\), its second factor in modulus is at most \(\exp[-\sigma(s-\rho)t/2]\). Scaling \(t=v/\sigma\) yields the uniform expansion of the cut integral. More explicitly, on a fixed small \(t\)-interval, replacing \(\exp(\sigma t^2/2)(1+O(t))\) by one costs \(O(t+\sigma t^2)\) times \(\exp(\sigma t^2/2)\), integrable with the preceding exponential decay. The rest and the extension of the leading Laplace integral to infinity cost an exponential factor. The negative-frequency cut contributes the conjugate by the real-even symmetry. Thus
\[
 F_\sigma(\sigma s)
 =G_\sigma(\sigma s)\{g(is)+O(\sigma^{-1})\}
 +2e^{-\sigma I(s)}\sigma^{-3/2}
       \left\{\operatorname{Re}\big(C(s)e^{i\sigma y(s-\rho)}\big)
                         +O(\sigma^{-1})\right\},                     \tag{3}
\]
where \(C(s)=c_0\Gamma(3/2)(s-\rho+iy)^{-3/2}\) is smooth and nonzero. The horizontal and side errors are absorbed by the first brace. All errors are uniform on this interval.

## The location of the first negative value

Write \(x=\sigma s_*+h\). The ratio of the two envelope factors (including their powers of \(\sigma\), up to the constant \(\sqrt{2\pi}\)) in (3) equals
\[
 \sigma^{-1}\exp\!\left(yh+\frac{h^2}{2\sigma}\right).
\]
On the interval \(-\delta\sigma\le h\le y^{-1}\log\sigma-C_1\) this ratio is at most \(\exp(-yC_1+o(1))\); the exponent is increasing there if \(\delta<y/2\). Take \(C_1\) large enough relative to the positive minimum of \(g(is)\) and the maximum of \(|C(s)|\). Equations (2) and (3) together then give positivity at every smaller nonnegative \(x\).

On \(y^{-1}\log\sigma+C_2\le h\le y^{-1}\log\sigma+C_2+2\pi/y\), the phase \(\sigma y(s-\rho)=\sigma y^2+yh\) ranges over a full period, and \(C(s)=C(s_*)+o(1)\) uniformly. Choose a point of the period with projection at most \(-|C(s_*)|/2\). With \(C_2\) fixed sufficiently large the second term of (3) dominates the first there and \(F_\sigma(x)<0\). This establishes both sides of (1), without choosing a subsequence of variances.

## Sharp global size of the negative part

Let \(F_-=\max(-F_\sigma,0)\), \(s_*=\rho+y\). Then
\[
 \|F_-\|_\infty\asymp\|F_-\|_1
   \asymp \sigma^{-3/2-\rho/y}e^{-s_*^2\sigma/2},\qquad
 \int_{\mathbb R}|x|F_-(x)\,dx
   \asymp \sigma^{-1/2-\rho/y}e^{-s_*^2\sigma/2}.                    \tag{4}
\]
In particular convolution of \(F_\sigma\) with any probability measure inherits the uniform global lower bound \(-C\sigma^{-3/2-\rho/y}e^{-s_*^2\sigma/2}\). If that measure has density bounded by \(D\), it also has the lower bound \(-CD\sigma^{-3/2-\rho/y}e^{-s_*^2\sigma/2}\).

For the lower bounds in (4), use a full period plus a second period in the upper-bound argument for (1). It contains a subinterval of length bounded below independently of \(\sigma\) on which the negative projection has magnitude at least \(|C(s_*)|/2\). At \(x=\sigma s_*+(\log\sigma)/y+O(1)\) the cut envelope is comparable to the right side of (4), and its ratio to the positive saddle exceeds a fixed large constant after increasing \(C_2\). On this entire interval \(F_-\) is bounded below by a fixed multiple of that envelope.

For the upper bounds take \(x_c=\sigma s_*+(\log\sigma)/y\). By (1)'s proof the negative part vanishes at \(0\le x\le x_c-C_1\). Through \(x\le\sigma(s_*+\delta)\), the saddle brace in (3) is positive. The remaining absolute envelope is bounded by the order in (4) times \(C e^{-\rho(x-x_c)}\) because \(I(s)=I(s_*)+\rho(s-s_*)\) and \(I(s_*)=s_*^2/2\). For \(x=\sigma s_1+v,\ v\ge0,\ s_1=s_*+\delta\), use the same fixed contour as at \(s_1\). The resulting integrands acquire a factor of modulus \(e^{-v\,\operatorname{Im}z}\). The top line has absolute bound \(C\sigma^{-1/2}e^{-\sigma s_1^2/2}e^{-s_1v}\). The sides and the remote frequency tails have strictly larger exponential cost at \(s_1\) and acquire at least \(e^{-h_0v}\). Each slit is bounded by the absolute Laplace estimate \(C\sigma^{-3/2}e^{-\sigma I(s_1)}e^{-\rho v}\), with \(I(s_1)=s_*^2/2+\rho\delta\). Thus this whole remaining ray is exponentially smaller than the claimed order, with integrable decay in \(v\). Evenness completes the norm and first-moment bounds. The two convolution inequalities follow by integrating \(F_-\) against a probability measure or a bounded density.
