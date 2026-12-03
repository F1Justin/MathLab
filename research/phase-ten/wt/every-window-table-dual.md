# Exact optimal table cost for every compact WT window

Fix a bounded real even window \(V\), supported on \([-r,r]\), of mass one and energy \(4/3\), and suppose \(C=V*V\ge0\) pointwise. Let \(\Delta_{\rm tab}(V)\) be the infimum of \(\alpha\beta-8/9\) over all complete finite WT tables for this **fixed actual window**, with unrestricted declared table radius. The renewal measure \(K=\delta_0+q(s)\mathbf1_{s>0}ds\) has \(1\le q\le e\) and \(q(s)=2+O(2^{-s})\). Set
\[
 H_C=K*(C-A)/2,\quad D_C=\int_1^\infty C(s)K([0,s-1])\,ds,\qquad
 L_\lambda(C)=-\iint C(s-t)\,d\lambda(s)d\lambda(t)-2\int H_C\,d\lambda .
\]
Then
\[
 \boxed{\displaystyle
  \Delta_{\rm tab}(V)
   =\tfrac43D_C+\tfrac83
    \sup_{\substack{\lambda\ {\rm compact\ real\ measure\ on}\ [0,\infty)\\
                                   K+2\lambda\ge0}} L_\lambda(C).}       \tag{1}
\]
Real zeros of the window transform and smoothness of the actual autocorrelation play no role. The affine supremum in (1) depends on the window through \(C\) alone. It admits a countable family of tests, and its increasing integer-horizon values converge to the exact optimum. For every finite horizon the positive dual measure attaining that horizon's value is unique and lives on the zero set of its optimal half-line cover surplus.

## From a finite table to the half-line problem and back

Work on the centered real line. Let \(\Omega=K*V/2\), define \(d=P-\Omega\) for a shoulder \(P\), and put \(F=V*d+H_C\) on \([0,\infty)\). Then \(F=V*P-1\) on this half-line. The normalized two-shoulder identity and mean/reflection reduction give
\[
  \Delta_{\rm tab}(V)\ \ge\ \tfrac43D_C+\tfrac83 J_\infty,\qquad
 J_\infty=\inf_{\substack{d\in L^2(\mathbb R)\\F(s)\ge0,\ s\ge0}}
                    \left(\|d\|_2^2+\int_{[0,\infty)}F\,dK\right).      \tag{2}
\]
The convolution \(V*d\) is continuous by translation continuity in \(L^2\). The function \(H_C\) is bounded and continuous by the atom, the bounded renewal density and translation continuity of \(C\in L^1\cap C_0\). An example with finite objective comes from \(P=\mathbf1_{[-r,\infty)}\). Its cover equals one on the whole half-line, \(\Omega=0\) on \((-\infty,-r)\), and \(\Omega(s)=1+O_V(2^{-s})\) for \(s>r\), so \(d=P-\Omega\in L^2\).

In fact there is equality in (2). Take any feasible \(d\) of finite objective. Restrict it to \([-r,\infty)\), which leaves \(F\) unchanged and can decrease its norm. For \(t>4r+1\), set \(P_t=P\) up to \(t\) and \(P_t=1\) above \(t\). The \(L^2\) norm of \(P_t-P\) is a number \(e_t\to0\), by \(d\in L^2\) and the exponential tail of \(\Omega-1\). On \([0,t-r]\) the cover is unchanged, and on \([t+r,\infty)\) the new cover equals one. Its possible deficit on \([t-r,t+r]\) is at most \(\|V\|_2e_t\).

Truncate the values of \(P_t\) on \([-r,t]\) to a finite interval so the resulting bounded profile differs from \(P_t\) in \(L^2\) by at most \(\delta_t=(1+t)^{-2}\). This introduces at most \(\|V\|_2\delta_t\) of extra cover deficit, supported in \([0,t+r]\). For every compact interval \(I\) the extra shoulder \(V*\mathbf1_I\) is bounded, has \(L^2\) norm at most \(\|V\|_1\sqrt{|I|}\), and its extra cover is \(C*\mathbf1_I\ge0\). That cover is identically one at each point at distance at least \(2r\) from both endpoints inside \(I\), since \(C\) has mass one and support in \([-2r,2r]\). Therefore add
\[
 \|V\|_2 e_t\,V*\mathbf1_{[t-3r,t+3r]}+
 \|V\|_2\delta_t\,V*\mathbf1_{[-2r,t+3r]} .
\]
The resulting cover is at least one everywhere on \([0,\infty)\). The \(L^2\) cost of these additions tends to zero because the first length is fixed and \(\delta_t\sqrt{t+5r}\to0\). Their \(K\)-integrals of cover are \(O_V(e_t+t\delta_t)\), by \(0\le C*\mathbf1_I\le1\) and the bound \(e|I|\) for its integral against the renewal density. The original \(F\) is integrable against \(K\). Its omitted tail thus tends to zero, and the absolute cover-integral change on the transition interval and after value truncation is \(O_V(e_t+t\delta_t)\). The final residual norm tends to that of the restricted \(d\).

