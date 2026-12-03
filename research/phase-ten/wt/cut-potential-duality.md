# Optimal node densities and dual certificates for half-plane cut prediction

For the [half-plane WT construction](half-plane-cut-radii.md), one can determine feasibility of its potential inequalities by a continuous convex optimization with matching upper certificates. Fix the source and lag geometry there, a proposed rate gain \(\tau>0\), and a compact interval \(I\subset(u_0,u_1)\) of positive length in which to place the nodes. Write
\[
 k_x(v)=\log\frac{2s-x-v}{|x-v|},\quad
 c(v)=k_{-e}(v),\quad K(x,v)=k_x(v)-c(v),\quad \kappa=y/(2\pi).
\]
At a proposed radius \(B\) and Gaussian constants as in (7) of that construction the available exponential budget for tilted coefficient growth is
\[
 H_*=\min\{b(X-u_1)-\tau,\ \rho(H-1)-I_G(H),\
                                      \rho(X-1)-I_G(X)\},
\]
where \(I_G\) denotes the Gaussian rate \(I_G(x)=(|x|-H)_+^2/(2v_G)\) and \(v_G\) is its variance coefficient. Assume \(H_*>0\), and set
\[
          w(x)=\min\{\rho(x-1),H_*\}>0\qquad(x\in I).
\]
For \(0\le f\le\kappa\) on \(I\), let \((Kf)(x)=\int_I K(x,v)f(v)dv\). Define
\[
 \mathcal P=\max_{\substack{0\le f\le\kappa\\Kf\le w}}
                           \int_I c(v)f(v)\,dv .
\]
Both the density cap and the inequalities in this display are closed. When \(\mathcal P>\tau\), scaling an optimizer by a constant slightly below one gives a strictly admissible node density for the interpolation and physical budgets in that proof. The remaining scalar requirements are \(\tau<\min(\rho e,\rho(1+u_0))\), the positive Gaussian and switching margins in (7), and its outer mixed-term inequality. Conversely any strictly admissible density with this support hull gives \(\mathcal P>\tau\).

To verify the last assertion, the raw interpolation bounds impose \((Kf)(x)<w(x)\) on the actual support. On each internal gap in that support, the function \(x\mapsto (Kf)(x)\) is convex: for \(x\ne v\) to the left of \(s\),
\[
      \frac{d^2}{dx^2}k_x(v)=|x-v|^{-2}-(2s-x-v)^{-2}>0 .
\]
The function \(w\) is concave, so the same constraint holds throughout every gap by interpolation between its endpoints. Continuity of the potential includes the endpoints. Taking \(I\) to be the support's convex hull therefore imposes no additional condition. When the allowed support is a larger interval and the hull is unspecified one may optimize over its closed subintervals as well.

## Exact dual and optimal-density conditions

For a finite nonnegative Borel measure \(\lambda\) on \(I\), let
\[
        K^*\lambda(v)=\int_I K(x,v)\,d\lambda(x),\qquad
        \mathcal D(\lambda)=\int_I w\,d\lambda+
               \kappa\int_I[c(v)-K^*\lambda(v)]_+\,dv .
\]
The adjoint integral is finite almost everywhere in \(v\): the singular logarithm has uniformly bounded \(L^1(dv)\) norm. Then
\[
             \mathcal P=\min_{\lambda\ge0}\mathcal D(\lambda).         \tag{1}
\]
In particular any proposed \(\lambda\) supplies a rigorous upper certificate on the largest admissible interpolation gain. Every maximizing density and minimizing measure obey
\[
 \operatorname{supp}\lambda\subset\{x:(Kf)(x)=w(x)\},\qquad
 f(v)=
 \begin{cases}
 \kappa,&c(v)>K^*\lambda(v),\\
 0,&c(v)<K^*\lambda(v)
 \end{cases}\quad\hbox{for a.e. }v.
 \tag{2}
\]
Thus a positive dual surplus requires the full carrier density at that position, and dual mass can be supported only where a physical or tilted coefficient budget is attained.

Here is a separation proof of (1). Translates of the integrable logarithmic singularity vary continuously in \(L^1(dv)\), as seen directly by truncating \(\log|x-v|\) within a distance \(\delta\) at a uniform cost \(O(\delta(1+|\log\delta|))\). Consequently \(Kf\) is continuous and varies equicontinuously for \(0\le f\le\kappa\). The image
\[
              \mathcal C=\{(Kf,\int cf):0\le f\le\kappa\}
                  \subset C(I)\times\mathbb R
\]
is compact and convex. Indeed weak-star compactness of the bounded density box gives subsequences converging against every \(L^1\) kernel, and the equicontinuity makes convergence of the first coordinate uniform. This proves attainment of the left side. For any \(\lambda\ge0\) the feasible \(f\)'s satisfy \(\int cf\le\mathcal D(\lambda)\) by Fubini and \(0\le f\le\kappa\).

For \(t>\mathcal P\), separate \(\mathcal C\) from the disjoint open convex set \(\{(z,r):z<w,\ r>t\}\), where \(z<w\) is strict pointwise on the compact interval. A nonzero continuous separating functional, with the larger values on the open set, has the form \(-\int z\,d\lambda+\theta r\) with \(\lambda\ge0,\theta\ge0\). This uses the free negative directions in \(z\), the free positive direction in \(r\), and the representation of positive functionals on \(C(I)\). One has \(\theta>0\): otherwise the image of \(f=0\) gives \(0\le-\int w\,d\lambda\), impossible since \(\min w>0\). Normalize \(\theta=1\). Taking the infimum on the open set and the supremum over all bounded densities gives
\[
 t\ge \int_I w\,d\lambda+
       \sup_{0\le f\le\kappa}\int_I(c-K^*\lambda)f
        =\mathcal D(\lambda).
\]
Let \(t\downarrow\mathcal P\) to obtain equality. A minimizing sequence has uniformly bounded mass by \(\min w>0\). The functional \(\mathcal D\) is lower semicontinuous for weak-star convergence, using its expression as the supremum of continuous affine functionals indexed by \(0\le f\le\kappa\). Compactness of the measure ball supplies a minimizer. Finally the difference between dual and primal is the sum of the two nonnegative slack integrals \(\int(w-Kf)d\lambda\) and \(\int[\kappa(c-K^*\lambda)_+-(c-K^*\lambda)f]\); their vanishing is exactly (2).

All the objects in (1) refer to universal analytic prediction at the specified source and the half-plane interpolation protocol. An upper certificate here constrains that proof mechanism. A positive lower certificate \(f\) with the stated strict margins gives actual complete WT windows and tables by the constructive theorem.
