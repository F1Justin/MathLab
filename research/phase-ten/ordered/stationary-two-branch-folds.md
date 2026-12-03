# A second family of Gamma collisions on the two-branch side

Fix \(j\ge6\), \(m=j-1\), \(\zeta=e^{2\pi i/m}\), \(b=1-\Re\zeta\), \(q=\Im\zeta\). Write \(X(w)=\sum_{a=1}^m w^a/a!\), \(Y=e^w-1-X\), \(X(\eta)=\kappa\), \(t=s_\kappa\lambda\), \(s_\kappa=X'(\eta)e^{-\eta}\). There are arbitrarily large disjoint compact intervals of finite shapes in which every sufficiently large row has linearly many distinct transverse **recoveries** of real negative root pairs in a local mark tube. Exactly two conjugate singularities of the generating function dominate throughout each tube. Their phase has a strict minimum as a function of the real mark. These collisions have their own density and a nonvanishing limiting value of \(R_\kappa/R_{tt}\); at the [three-branch folds](linearly-many-distinct-folds.md) that ratio was of order \(n^{-1}\).

## Creation of stationary phase curves

Let \(\lambda_0=-be^{-b}\). Choose a fixed closed mark interval \(L\) just to the left of \(\lambda_0\), of positive length, contained in \((-e^{-1},\lambda_0)\). Choose it sufficiently close that the real simple Lambert branch and the two polynomial branches are the only candidates for least modulus as in the [three-root analysis](linearly-many-distinct-folds.md). On \(L\) the Lambert radial offset is strictly larger than \(b\), since its principal real offset \(z\) solves \(-ze^{-z}=\lambda\), \(b<z<1\). Thus for all sufficiently large \(\eta\) the conjugate polynomial branches \(w_\pm\) are the only dominant roots. This remains true on a real open neighborhood of \(L\). Use \(\Theta=\Im\log w_+\) at real marks and set
\[
       L_1=\partial_\lambda\log w_+
         =-\frac{s_\kappa Y(w_+)}{w_+g},\qquad
       g=X'(w_+)+s_\kappa\lambda Y'(w_+),\qquad h=\Im L_1.
\]
By the simple-root formula, differentiation once more gives the **exact** identity
\[
 \partial_\lambda L_1
   =L_1^2\left(2w_+\frac{Y'(w_+)}{Y(w_+)}-1
                  -w_+\frac{X''(w_+)+s_\kappa\lambda Y''(w_+)}{g}\right).
                                                                    \tag{1}
\]
Here \(w_+=(\eta+1)\zeta-1+O(\eta^{-1})\); the perturbation of the corresponding polynomial root is \(O(e^{-b\eta})\). Uniformly on the chosen mark interval,
\[
 L_1=-\eta^{-1}e^{(\zeta-1)(\eta+1)}(1+O(\eta^{-1})),\qquad
 \partial_\eta\Theta=-q/\eta^2+O(\eta^{-3}).
\]
The relative error in the first expansion has \(\eta\)-derivative \(O(1/\eta)\): the same polynomial-root expansions hold on fixed small complex \(\eta\)-disks and the exponentially small perturbation there is controlled by the implicit equation. The second formula differentiates the convergent algebraic expansion of the unperturbed phase and then its exponentially small perturbation. Also \(Y'/Y=1+O(\eta^m e^{-\eta\Re\zeta})\) and \(w_+(X''+s_\kappa\lambda Y'')/g=O_j(1)\), since \(\Re\zeta>0\). At a zero of \(h\), \(L_1\) is real and nonzero and (1) gives
\[
              a:=\partial_\lambda h=(2q\eta+O(1))\,L_1^2>0.          \tag{2}
\]
In particular every stationary point in this range is a strict minimum of the phase.

For every sufficiently large positive integer \(l\), write \(T_l=l\pi/q-1\), \(E_l=e^{-b(T_l+1)}\). At every \(\lambda\in L\) there is precisely one solution \(h=0\) near \(T_l\),
\[
 \eta_l(\lambda)=T_l+O(1/T_l),\qquad
 \frac{d\eta_l}{d\lambda}=2(-1)^l E_l(1+O(1/T_l)).                  \tag{3}
\]
Indeed after division of \(-h\) by \(e^{-b(\eta+1)}/\eta\), both the function and its first derivative differ from \(\sin(q(\eta+1))\) and \(q\cos(q(\eta+1))\) by \(O(1/\eta)\). This gives existence and uniqueness in a fixed small neighborhood of \(T_l\). On that curve \(h_\eta=-(-1)^l q E_l/T_l(1+O(1/T_l))\) and \(a=(2q/T_l)E_l^2(1+O(1/T_l))\). Equation (3) follows. Invert the monotone curve and write \(\lambda_s(\eta)\) for its stationary mark and \(\Theta_s(\eta)=\Theta(\lambda_s(\eta),\eta)\). Its derivative \(\Theta_s'=\partial_\eta\Theta<0\). The \(\eta\)-length of the shape band is \(2|L|E_l(1+O(1/T_l))\). In the row asymptotics below \(l\) and an interior compact part of that band are fixed first.

## Counting every recovery in the mark tube

On a fixed sufficiently narrow tube \(|\lambda-\lambda_s(\eta)|\le\delta_l\) about a compact interior shape subinterval, both conjugate roots are simple, they are separated from all others, and \(\Theta_{\lambda\lambda}\) is bounded below by a positive constant by (2). With \(M=(\log w_++\log w_-)/2\), \(D=1-(X+tY)/\kappa\), the actual row divided by \(n!\) is \([w^n]D^{-\kappa}\). There are real analytic phases \(\psi_n=\psi+O_l(n^{-1})\), with this error also for every fixed derivative, such that after multiplication by a positive analytic factor the row \(H_n\) satisfies on this real tube
\[
 H_n=\cos p_n+\epsilon_n,\qquad p_n=n\Theta-\psi_n,\qquad
  |\partial^\alpha\epsilon_n|=O_l(n^{|\alpha|-4})\quad (|\alpha|\le3). \tag{4}
\]
Here \(\psi=\arg C_+\) is the leading singular-amplitude phase. To obtain (4) use the same cut contours as in the [three-root transfer](linearly-many-distinct-folds.md), retaining the first four local terms \(C_{\pm,r}(1-w/w_\pm)^{r-\kappa}\), \(0\le r\le3\), at each simple root. Take \(l\) large enough that \(\kappa>5\). After normalization by \(e^{nM}/d_n(\kappa)\), \(d_n(\kappa)=(\kappa)_n/n!\), the upper effective amplitude is
\[
 C_{+,n}=\sum_{r=0}^3 C_{+,r}\prod_{a=1}^{r}\frac{\kappa-a}{n+\kappa-a}.
\]
The lower amplitude is its conjugate, so divide further by \(2|C_{+,n}|>0\) and take \(\psi_n=\arg C_{+,n}\). Choose real analytic logarithms through a small tube and holomorphic extensions using both branches. The residual at a cut has local singular order \(4-\Re\kappa\); integration at distance \(1/n\) gives normalized error \(O_l(n^{-4})\). Analytic terms from the other local models have zero contribution around the corresponding local cut, or can be estimated directly here as \(\Re\kappa>5\). All remaining fixed-radius contour contributions are exponentially smaller. The bound holds also on complex parameter disks of radius \(c/n\) about real points, as the relative two exponential moduli then stay bounded. Cauchy gives the derivative bounds in (4).

The phase \(p_n\) has a unique stationary mark \(\lambda_{s,n}(\eta)\) in this tube, by strict curvature and the opposite derivative signs at its two edges. It satisfies
\[
 \lambda_{s,n}=\lambda_s+\frac{\psi_\lambda(\lambda_s,\eta)}{n a}
                            +O_l(n^{-2}).
\]
The phase there, \(P_n(\eta)=p_n(\lambda_{s,n}(\eta),\eta)\), has \(P_n'=n\Theta_s'+O_l(1)<0\). For each interior center \(P_n(\eta)=(k+1/2)\pi\), take the local chart \(v=P_n(\eta)-(k+1/2)\pi,\ \xi=\sqrt n(\lambda-\lambda_{s,n}(\eta))\). After an overall sign, on bounded real charts the function and its first two derivatives converge to
\(\sin(v+a\xi^2/2)\), with \(a\) frozen at the center, uniformly over these periods. This follows by Taylor expansion of the analytic phases; the derivative estimates in (4), or Cauchy on the scaled phase after taking additional cut terms when needed, give the same limit for the residual. For example (4) gives \(\epsilon_{\xi\xi}=O_l(n^{-3})\), and the chart derivatives in \(v\) introduce factors \(O_l(n^{-1})\). The system consisting of the function and its mark derivative has invertible Jacobian at \((0,0)\). On a uniformly small convex neighborhood its derivative composed with the central inverse is within \(1/2\) of the identity, giving uniqueness and existence under the indicated small perturbation.

Conversely, at every actual real-mark multiple root, (4) first gives \(|\cos p_n|=O_l(n^{-4})\) and hence \(|\sin p_n|>1/2\). Its mark derivative then gives \(p_{n,\lambda}=O_l(n^{-3})\). As \(p_{n,\lambda\lambda}\ge c_l n\), this forces \(\lambda=\lambda_{s,n}+O_l(n^{-4})\), and hence \(P_n=(k+1/2)\pi+O_l(n^{-4})\). These bounds place every multiple root in one of the uniqueness charts. In an interior interval \([a_1,a_2]\) there are exactly
\[
      \frac{n}{\pi}\,|\Theta_s(a_2)-\Theta_s(a_1)|+O_l(1)           \tag{5}
\]
such roots, all transverse doubles at distinct physical shapes. The density per unit \(\eta\), after division by \(n\), is \(|\Theta_s'|/\pi\). Under parametrization by \(\lambda\in L\) this is
\((2q/\pi)E_l T_l^{-2}(1+O(1/T_l))\,|d\lambda|\). In particular the frequency of these recoveries has a strictly positive coefficient even on each of the arbitrarily narrow fixed bands in (3).

Finally \(H_{n,\eta}=-\sin(p_n)(n\Theta_s'+O_l(1))\) and \(H_{n,\lambda\lambda}=-\sin(p_n)(na+O_l(1))\) at an actual fold. The change of mark with shape disappears from the derivative quotient there since \(H_{n,\lambda}=0\). In the true row coordinates one obtains
\[
      \frac{R_\kappa}{R_{tt}}
        =\frac{s_\kappa^2}{X'(\eta)}\,\frac{\Theta_s'}{a}
                 +O_l(n^{-1})<0
\]
for all sufficiently large rows in the fixed band. Thus increasing \(\kappa\) always recovers the indicated pair. The local square-root splitting coefficient tends to a positive finite limit in each fixed band. Further collision marks elsewhere in the same row are allowed.
