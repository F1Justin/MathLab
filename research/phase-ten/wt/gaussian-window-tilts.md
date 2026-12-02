# The exponential tilts of the actual subdoubling window

Take the [full \(B=199/100\) construction](one-percent-repair.md) with \(p=\delta_a\), \(H=5/4\), and its variance coefficient \(v\). Its normalized real window is \(V_a\), its nonnegative square is \(S_a=V_a*V_a\), and \(m_a(s)=\int e^{st}V_a(t)dt>0\). Define \(s_c>0\) by \(H s_c+v s_c^2/2=\rho\), put \(x_c=H+v s_c\) and \(s_B=(B-H)/v\). One has \(0<s_c<\rho<s_B\). Its signed Laplace rate exists for every real \(s\). With \(r=|s|\), it is
\[
 \lim_{a\to\infty}a^{-1}\log m_a(s)=
 \begin{cases}
 0,&r\le s_c,\\
 Hr+v r^2/2-\rho,&s_c\le r\le s_B,\\
 Br-I(B)-\rho,&r\ge s_B .
 \end{cases}                                                           \tag{1}
\]
Thus the interval of [forced strictly convex rates](tilted-spectral-gap.md) about \(\rho\) is explicitly realized inside \((s_c,s_B)\).

Under the physical probability \(e^{s t}S_a(t)dt/m_a(s)^2\), the following limits hold for \(s\ge0\); reflection gives the negative values of \(s\).

* For \(0\le s\le s_c\) the probability converges in total variation to the fixed compact ramp density \(e^{st}A(t)/\int e^{sx}A(x)dx\).
* For \(s_c<s<s_B\), \((t-2(H+vs)a)/\sqrt{2va}\) converges to a standard normal.
* At \(s=s_B\), \((2Ba-t)/\sqrt{va}\) converges to \(|N_1|+|N_2|\) for independent standard normals.
* For \(s>s_B\), \(2Ba-t\) converges to the sum of two independent exponentials of rate \(s-s_B\).

At the first transition its finite-width shift can be resolved. For fixed \(h\in\mathbb R\), take
\[
        s_a=s_c+\frac{(5/2)\log a+h}{a x_c},\qquad
        m=\int e^{s_ct}W(t)dt,\qquad d_h=\frac{e^h}{2Hs_c}.
\]
Then \(t/a\) under the actual \(s_a\)-tilted square converges to the measure on \(0,x_c,2x_c\) with respective weights \(m^2,2m d_h,d_h^2\), normalized by \((m+d_h)^2\).

## Tilted masses and distributions

Before final normalization the window is \(J=w_a+U_a^{\rm loc}+E_a+pP_a\), where \(w_a=W\mathbf1_{[-a,a]}\), the nonnegative local correction has mass \(O(\delta_a)\) and radius \(u_ca,\ u_c=41/40\), and the signed interpolation correction has \(L^1\) norm \(\le e^{-(\rho+\sigma)a}\) and radius \(u_1a,\ u_1=31/25<H\). One has
\[
 \int e^{st}|w_a(t)|dt\le C_s(1+a)e^{(s-\rho)_+a},\quad
 \int e^{st}|U_a^{\rm loc}(t)|dt\le C \delta_a e^{s u_c a},\quad
 \int e^{st}|E_a(t)|dt\le e^{(s u_1-\rho-\sigma)a}.                 \tag{2}
\]
For \(s<\rho\), \(w_a\) converges in this weighted \(L^1\) norm to \(W\), whose signed Laplace mass is strictly positive. For the positive shoulder, before truncation to \([-Ba,Ba]\), its mass after tilt by \(s>0\) is
\[
        p\,\frac{\sinh(sHa)}{sHa}\,e^{va s^2/2}.
\]
The corresponding normalized location is \(Y+Z\), the independent sum of a tilted uniform on \([-Ha,Ha]\) and a Gaussian of mean \(vas\), variance \(va\). In this representation \(Ha-Y\) converges to an exponential of rate \(s\). The hard cutoff simply conditions the law on \(|Y+Z|\le Ba\).

For \(s<s_B\) this conditioning has probability tending to one, with exponentially small complement for fixed \(s\). At \(s=s_B\) its limit is \(1/2\), and the normalized inward gap on scale \(\sqrt{va}\) converges to a half-normal. For \(s>s_B\) write \(x=Ba-t\). Direct expansion of the Gaussian in the defining plateau convolution shows that the tilted density of the retained shoulder, as a function of \(t\in[0,2Ba]\), is a constant independent of \(t\) times
\[
 e^{-(s-s_B)t}\int_0^{2Ha}e^{-s_B u}
                        e^{-(u-t)^2/(2va)}du .
\]
The last integral is bounded by \(1/s_B\) and tends to \(1/s_B\) at every fixed \(t\). Dominated convergence gives the stated exponential boundary law for one copy. The extracted constant has exponential rate \(Bs-I(B)-\rho\), including \(p\).

The resulting shoulder rate \(h(s)\) equals \(Hs+v s^2/2-\rho\) up to \(s_B\), then \(Bs-I(B)-\rho\). For every \(s>s_c\), it strictly exceeds all three exponents in (2). Up to \(s_B\) this follows from \(H>u_1>u_c>1\) and \(h(s)>0\). After \(s_B\) its slope is \(B>u_1\) and all those strict differences persist. Thus the normalized signed tilt of \(J\) differs in total variation by \(o(1)\) from the positive retained shoulder law. Self-convolution preserves this convergence. For \(s<s_c\) all other weighted masses vanish and the signed law instead converges to the normalized \(W\)-tilt. This still holds at \(s=s_c\): the shoulder's mass there is \(O(a^{-5/2})\), including the \(a^{-3/2}\) in \(p\) and \(1/a\) from the uniform plateau. The convolution of the limiting signed law has the stated positive ramp density. At \(s=0\) the conclusion follows immediately from the known \(L^1\) approximation to \(W\).

At \(s_a\), Taylor expansion yields \(a h(s_a)=(5/2)\log a+h+o(1)\). Hence the shoulder's mass tends to \(d_h\), the raw core's mass tends to \(m>0\), and the other two absolute masses vanish. On the scale \(t/a\), the signed core tends weakly to a mass \(m\) at 0, and the shoulder to a mass \(d_h\) at \(x_c\). The signed variations are uniformly bounded, and their self-convolution gives the three weights above. Finally mass normalization cancels in each tilted probability. The final smoothing is a convolution with a probability supported at distance \(O(\delta_a)\), also after tilt and renormalization. The energy dilation changes \(s\) by \(O(\delta_a)\) on bounded sets and all physical locations by \(O(a\delta_a)=o(1)\). These perturbations preserve (1), all four scaling limits, and the transition on scale \(1/a\). For the total-variation claim on the compact core use continuity of translations and dilations in \(L^1\) on its limiting integrable density.
