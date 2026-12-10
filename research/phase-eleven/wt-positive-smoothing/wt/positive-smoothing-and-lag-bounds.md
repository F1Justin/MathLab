# WT repair with positive discrete smoothing and a lag-dependent cut estimate

Let \(W\) be the canonical even ramp root and \(A=W*W\). Write \(y+i\rho\) for its first upper Fourier branch point with positive real part, and write \(\rho_2\) for the next upper branch height. The construction below gives a bounded even mass-one window of energy \(4/3\) with nonnegative square. It keeps the cutoff error of order \(\delta_a=a^{-3/2}e^{-\rho a}\) and the exterior first moment of order \(a\delta_a\). The support radius is \(Ba+o(1)\), where \(B\) satisfies the explicit conditions below. Complete tables satisfying both covers realize the same order \(a\delta_a\) in product excess. [Canonical ramp and normalization](https://hexagonmath.org/2612.00307v1) · [Both covers and the moment bound](../../../phase-nine/wt/moment-cost.md)

## The lag-dependent estimate for the core

Use the [Green interpolation and fixed-width pulses](../../../phase-ten/wt/half-plane-cut-radii.md), with \(1<u_c<u_0<u_1<s\), density supported on \([A_0,C_0]\subset(u_0,u_1)\) and bounded strictly below \(y/(2\pi)\). Set
\[
 G(u)=\int\log\frac{2s-u-v}{|u-v|}\,d\mu(v),\qquad
 g_0=G(-e),\qquad
 J_b=\max\{bu_c,\ \sup_{v\in\operatorname{supp}\mu}(G(v)-g_0+b v)\}.
\]
Here \(e>0\), \(0<b<\rho_2-\rho\), and \(\rho(v-1)>G(v)-g_0\) on the support. Set \(Q(x)\) to the following concave nondecreasing function:
\[
 Q(x)=\min\{g_0-b(s-x)_+,\ \rho e,\ \rho(1+u_0),\ bx-J_b\}.
 \tag{1}
\]
**Lemma.** For any \(H>u_1\) the even core \(C_a\) can be chosen with support radius \(u_1a\) and
\[
 |W*C_a(xa)|\le C_\epsilon e^{-a(\rho x+Q(x)-\epsilon)}
 \qquad(x\ge H) .                                                    \tag{2}
\]
The loss \(\epsilon>0\) may be arbitrarily small. The core keeps the one-sided estimates of the [peaked construction](../../../phase-ten/wt/positive-core-repair.md). In particular \(C_a=J_0+E_a\), where \(\|E_a\|_1+\|E_a\|_2\le e^{-(\rho+\sigma)a}\) for some \(\sigma>0\). There is a decomposition \(C_a-W=D_\infty+Z_a\) with \(D_\infty\ge0\), \(\|D_\infty\|_1+\|D_\infty\|_2=O(\delta_a)\) and \(\|Z_a\|_1+\|Z_a\|_2=O(e^{-(\rho+\sigma')a})\) for some \(\sigma'>0\). The untrimmed peaked core has square at least \(A+c\delta_a U_a\), where \(U_a\) is the pair of fixed peaks translated to \(\pm a\).

For (2), retain the cut integral in the form
\[
 F_x(u)=\int_0^{ba} w^{1/2}D(w/a)
    \left(\int k(t)e^{(\rho-iy+w/a)t}\,dt\right)e^{-w(x-u)}\,dw .
\]
On the closed half-plane \(\operatorname{Re}u\le s\), the bound for \(F_x\) is \(O(a^{3/2}e^{ba(s-x)_+})\). The interpolation error and \(a^{-1}\) times its derivative on the retained core interval \([-e,u_c]\) are bounded by this factor times \(e^{-g_0a+o(a)}\). Physical pulse coefficients use the same real interpolation weights and their derivatives as in the fixed-width construction, independent of \(x\). Taking the peak slope close enough to \(\rho\) makes its extra cost in the retained source norm arbitrarily small. For the omitted left part and the reflected pulses, \(x-u\) has a positive uniform lower bound throughout their integration ranges when \(x\ge H\). There one applies the bounded cut directly and retains, up to \(\epsilon\), the respective gains \(\rho e\) and \(\rho(1+u_0)\).

On the upper line at height \(\rho+b\), a node at \(va\) costs \(e^{a(G(v)-g_0+bv+\epsilon)}\) in tilted absolute variation. The core costs at most \(e^{a(bu_c+\epsilon)}\) by its support and arbitrarily small tilt rate at \(\rho\). There are \(O(a)\) nodes. This bounds the total tilted variation by \(e^{a(J_b+2\epsilon)}\) for large \(a\). The upper horizontal remainder of the branch representation of \(W\) decays at rate \(\rho+b\) for positive arguments bounded away from zero. All arguments are at least \((H-u_1)a\). This gives the fourth rate in (1). Reassigning the arbitrarily small losses proves (2). Each term of the minimum in (1) is concave and nondecreasing. The endpoint comparison below uses this property even for \(H\le x<s\), where the interpolation integral may grow exponentially on the half-plane.

## Positive smoothing through a prescribed radius

Put \(d=\pi/y\). Choose \(v>0\), finitely many \(c_j>0,\nu_j\ge0\), and let \(\mu_j\) be the even probability measure with mass \(c_j/(1+c_j)\) at zero and mass \(1/[2(1+c_j)]\) at each of \(\pm d\). Write
\[
 M_j(z)=\frac{c_j+\cosh(dz)}{1+c_j},\quad
 \Lambda(s)=\tfrac v2s^2+\sum_j\nu_j\log M_j(s),\quad
 I_0(x)=\sup_{s\in\mathbb R}\{sx-\Lambda(s)\}.
\]
Use \(K_a=G_{va}*\bigast_j\mu_j^{*\lfloor\nu_j a\rfloor}\), where the Gaussian has variance \(va\). A choice \(c_j=\cosh(dz_j)\) puts zeros of \(M_j\) at \(z_j\pm iy\). The zeros can be placed at the branch height or farther along its slit.

Take a horizontal half-width \(\ell\) strictly between \(y\) and the real part of the next zero in the upper right quadrant, and \(0<h<\rho<S\). Let \(x_*=\Lambda'(S)\) and \(I_*=I_0(x_*)\). Assume the strict bounds
\[
 \begin{split}
  v\ell^2/2&>\Lambda(h)-h x_*+I_* ,\\
  v(y^2-t^2)/2+t x_*-\sum_j\nu_j\log|M_j(t-iy)|&>I_*
                      \qquad(\rho\le t\le S) .                       \tag{3}
 \end{split}
\]
At a zero, use \(+\infty\) in the second bound for positive \(\nu_j\). Terms of zero weight are discarded.

**Lemma.** Conditions (3) give
\[
 \begin{split}
 (W*K_a)(ax)&\asymp a^{-1/2}e^{-aI_0(x)}
                        &&(0\le x\le x_*),\\
 |(W*K_a)(a x_*+u)|&\le C a^{-1/2}e^{-a I_*}e^{-h u}
                        &&(u\ge0) .                                  \tag{4}
 \end{split}
\]
The comparison in the first line is positive and uniform. The kernel \(K_a\) itself has the same positive comparison on each fixed compact \(x\)-interval, and the matching upper bound from the exponential tilt applies on every ray.

Here is the contour argument. For \(x\in[0,x_*]\), use the real tilt \(s\) with \(\Lambda'(s)=x\). Shift to height \(s\) if \(s\le h\). Otherwise shift first to \(h\), then move the central segment of width \(2\ell\) to \(s\) around the two upward slits. The Fourier integrand on a horizontal line of height \(t\) is bounded in absolute value, apart from the ramp factor and bounded fractional powers near the saddle, by
\[
 e^{a(\Lambda(t)-t x)}e^{-a v u^2/2}\qquad (u=\operatorname{Re}z),
\]
using \(|M_j(t-iu)|\le M_j(t)\). For the tails and vertical sides with \(s\ge h\), \(\Lambda(t)-t x\) decreases for \(h\le t\le s\). Also \(\Lambda(h)-h x+I_0(x)\) increases for \(x\ge\Lambda'(h)\). The first condition of (3) therefore gives a uniform exponential gap on those parts. At height \(t\) on a slit the multiplied exponent relative to the saddle involves \(t x-I_0(x)\). It decreases as \(x\) runs from \(\Lambda'(t)\) to \(x_*\). Thus the second inequality at \(x_*\) gives a uniform exponential gap for every slit crossed at any \(x\le x_*\). The gap persists with \(\lfloor\nu_j a\rfloor\) in place of \(\nu_j a\). For a direct compact bound, decrease each positive \(\nu_j\) by a sufficiently small fixed amount in the terms \(\nu_j\log\min(1,|M_j|)\). Near any zero the required inequality then has a uniform margin from this remaining positive weight, and away from zeros it follows by continuity.

The horizontal integral near \(is\) is evaluated by scaling the real part by \(a^{-1/2}\). Strict convexity gives the Gaussian coefficient \(\Lambda''(s)\ge v\), and after scaling the factor from \(\widehat W\) tends to its positive continuation \(\widehat W(is)=\sqrt{\widehat A(is)}\). The fractional factors \(\prod_j M_j(s)^{-\{\nu_j a\}}\) are positive and bounded uniformly above and below. The Gaussian bound and the uniform Taylor expansion on a fixed tube about the imaginary axis give a relative \(o(1)\) error over the entire \(s\)-interval. This proves the first line of (4). For the second line, keep the contour at \(x=x_*\) and move the physical lag by \(u\); every part acquires a factor of absolute value at most \(e^{-hu}\). Strict gaps on the slits and sides and the absolute Gaussian estimate on the top prove the bound. For \(K_a\) the shift crosses no singularities, so the same local expansion and absolute estimates apply with the ramp factor replaced by one.

## Conditions for the full repair

Suppose \(u_1<H<B<2\), put \(I(x)=I_0((|x|-H)_+)\) and \(D(x)=2I_0((x-2H)_+/2)\) for \(x\ge0\). The following conditions suffice:
\[
 \begin{split}
 B-H&\le x_*,\qquad I(B)>\rho,\\
 \rho(H-1)+Q(H)&>0,\qquad \rho(B-1)-I(B)+Q(B)>0,\\
 \min_{x=2H,\ B+u_1}\{\rho(x-H)-\Lambda(\rho)-\rho-D(x)\}
    &>0\qquad\text{if }2H\le B+u_1 .                                 \tag{5}
 \end{split}
\]
Use \(P_a=\mathbf1_{[-Ba,Ba]}(U_{[-Ha,Ha]}*K_a)\), with \(U_{[-Ha,Ha]}\) the uniform probability density on that interval. Trimming the shoulder costs \(O(a^{-1/2}e^{-a I(B)})\) in supremum and \(L^1\) norms, by the exponential-tilt bound on the exterior ray. Inside the cutoff the ordinary saddle lower bound gives \(P_a(ax)\gg a^{-3/2}e^{-a I(x)}\) by integrating over an interval of fixed length nearest the physical lag. The two factors in \(P_a*P_a\) can be taken within one unit of \(xa/2\), so \(P_a*P_a(ax)\gg a^{-3}e^{-aD(x)}\) for \(0\le x\le B+u_1\). This uses \(x/2<B\) with a fixed margin. Up to \(x=B\), the same fixed-length integration for \(W*K_a\) provides a mixed-term contribution \(\gg a^{-3/2}e^{-aI(x)}\), after allowing the global negative error \(O(e^{-a I_*})\). At the endpoint \(B-H=x_*\), take a fixed interval just outside the nearest plateau point and inside the positive-saddle regime by moving \(x_*\) slightly up, possible by the strict conditions in (3). All numerical choices below have \(B-H<x_*\).

Set \(J=C_a+\delta_aP_a\). By (4) and \(I_*\ge I(B)>\rho\), the mixed-term errors from the negative part, clipping, and \(Z_a*P_a\), after multiplication by \(\delta_a\), are exponentially smaller than \(\delta_a^2a^{-3}\). The same holds for the negative part of \((C_a-W)*(C_a-W)\) using \(D_\infty\ge0\). The positive shoulder square absorbs them through lag \(2Ha\). Up to \(Ha\), the positive mixed term also absorbs the \(O(e^{-(\rho+\sigma')a})\) difference between the peaked square lower bound and the trimmed core square. A fixed subinterval at distance \(a+O(1)\) keeps mass of order \(\delta_a\) in the square.

For \(H\le x\le B\) expand \(C_a*C_a=2W*C_a-A+(C_a-W)*(C_a-W)\), with \(A=0\) there. The positive mixed term has rate \(\rho+I(x)\) and beats (2) by the two endpoint inequalities in (5), since \(x\mapsto \rho(x-1)-I(x)+Q(x)\) is concave. For \(B\le x\le2H\), \(\rho x+Q(x)>2\rho\) with a uniform margin, so the shoulder square suffices. Beyond \(2H\) the core square vanishes by support. The raw cutoff in \(C_a\) has bounded absolute \(\rho\)-tilt, so its mixed term is bounded by \(O(a^{-1/2}e^{-a[\rho(x-H)-\Lambda(\rho)]})\) before multiplication by \(\delta_a\). The last comparison in (5) follows throughout this interval from concavity. The added peaks are nonnegative, and \(E_a\) has physical rate strictly below \(-\rho\). For \(x\ge2H\), \(I_0(x-u_1-H)\ge 2I_0((x-2H)/2)=D(x)\) by convexity, monotonicity and \(u_1<H\). Thus the pulses' mixed term also loses to the shoulder square. Beyond \(B+u_1\) the core and mixed terms have vanished. Evenness proves global nonnegativity.

Finally the normalization, arbitrarily small smoothing, and energy dilation in the [peaked construction](../../../phase-ten/wt/positive-core-repair.md) preserve the square's sign and its positive mass at lag \(a+O(1)\). They give radius \(Ba+o(1)\), error \(\asymp\delta_a\), and first exterior moment \(\asymp a\delta_a\). The complete table upper and lower orders then follow from the moment theorem.

## An explicit radius of \(1.9545a\)

**Theorem.** For every sufficiently large prescribed radius bound \(R\), there is an even bounded WT window of radius at most \(R\), mass one, energy \(4/3\), and nonnegative autocorrelation whose \(L^1\) autocorrelation error is of order
\[
 R^{-3/2} e^{-(\rho/B)R},
 \qquad B=\frac{3909}{2000}.
\]
Its exterior first moment and best complete table excess are both of order \(R^{-1/2}e^{-(\rho/B)R}\), with \(\rho/B\approx1.0687353\). Here the best excess is for the constructed window. [Rational parameters](repair-1.9545.json) · [Interval checker](check_repair.py) · [Replay](../verification/wt-repair.log)

The smoothing kernel uses two probabilities of the above form, with \(c_j=\cosh(d(\rho+\eta_j))\), \((\eta_1,\eta_2)=(0.157,1.409)\), and weights \((\nu_1,\nu_2)=(0.2294,0.1291)\). The checker brackets the first two branch points, bounds the slit integrand between endpoints by concavity of its quadratic part and monotonicity of the cosh terms, and encloses the Green potential over each dyadic interval of the actual source. Its 160-bit replay gives strict margins in (3) and (5). The width \(B-H=0.3626150567\) leaves positive room on both the saddle and the trimming comparisons. The outward tilt of each pulse is included at its own source coordinate.

The preceding certified ratio was \(1.96355\). The \(1.957\) lower limit for the earlier Green and Gaussian conditions depended on their fixed cut switch and the width required by pure Gaussian smoothing. The construction here changes both comparisons. The unrestricted optimal WT exponent remains open. [Previous construction](../../endpoint-comparison/wt/step-density-repair-radius.md) · [Previous criterion's radius limit](../../three-columns-and-moment-mesh/wt/sharp-green-envelope.md)
