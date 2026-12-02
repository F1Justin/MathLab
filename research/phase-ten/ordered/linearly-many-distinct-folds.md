# A linear number of distinct transverse Gamma collision shapes in one fixed interval

For each fixed cutoff \(j\ge6\), there are a compact interval \(I\subset(0,\infty)\), a constant \(c_I>0\) and an integer \(N_I\) such that **every** row \(n\ge N_I\) has at least \(c_I n\) **distinct** physical shapes \(\kappa\in I\) with a transverse double negative root. The same fixed interval works for all these rows. There are arbitrarily large such intervals for pair losses, and arbitrarily large such intervals for pair recoveries, alternating in the shape order. The assertions concern the indicated local pairs; other roots of the row may already be nonreal. Together with the [discriminant degree bound](discriminant-divisors.md), the number of distinct positive discriminant zeros in every sufficiently large row lies between a linear and a quadratic bound in \(n\).

The mechanism takes place where a positive real denominator root has the same modulus as a conjugate pair of roots inherited from the short-block polynomial. At that real marking there are three leading terms in the row coefficient. The phase of the pair runs through linearly many periods as the shape changes, and each period creates an actual transverse fold.

## A real curve of three equal moduli

Let \(m=j-1\), \(\zeta=e^{2\pi i/m}\), \(b=1-\Re\zeta<1\), \(q=\Im\zeta>0\). Use \(X(w)=\sum_{h=1}^m w^h/h!\), \(Y=e^w-1-X\), \(\kappa=X(\eta)\), \(x=s_\kappa\lambda\), \(s_\kappa=X'(\eta)e^{-\eta}\). Near the real value \(\lambda_0=-b e^{-b}\), the [local edge proof](nonreal-large-shape-arcs.md) identifies precisely three roots that can be smallest for large \(\eta\): the real root \(w_0=\eta+z\) with \(z\to b\) as \(\lambda\to\lambda_0\), and the branches \(w_+,w_-\) near the two polynomial roots marked by \(\zeta,\bar\zeta\). All other roots have a strictly larger radial offset there. More explicitly the contraction on \(\Re z\le b+\epsilon\) excludes every other bounded offset, and the next values \(1-\Re\zeta^k\) are separated from \(b\). These exclusions are uniform in a fixed small neighborhood.

Choose logarithms real on \(w_0\) and conjugate on the two other branches for real parameters. Put \(M=(\log w_++\log w_-)/2\), \(\Theta=(\log w_+-\log w_-)/(2i)\); these expressions extend holomorphically near each such real point. There is a real analytic crossing \(\lambda_*(\eta)=\lambda_0+O(1/\eta)\) with \(\log w_0=M\). On the crossing define
\[
    \ell=\partial_\lambda(M-\log w_0)>0,\qquad
    h=\partial_\lambda\Theta,\qquad \Theta_*(\eta)=\Theta(\lambda_*(\eta),\eta).
\]
The following asymptotics distinguish the two independent derivatives:
\[
 \begin{aligned}
  \ell&=\frac{e^b}{(1-b)\eta}(1+O(1/\eta)),\\
  \Theta_*'(\eta)&=-q/\eta^2+O(\eta^{-3}),\\
  h&=-\frac{e^{-b(\eta+1)}}{\eta}
                   \left[\sin(q(\eta+1))+O(1/\eta)\right].             \tag{1}
 \end{aligned}
\]
For details, \(X(w)=X(\eta)\) has simple branches \(w_{\zeta}=\eta\zeta+(\zeta-1)+O(1/\eta)\) with convergent algebraic power series in \(1/\eta\) after division by \(\eta\). The actual nearby root differs by \(O(e^{-b\eta})\), as does its first \(\eta\) derivative at fixed bounded \(\lambda\): divide the perturbed equation by \(X'(\eta)\) about \(w_\zeta\) and differentiate the exponentially small perturbation by the simple-root formula. The real-root equation in bounded \(z\) is \(z+\lambda e^z+O(1/\eta)=0\), with its nonexponential coefficients analytic in \(1/\eta\) and with the omitted exponential terms exponentially small also after one differentiation. Thus \(\partial_\lambda z=-e^b/(1-b)+O(1/\eta)\) at the crossing. Applied to \(w_0-|w_+|\), the implicit function theorem gives the crossing and \(\lambda_*'=O(\eta^{-2})\); this can equivalently be checked by differentiating the convergent expansions just given after dropping their exponential errors. Since \(\arg w_\zeta=2\pi/m+q/\eta+O(\eta^{-2})\), the crossing derivative of its phase is as stated. Finally the exact complex derivative is
\[
  \partial_\lambda\log w_+
      =-\frac{s_\kappa Y(w_+)}
          {w_+\{X'(w_+)+s_\kappa\lambda Y'(w_+)\}}
      =-\frac{e^{(\zeta-1)(\eta+1)}}{\eta}(1+O(1/\eta)).
\]
Here \(\Re\zeta>0\), so the exponential dominates the polynomial in \(Y(w_+)\), and \(w_+X'(w_+)\sim\eta X'(\eta)\) with relative error \(O(1/\eta)\). Taking imaginary parts gives (1).

Choose a sufficiently large interval \(J=[a,d]\) of fixed positive length inside a region where \(\sin(q(\eta+1))\) stays above \(1/2\), or below \(-1/2\). We may shrink it whenever necessary. On this compact interval \(\ell\), \(|h|\), and \(-\Theta_*'\) are bounded below by strictly positive constants, which may depend on the interval. Its physical shape interval is \(I=X(J)\).

## Transfer at the three singularities

Write \(D(w)=1-(X(w)+xY(w))/\kappa\) and \(P_n(x)=[w^n]D(w)^{-\kappa}\), differing from the physical row by the positive factor \(n!\). Near the crossing the three roots are simple and spatially separated, with a common modulus gap to every other root after shrinking \(J\). Put \(d_n(a)=(a)_n/n!\). Uniformly near that compact real arc the contributions of the three nearest roots are
\[
 P_n(x)=d_n(\kappa)\sum_{i=0,+,-} C_i w_i^{-n}
       +O\left(\frac{|d_n(\kappa)|}{n}\sum_i |w_i|^{-n}\right),        \tag{2}
\]
with nonzero analytic amplitudes \(C_i=(-w_i D'(w_i))^{-\kappa}\) using continuation of the branch from zero. At real parameters \(C_0>0\), \(C_-=\overline{C_+}\). Positivity of \(C_0\) follows from the simple first positive real zero and the positive branch on its incoming real radius.

To see uniformity, work in finitely many small parameter neighborhoods with a circular coefficient contour beyond the three roots but before the next one. Cut radially out from each simple root to that circle, with disjoint tip neighborhoods. Subtract each leading model \(C_i(1-w/w_i)^{-\kappa}\). At each root the remaining singular part is bounded by a constant times \(|1-w/w_i|^{1-\Re\kappa}\); the other subtracted models are analytic there. A circle at distance \(|w_i|/n\) and the radial sides give error \(O(n^{\Re\kappa-2}|w_i|^{-n})\): on a side at scaled distance \(t\ge1/n\) integrate \(t^{1-\Re\kappa}(1+t)^{-n-1}\), and on the small circle use its length. The fixed outer contour is exponentially smaller. At positive integer exponents the jumps vanish and the circle estimates still apply. These bounds hold on sufficiently small complex parameter neighborhoods as well, using bounded imaginary exponents and the same separated roots. The gamma ratio implies \(|d_n(\kappa)|\asymp n^{\Re\kappa-1}\) there. In the \(1/n\)-scaled parameter charts below the normalized holomorphic errors are consequently \(O(1/n)\) on slightly larger complex bidisks, which controls their fixed derivatives by Cauchy's estimates. No growth condition uniform as \(I\to\infty\) is needed.

## One transverse fold in each phase period

Let \(A=C_0\), \(D_1=2|C_+|\), \(\psi=\arg C_+\) on the crossing, with a smooth determination on \(J\). At a fixed \(\eta\) the two local variables are the mark displacement \(u=n(\lambda-\lambda_*(\eta))\) and the phase \(\phi=n\Theta_*(\eta)-\psi(\eta)\) modulo \(2\pi\). After multiplication by \(e^{nM}/d_n(\kappa)\), the limiting local function and its mark derivative are
\[
        F(u,\phi)= A e^{\ell u}+D_1\cos(\phi+hu),\qquad F_u .
\]
Every such function has a transverse double zero. Take the unique phase \(p\) modulo \(2\pi\) with
\[
   \cos p=-|h|/\sqrt{\ell^2+h^2},\qquad
   \sin p=\operatorname{sgn}(h)\ell/\sqrt{\ell^2+h^2}.
\]
Set \(u_* =\ell^{-1}\log(D_1|h|/[A\sqrt{\ell^2+h^2}])\), \(\phi_*=p-hu_*\). Then \(F=F_u=0\), \(F_{uu}=(\ell^2+h^2)A e^{\ell u_*}>0\) and \(F_\phi=-D_1\sin p\ne0\). All these choices can be made smooth on \(J\). In particular they and their fixed derivatives are bounded there even when \(|h|\) is very small.

For each integer \(k\) with a solution in an interior subinterval \(J'\subset J\), define \(\eta_{n,k}\) by
\[
       n\Theta_*(\eta_{n,k})-\psi(\eta_{n,k})-\phi_*(\eta_{n,k})=2\pi k .
\]
The left side is strictly decreasing for large \(n\). The number of such integers is \(n|\Theta_*(\sup J')-\Theta_*(\inf J')|/(2\pi)+O(1)\). Use the phase excess \(v=n\Theta_*(\eta)-\psi(\eta)-\phi_*(\eta)-2\pi k\) as the second chart coordinate, taking \(|v|\) less than a fixed number below \(\pi\). Its inverse exists near zero and \(\eta=\eta_{n,k}+O(1/n)\), uniformly in these periods, also on smaller complex neighborhoods by the analytic inverse and \(\Theta_*'\ne0\). In this chart (2) gives convergence, uniformly with fixed derivatives on bounded \(u,v\)-sets, to the function with parameters frozen at \(\eta_{n,k}\),
\[
                F(u,\phi_*(\eta_{n,k})+v).
\]
Indeed expanding the exponents in \(\lambda-\lambda_*\) gives \(\ell u\) and \(hu\) to error \(O(1/n)\); the coefficients and \(\phi_*\) vary by \(O(1/n)\). Holomorphic extensions of absolute amplitudes and phases here use \(C_+,C_-\) and their local logarithms, as for \(M,\Theta\).

The map consisting of the normalized coefficient and its \(u\)-derivative therefore has a real zero near \((u_*(\eta_{n,k}),0)\): the limiting Jacobian determinant is \(-F_\phi F_{uu}\ne0\), bounded away from zero on the fixed compact interval. This follows from the inverse function theorem with a small \(C^1\) perturbation, or from degree on a small disk and uniform invertibility there. The exact second mark derivative and the exact phase derivative remain nonzero. The \(v\)-windows of radius less than \(\pi\) about the different integers are disjoint in the actual shape coordinate, giving distinct parameters. The mark tends to \(s_\kappa\lambda_*(\eta)<0\) on these windows. Changing from \((u,v)\) to the physical mark and shape preserves transversality: the mark derivative is zero at the fold, the normalization is nonzero and \(X'(\eta)>0\).

Finally \(F_{uu}>0\), and the derivative in increasing physical shape has the sign of \(F_\phi\Theta_*'\), namely the sign of \(h\). Thus the local pair becomes nonreal when \(h>0\), and becomes real again when \(h<0\). Formula (1) supplies arbitrarily many successive shape bands with either choice of sign. This is a count of actual double-root parameters, in addition to the [global lower bound for discriminant multiplicity](linear-collision-growth.md).

## Counting measure and strength of the splitting

The [fixed-width tube proof](../verification/distinct-folds-review.md) also counts every real-mark collision in \(|\lambda-\lambda_*(\eta)|\le\delta_J\), for a fixed \(\delta_J>0\). If \(n(M-\log w_0)\) is large positive the real branch dominates; if it is large negative, a real zero has sine phase bounded away from zero and the normalized mark derivative has magnitude at least \(c_J n\). The remaining bounded \(u\)-strip contains a unique frozen double zero modulo \(2\pi\). Uniform \(C^1\) convergence of the two-equation map gives uniqueness and an \(O_J(n^{-1})\) displacement in the \((u,v)\) chart. Thus for every interior \([a',d']\subset J\), the number of actual folds in this tube is
\[
       \frac n{2\pi}\,|\Theta_*(d')-\Theta_*(a')|+O_J(1).
\]
Their limiting counting measure divided by \(n\), in \((\eta,u)\), is the image of \(|\Theta_*'|\,d\eta/(2\pi)\) on the graph \(u=u_*(\eta)\). In physical shape the density is divided by \(X'(\eta)\). If \(\widehat\eta\) denotes an exact fold near the predicted center \(\eta_{n,k}\), then \(\widehat\eta=\eta_{n,k}+O_J(n^{-2})\), and its mark is \(\lambda_*(\widehat\eta)+u_*(\widehat\eta)/n+O_J(n^{-2})\). Successive shapes measured in the \(\eta\) variable are spaced by \(2\pi/(n|\Theta_*'(\widehat\eta)|)+O_J(n^{-2})\).

The curvature of the physical collision can also be read off the frozen solution. Write \(R(t,\kappa)\) for the actual row in its physical mark \(t=s_\kappa\lambda\), so that \(R=R_t=0\) at the fold. Uniformly on any compact interior subinterval of the band, its physical derivative ratio satisfies
\[
 n\,\frac{R_\kappa}{R_{tt}}
   =-\frac{s_\kappa^2}{X'(\eta)}
         \frac{\Theta_*'(\eta)\ell}{h(\ell^2+h^2)}
           +O_J(n^{-1}).                                                \tag{3}
\]
Indeed \(\partial_t=(n/s_\kappa)\partial_u\). In \(\partial_\kappa\) the term involving \(\partial_\kappa u\) vanishes at the double root, leaving \(X'(\eta)^{-1}(n\Theta_*'+O_J(1))\partial_v\). All derivatives of the nonvanishing normalization also drop out of this quotient there. At the model fold,
\(F_\phi/F_{uu}=-\ell/[h(\ell^2+h^2)]\). The \(C^2\) error \(O_J(n^{-1})\) and the already established position estimate give (3). For each fixed row, the marked pair has leading local splitting
\[
 (t-t_{\mathrm f})^2\ \sim\
        -2\,\frac{R_\kappa}{R_{tt}}\,(\kappa-\kappa_{\mathrm f}).
\]
This last limit takes \(\kappa\) to its own finite-row fold. Formula (3) subsequently gives the large-row coefficient of that local expansion.
