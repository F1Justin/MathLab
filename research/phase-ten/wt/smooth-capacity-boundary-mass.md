# Boundary mass and exponential interval-capacity asymptotics

Let \(B\) be any [smooth interior target](exact-interior-cost.md), \(W_B\) its canonical even root, and \(\tau_*\) its [optimal positive half-line measure](positive-measure-projection-cost.md). By [compactness of the optimal surplus](compact-optimal-surplus.md),
\[
      \tau_*=2\mathbf1_{(0,\infty)}\,dt+\sigma
\]
where \(\sigma\) is a finite signed measure supported on the closed positive half-line, consisting of its possible endpoint atom and a bounded density with an exponential tail. Define \(c_B=\sigma(\mathbb R)\). For some \(b_B>0\),
\[
 \boxed{\displaystyle
  \operatorname{Cap}_B([0,L])=L+c_B+O_B(Le^{-b_BL}),\qquad
             c_B=\frac23+\frac34\,\mathcal C(B).}                     \tag{1}
\]
Every such \(B\) has an exact bounded real window factor of support contained in an interval of length one. All compact window laws realizing \(B\) have optimal actual table surplus \(c_B\). Thus \(c_B\) simultaneously gives the native finite-law optimum and the optimum approached by complete single-even windows.

## A positive approximate equilibrium on a finite interval

Write \(\tau_*^\leftarrow\) for reflection of \(\tau_*\) across \(L/2\). Take the positive measure \(\zeta_L\) equal to \(\tau_*/2\) on \([0,L/2)\) and \(\tau_*^\leftarrow/2\) on \([L/2,L]\), and zero elsewhere. There is no atom at \(L/2\) for \(L>0\). Its mass is \(L+c_B+O_B(e^{-b_BL})\). Compare it on the full line with the finite signed measure
\[
          \zeta'_L=(\tau_*+\tau_*^\leftarrow)/2-dt .
\]
On the left half-line through the midpoint their difference is half of the reflected right-tail correction \(\sigma^\leftarrow\), up to sign, and on the other half it is the corresponding tail of \(\sigma\). Hence \(\|\zeta_L-\zeta'_L\|_{\rm TV}=O_B(e^{-b_BL})\), decreasing the positive rate as necessary.

The complementarity relation gives \(B*\tau_*/2=1+G/2\) on \([0,\infty)\), where \(G\ge0\) there, has compact support and \(G\,d\tau_*=0\). Consequently on \([0,L]\)
\[
             B*\zeta'_L=1+\big(G(x)+G(L-x)\big)/2\ge1 .
\]
For \(L\) exceeding twice the positive support radius of \(G\), this surplus integrates to zero against \(\zeta_L\). Since \(B\) is bounded, \(B*\zeta_L\ge1-O_B(e^{-b_BL})\) everywhere on the interval and
\[
        \iint B(x-y)d\zeta_L(x)d\zeta_L(y)
                           =\zeta_L(\mathbb R)+O_B(Le^{-b_BL}).        \tag{2}
\]
For a lower capacity bound use the probability proportional to \(\zeta_L\) in its defining energy minimum. For the upper bound let \(\nu\) be any probability on the interval. The inequality for \(B*\zeta_L\) and Cauchy–Schwarz in the nonnegative \(B\)-energy give
\[
   1-O_B(e^{-b_BL})\le \iint B(x-y)d\nu(x)d\zeta_L(y)
                               \le\sqrt{E_B(\nu)E_B(\zeta_L)} .
\]
Together with (2) this proves the first part of (1).

## Identification with the finite-even limit

Let \(P=W_B*\tau_*/2\), \(H=\mathbf1_{[0,\infty)}\) and \(p=P-H\). The optimal shoulder from the compact-surplus theorem gives \(p\in L^1\cap L^2\) with exponential tails, including an exponentially weighted \(L^2\) bound at a positive rate. Since \(W_B\) is even and mass one,
\[
   W_B*\zeta'_L=P(x)+P(L-x)-1
                     =\mathbf1_{[0,L]}(x)+p(x)+p(L-x)
\]
almost everywhere. Its squared norm is
\[
           L+2\int_{\mathbb R}(P^2-H)\,dx+O_B(e^{-b_BL}),
\]
by the tail estimate on \(\int_L^\infty p\) and exponential weighted Cauchy–Schwarz on the overlap of the two reflected remainders. The replacement of \(\zeta'_L\) by \(\zeta_L\) costs \(O_B(e^{-b_BL})\) in this norm before squaring. Comparing with (2), which equals \(\|W_B*\zeta_L\|_2^2\), proves
\[
                         c_B=2\int_{\mathbb R}(P^2-H)\,dx .
\]

The finite recoveries in [the compact-surplus theorem](compact-optimal-surplus.md) have actual costs tending to \(\mathcal C(B)\), and their shoulder energies converge to this same integral. In detail, before dilation their shoulder differs from \(P\) by \(O_B(e^{-br}\sqrt r)\) in \(L^2\) and \(O_B(r e^{-br})\) in \(L^1\), by the bounded transition length \(O_B(r)\), Cauchy–Schwarz there, and the tails of \(P-H\) outside it. Splitting off \(H\) proves convergence of \(\int(P_r^2-H)\) before dilation. The final dilation multiplies this integral by \(1+O_B(e^{-br})\). Two reflected centered shoulders have actual table surplus \(2\int(P_r^2-H)\). With \(\beta=4/3\) this proves the remaining identity in (1).

## A compact factor for every target in the class

Let \(f_+,f_-\) be the causal and anti-causal factors of \(\widehat B/\widehat A\) in the [interior cost theorem](exact-interior-cost.md), and set \(v=w_* * f_+\). It is real, bounded, supported on \([0,\infty)\), and has mass one and energy \(4/3\) since \(v*\widetilde v=B\). The identity
\[
              v*\widetilde w_*=B*f_-^{-1}
\]
puts the left side in \((-\infty,1]\) by the support of \(B\) and \(f_-^{-1}\). Differentiating on \(x>1\) and using \(\widetilde w_*'=-2(\delta_0-\widetilde U)\) yields \(v(x)=\int_0^1v(x+u)du\) almost everywhere there. Iteration with independent uniform \([0,1]\) variables and their partial sums \(S_n\) gives by Jensen
\[
       \int_1^\infty |v(x)|^2dx
                   \le \mathbb E\int_{1+S_n}^\infty |v(x)|^2dx
                        \longrightarrow0 .
\]
Here \(S_n\to\infty\) almost surely and \(v\in L^2\). Hence \(v\) is supported on \([0,1]\). Translating it centers the window, and its reflection can be included if a jointly reflection-invariant law is desired. Formula (1) and the [capacity theorem for compact window laws](interval-capacity-and-window-laws.md) give the claimed actual optimal table surplus for every realization.