This bounded profile is constant at both ends of a finite interval. Choose a declared radius large enough to contain the fixed window and its entire transition, and place its two reflected copies at the ends of the ordinary symmetric table. The two covers hold, and the actual-budget slack identity is an equality. This proves the matching upper bound in (2) for any prescribed \(d\), hence for the infimum. In this step \(r\) is fixed and the transition at \(t\) has width exactly \(2r\) before correction. No decay assumption on the tail of \(d\) beyond \(L^2\) is needed.

## Finite-horizon duality

For an integer \(M\ge1\), define \(J_M\) by the expression in (2) with only the constraints and cover integral on \([0,M]\). Since each extra constrained integrand is nonnegative, \(J_M\) increases and is bounded by \(J_\infty\). Each horizon has a unique minimizing \(d_M\) by strict convexity, the weak closedness of its point evaluations, and the norm bound for any sequence of nearly minimizing feasible points. Indeed its objective is at least the squared norm on the feasible set. The affine integral is weakly continuous there, being a bounded linear functional plus a constant.

There is a strict uniform feasible margin on \([0,M]\). Take \(d=c\,V*\mathbf1_{[-2r,M+2r]}\). Its term \(V*d\) equals \(c\) throughout the interval. Taking \(c>1+\|H_C\|_\infty\) places the cover strictly in the interior of the positive cone of \(C[0,M]\). Convex separation, equivalently finite-horizon Slater duality for this continuous affine map from \(L^2\) into \(C[0,M]\), gives a positive finite measure \(\nu\) on \([0,M]\) as Lagrange multiplier and no duality gap. For an explicit justification, in \(C[0,M]\times\mathbb R\) consider the open convex set of pairs \((u,t)\) for which some \(d\) has \(u<F_d\) strictly everywhere and \(t>\|d\|_2^2+\int_0^M F_d\,dK\), counting the endpoint atom. Its boundary contains \((0,J_M)\), since convexly mixing the minimizer with the strict point approximates its value with strict margin. Separate this point from the open set. The unbounded downward directions in \(u\) and upward direction in \(t\) give separator \((-\nu,c_0)\) with \(\nu\ge0,c_0\ge0\). If \(c_0=0\), the strict point with \(u\) a positive constant forces \(\nu=0\), impossible for a separator. Normalize \(c_0=1\) and take boundary limits in \(u,t\). The resulting inequality is the usual multiplier relation for all \(d\).

Put \(K_M=K|_{[0,M]}\) and \(\lambda=(\nu-K_M)/2\). On minimizing the unconstrained Lagrangian,
\[
 \inf_{d\in L^2}
   \left[\|d\|_2^2+\int_{[0,M]}(V*d+H_C)\,d(K_M-\nu)\right]
    =-\|V*\lambda\|_2^2-2\int H_C\,d\lambda=L_\lambda(C).             \tag{3}
\]
The evenness and real values of \(V\) give \(\|V*\lambda\|_2^2=\iint C(s-t)d\lambda(s)d\lambda(t)\). Complementarity follows by evaluating the multiplier identity at the feasible minimizer. The quadratic is strictly concave in \(\lambda\), giving uniqueness of \(\nu\). Indeed if \(V*\lambda=0\) for a compactly supported signed difference, its Fourier transform vanishes near zero since \(\widehat V(0)=1\), and analyticity of the compact measure's transform makes the difference zero.

Finally, along a subsequence realizing \(\lim J_M\) the \(d_M\) converge weakly in \(L^2\) to some \(d\), by \(J_M\ge\|d_M\|_2^2\). Each point constraint passes to the limit, as eventually it belongs to the horizon. For each fixed integer \(L\), the objective at \(d\) with integral on \([0,L]\) is at most \(\lim J_M\) by weak continuity of that integral, nonnegativity on \((L,M]\), and lower semicontinuity of the norm. Monotone convergence as \(L\to\infty\) yields \(J_\infty=\lim J_M\), and the full half-line infimum has a unique minimizing residual. Every \(\lambda\) from (3) is supported on \([0,M]\) with \(K+2\lambda\ge0\). Conversely any test in (1) has this form for some integer \(M\). Equations (2) and (3) prove (1).

For fixed integer \(M\), positive measures on \([0,M]\) with rational nonnegative weights at rational nodes are weakly dense among its finite positive measures. In (3), replacing \(\nu\) by such approximants preserves convergence since \(C(s-t)\) and \(H_C(s)\) are continuous on the compact domains and the approximating masses are bounded. Thus it suffices in (1) to use \(\lambda=(\nu-K_M)/2\) over this countable class. This gives finite-frequency-independent lower tests on the actual window. The cost of a single prescribed finite table can exceed the value in (1).
