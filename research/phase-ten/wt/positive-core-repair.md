# A sharp-size subdoubling WT repair at the original core radius

For \(B=1599/800\) and every sufficiently large \(a\), the canonical mass-normalized cutoff \(b_a\) has a bounded, even, mass-one WT repair \(V_a\) of exact energy \(4/3\) satisfying
\[
 \operatorname{rad}(V_a)\le Ba+o(1),\qquad
 \|V_a-b_a\|_1+\|V_a-b_a\|_2=O(\delta_a),\qquad
 V_a*V_a\ge0,\quad \delta_a=a^{-3/2}e^{-\rho a}.
\]
Its autocorrelation error is \(\varepsilon\asymp\delta_a\); its exterior first moment and best complete product excess are \(T\asymp\inf\Delta\asymp a\delta_a\). A compact deterministic symmetric table satisfies both covers and realizes the upper order with declared radius \(O(a)\). Equivalently, at each sufficiently large actual radius bound \(R\) this construction realizes
\[
 \varepsilon\asymp R^{-3/2}e^{-\rho R/B},\qquad
 T\asymp\inf\Delta\asymp R^{-1/2}e^{-\rho R/B}.
\]
The negative cutoff dip gives a matching lower bound on the size of the change in \(L^2\), with arbitrary support for the competitor. The exponents just displayed describe the constructed windows.

## A core with a one-sided defect

Let \(\alpha=\rho-1/1000\). Choose a nonnegative even smooth convex \(\Phi\) with \(|\Phi'|\le\alpha\), affine with slope \(\alpha\) on a positive half-line, and \(\|\Phi''\|_\infty\) sufficiently small. One may start with an even convex smoothing of the absolute value, then use \(\alpha L\Phi_0(\cdot/L)\), taking \(L\) large and fixed. Write \(f=e^{-\Phi}\). Then \(c_1e^{-\alpha|x|}\le f(x)\le c_2e^{-\alpha|x|}\), and
\[
              (W*f)(x)\ge c_3 f(x),\qquad
              (|W|*f)(x)\le C f(x) \qquad(x\in\mathbb R).              \tag{1}
\]
Indeed \(f(x-t)/f(x)\le e^{\alpha|t|}\), and the canonical root has finite \(L^1\) norm with this weight. Its Laplace transform on \([-\alpha,\alpha]\) has a positive minimum, since its square is the strictly positive Laplace transform of \(A\). Truncate the weighted absolute tail where it is smaller than one eighth of that minimum. On the remaining fixed interval in \(t\), Taylor compares \(f(x-t)/f(x)\) uniformly to \(e^{\Phi'(x)t}\), with multiplicative error at most \(\exp(\|\Phi''\|_\infty t^2/2)-1\). Taking sufficiently small curvature proves the first estimate. The second follows directly from the log-Lipschitz bound.

Use the raw cutoff \(w_a=W\mathbf1_{[-a,a]}\), with removed tail \(T_a=W-w_a\). Let \(U_a(t)=f(t-a)+f(t+a)\). The canonical tail bound gives \(|T_a(t)|\le C_0\delta_a U_a(t)\) on the whole line: at \(t=a+s\ge a\) use \(e^{-\rho s}(1+s/a)^{-3/2}\le e^{-\alpha s}\), then reflect. Fix a sufficiently large \(K_0\), and form an auxiliary noncompact window
\[
       J_\infty=w_a+K_0\delta_a U_a,\qquad
       D_\infty=J_\infty-W=K_0\delta_a U_a-T_a .
\]
Now \(D_\infty\ge0\) pointwise and \(\|D_\infty\|_1+\|D_\infty\|_2=O(\delta_a)\). Also \(W*T_a\) has absolute value at most \(C\delta_a U_a\) by (1). Expanding at \(W\) yields the second one-sided estimate
\[
              J_\infty*J_\infty
                =A+2K_0\delta_a W*U_a-2W*T_a+D_\infty*D_\infty
                \ge A+c\delta_a U_a .                                  \tag{2}
\]
The two positivity estimates serve different ranges of the compact-window proof.

Put \(u_c=1+1/40\) and truncate the added peaks to
\[
                     J_0=w_a+K_0\delta_a U_a\mathbf1_{[-u_ca,u_ca]}.
\]
The omitted part has each of its \(L^1,L^2\) norms \(O(\delta_a e^{-\alpha a/40})\), by the fixed exponential tails of \(f\). The positive tilted absolute variation of \(J_0\) is
\[
                     O(1)+O(\operatorname{poly}(a)e^{a/40000}).       \tag{3}
\]
In fact on \(a\le t\le u_c a\) the unweighted peak at \(a\) times \(e^{\rho t}\) costs at most \(C a^{-3/2}e^{(\rho-\alpha)(t-a)}\); up to \(a\) it costs a bounded integral. The reflected peak obeys the same upper bound. The raw cutoff has uniformly bounded tilt.

## The wide-cut correction for this core

Apply the [two real node lists](wide-cut-interpolation.md) to the actual core \(J_0\), with the same \(N=\lfloor a/50\rfloor\), nodes, contour, and bump radius \(e^{-6N}\). With \(C_a=J_0+E_a\) the results are still
\[
 \|E_a\|_1+\|E_a\|_2\le e^{-(\rho+3/100)a},\qquad
 \int e^{\rho t}|C_a(t)|dt\le C e^{a/10},\qquad
 |W*C_a(\xi a)|\le e^{-(\rho\xi+9/1000)a}\quad(\xi\ge13/8).          \tag{4}
\]
Here are the changes in the estimates. Retained source coordinates now obey \(10/21\le h\le (2-u_c)^{-1}=40/39\), strictly below every node \(h_j\ge10/9\). Thus \(|h-h_j|=h_j-h\), and the original \(5/8\) bound for each contour factor still holds. The discarded region \(t<-a/10\) of the raw cutoff still has exponentially small tilted variation \(O(e^{-\rho a/5})\). The additional peaks there cost at most \(O(\delta_a)\) by their unweighted mass. All estimates linear in the retained core norm acquire the factor from (3), which is at most \(e^{a/30000}\) for sufficiently large \(a\). For the contour error the resulting decay exponent is at least \((6/13)/50-1/30000>9/1000\). For the new tilted variation use \(\log120<4.9\), so \((\log120)/50+1/30000<1/10\). The smoothed physical norms retain the required margin because \((\log120+3)/50+1/30000<0.16\) and \(\rho/10>0.2\). The pulse approximation has exponent \((6-\log120)/50-1/30000>9/1000\). The upper line uses the tilt bound just proved and hence its previous \(1/24\) margin. Reflection, the unweighted negative tail, and the conjugate frequency introduce no additional rate loss. This proves (4) for the actual source.

We can consequently write
\[
         C_a-W=D_\infty+Z_a,\qquad
         \|Z_a\|_1+\|Z_a\|_2= O(e^{-(\rho+1/50)a}).                   \tag{5}
\]
Indeed \(Z_a=J_0-J_\infty+E_a\), and \(\alpha/40>1/50\). By (2), (5) and Cauchy–Schwarz the compact core has \(C_a*C_a\ge A+c\delta_a U_a-O(e^{-(\rho+1/50)a})\). In addition \(D_\infty\ge0\) gives the global inequalities
\[
 \begin{split}
 (C_a-W)*(C_a-W)&\ge-O(\delta_a e^{-(\rho+1/50)a}),\\
 C_a*P_a&\ge W*P_a-O(e^{-(\rho+1/50)a}/a),
 \end{split}                                                           \tag{6}
\]
where \(P_a\) is the nonnegative Gaussian shoulder of supremum \(O(1/a)\). These one-sided estimates remove the former power loss at the critical lag.

## Full lag comparison with \(p=\delta_a\)

Use \(H=5/4,\ d=1/800,\ B=2-d,\ v=(B-H)^2/(2(\rho+d))\), and the Gaussian \(G_a\), its cutoff \(P_a\), and exponents \(I,D\) from the [Gaussian construction](subdoubling-gaussian-window.md). Set \(J=C_a+pP_a\), \(p=\delta_a\). Its mixed term obeys on the whole line
\[
 C_a*P_a \ \ge\ W*G_a-O\big(e^{-(\rho+1/50)a}/a+e^{-(\rho+d)a}\big).
 \tag{7}
\]
This follows from (6) and \(\|G_a-P_a\|_\infty\le C e^{-(\rho+d)a}\). The Gaussian lemma gives \(W*G_a\ge-C e^{-18va}\) globally and
\[
      (W*G_a)(\xi a)\ge c a^{-3/2}e^{-I(\xi)a}-C e^{-18va}
                          \qquad(0\le\xi\le2).
\]
Since \(18v>\rho+1/10\), the errors here multiplied by \(p\), and the first error in (6), are \(o(p^2a^{-3})\) on the entire line. For \(0\le\xi\le2H\) the positive term \(p^2(P_a*P_a)(\xi a)\ge c p^2a^{-3}\) absorbs them.

On \(0\le\xi\le H\), the positive lower bound \(p(W*G_a)\gg p a^{-3/2}\) absorbs the term \(O(e^{-(\rho+1/50)a})\) in the lower estimate for \(C_a*C_a\) following (5). By (2) a term \(c\delta_a U_a\) remains. In particular \(J*J(x)\gg\delta_a\) for \(a\le x\le a+1\).

On \(H\le\xi\le2H\), expand \(C_a*C_a=2W*C_a-A+(C_a-W)*(C_a-W)\). The compact ramp vanishes there. For \(H\le\xi\le13/8\), the distance to the support of \(C_a\) is at least \((H-6/5)a\), so (4) gives the coarse bound \(O(e^{-a(\rho\xi-1/10)})\) on \(W*C_a\). With \(I_0\) evaluated at \(d=0\),
\[
  \rho(\xi-1)-I_0(\xi)\ge(\rho/3)(2-\xi)\ge1/4,\qquad
                     I(\xi)-I_0(\xi)\le7/800.
\]
Thus the positive mixed term of exponential rate \(\rho+I(\xi)\) absorbs the coarse bound. Between \(13/8\) and 2 the last bound of (4) leaves the uniform margin \(9/1000-7/800>0\). For \(2\le\xi\le2H\) the same cut bound is exponentially smaller than \(p^2a^{-3}\). All remaining errors were absorbed in (6)–(7).

On \(2H\le\xi\le B+6/5\), \(C_a*C_a=0\) by support. In \(C_a*P_a\) the term coming from the added, truncated \(U_a\) is nonnegative. The raw cutoff satisfies \(\int e^{\rho t}|w_a(t)|dt=O(1)\), so the original Gaussian Legendre bound for \(w_a*P_a\) applies. It beats \(p(P_a*P_a)\) by the positive margin of the concave function \(\rho(\xi-H)-v\rho^2/2-\rho-D(\xi)\) on \([5/2,16/5]\). The term \(E_a*P_a\) has margin at least \(3/100\), because \(I(\xi-6/5)\ge2D(\xi)\). These strict exponential comparisons absorb the factor \(a^{-3/2}\) in \(p\). Beyond \(B+6/5\) only \(p^2P_a*P_a\) remains. This proves \(J*J\ge0\) on the line.

Finally \(\|J-W\|_1+\|J-W\|_2=O(\delta_a)\). Normalize its mass, smooth by an even nonnegative compact probability of radius at most \(\delta_a\), chosen to change these norms by \(O(\delta_a)\), then use the mass-preserving energy dilation of factor \(1+O(\delta_a)\). These operations preserve nonnegative square; the latter two move the endpoints of \([a,a+1]\) by \(o(1)\). Thus the normalized square still has mass at least \(c\delta_a\) on an interval of fixed positive length at distance \(a+O(1)\). Its radius bound is \(Ba+O(a\delta_a)+O(\delta_a)\). Dilation is Lipschitz on \(W\) in both norms as in the [earlier repair](optimal-cutoff-repair.md), so the distance from \(V_a\) to \(W\), and to \(b_a\), is \(O(\delta_a)\). The persistent interval gives \(\varepsilon\gg\delta_a,\ T\gg a\delta_a\); the upper bounds follow from the two norms and compact support. The [complete table theorem](../../phase-nine/wt/moment-cost.md) at \(q=\lceil\log_2(1/\delta_a)\rceil\) gives both covers, actual cost \(O(a\delta_a)\), and \(4T/3\) as lower bound for every table. Set \(a=(R-1)/B\) to obtain the stated prescribed-radius orders.
