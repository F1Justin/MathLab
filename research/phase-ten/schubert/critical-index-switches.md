# Successive critical indices and the second-order oscillation in the height phase

Let \(c_l=j_{2,l}\), let \(\beta\in(0,1)\) be the limiting fraction of the taller column, and let \(B(\beta)\) denote the first ordinary-critical switching constant in the [truncated-column theorem](truncated-column-critical-phase.md). For all sufficiently small \(\beta\), its minimizing index passes through **every sufficiently large integer in decreasing order** as \(\beta\) increases. Each transition has exactly two minimizing indices \(l,l+1\), and it occurs at a unique transverse crossing \(\beta_l\). In particular \(\beta_l\downarrow0\) and
\[
 \frac{s_*}{\beta_l}=\frac{c_l+c_{l+1}}2-a+O(\beta_l),\qquad
 \beta_l-\beta_{l+1}\sim\frac{\pi}{s_*}\,\beta_l^2 .
 \tag{1}
\]
Here \(s_*\) is the [unique limiting frequency](unique-critical-frequency.md). The constant \(a\) and the full oscillation about the continuous envelope are given below.

## The smooth continuation in the frequency

Write \(F(s)=I(s)/s^2\), which has \(F''(s_*)<0\). On a fixed small compact interval about \(s_*\), for \(|\beta|\) small define
\[
 M(s,\beta)=s^{-2}\int_0^s g'(t)f(t,\beta/s)\,dt,\qquad
 f''+f=\frac{3\epsilon}{1-\epsilon t}f',\quad
 f(0,\epsilon)=1,\quad f'(0,\epsilon)=0.
\]
This is a real analytic function of \(s,\beta\) there: on a common complex neighborhood the denominator stays uniformly nonzero and successive integration of the first-order system converges locally uniformly. At \(s=\beta c_l\), ODE uniqueness gives \(f(t,1/c_l)=g(c_l-t)/g(c_l)\). Thus the exact discrete maximand for \(1/(\beta^2 B(\beta))\) is \(M(\beta c_l,\beta)\) whenever the mark has positive denominator.

Differentiation at \(\epsilon=0\) gives \(f(t,0)=\cos t\) and \(f_\epsilon(t,0)=3(t\cos t-\sin t)/2\). Consequently
\[
 M(s,\beta)=F(s)+\beta L(s)+O(\beta^2),\qquad
 L(s)=\frac{3}{2s^3}\int_0^s g'(t)(t\cos t-\sin t)\,dt .
\]
The implicit function theorem gives a unique maximizing frequency \(s(\beta)\) on this interval and an analytic peak \(V(\beta)=M(s(\beta),\beta)\), with
\[
 s(\beta)=s_*+a\beta+O(\beta^2),\qquad
 a=-L'(s_*)/F''(s_*),\qquad V(0)=F(s_*)=1/C_* .
 \tag{2}
\]
After shrinking the interval, \(M_{ss}\) is uniformly strictly negative there for all small \(\beta\). The compactness and unique limit for every discrete maximizing sequence in the preceding two theorems place all true maximizers in the interior of this interval. The two frequencies bracketing \(s(\beta)\) also lie there and have positive \(M\), since consecutive \(c_l\) gaps tend to \(\pi\).

## One switch between each pair of neighbors

The quotient \(s(\beta)/\beta\) decreases strictly from infinity as \(\beta\) increases from zero, by (2). When it belongs to \([c_l,c_{l+1}]\), the strict increase and subsequent strict decrease of the local \(M(\cdot,\beta)\) leave only these two adjacent candidates. At the two endpoints the candidate at the peak wins strictly. Write \(\Delta_l=c_{l+1}-c_l\). Their divided difference is
\[
 D_l(\beta)=
 \frac{M(\beta c_{l+1},\beta)-M(\beta c_l,\beta)}{\beta\Delta_l}
 =\int_0^1 M_s(\beta v,\beta)\,dh,\qquad v=c_l+h\Delta_l .
\]
Its derivative is the integral of \(vM_{ss}+M_{s\beta}\), strictly negative for all large \(l\), since \(M_{ss}\) is bounded above by a fixed negative constant and \(M_{s\beta}\) is bounded. Thus exactly one switch \(\beta_l\) occurs between these endpoint values. It is from \(l+1\) to \(l\) as \(\beta\) increases, with no third minimizer. The shared endpoint \(s(\beta)/\beta=c_l\) gives a nonempty interval on which \(l\) is the unique maximizer.

At a switch write \(m=\beta_l(c_l+c_{l+1})/2\). Taylor expansion of the symmetric difference gives
\[
 m=s(\beta_l)
   -\frac{(\beta_l\Delta_l)^2M_{sss}(s(\beta_l),\beta_l)}
                {24M_{ss}(s(\beta_l),\beta_l)}
   +O(\beta_l^4).
 \tag{3}
\]
Indeed the divided difference equals \(M_s(m,\beta_l)+(\beta_l\Delta_l)^2M_{sss}(m,\beta_l)/24+O(\beta_l^4)\). Strict concavity first puts \(m-s(\beta_l)=O(\beta_l^2)\), and one more substitution yields (3). Equations (2)–(3) imply the midpoint expansion in (1). Subtracting it at consecutive switches and using \(\Delta_l\to\pi,\ \beta_l/\beta_{l+1}\to1\) proves the spacing assertion.

## Sharp oscillation between switches

Set \(d(\beta)=\operatorname{dist}(s(\beta)/\beta,\{c_l:l\ge1\})\). Uniformly as \(\beta\downarrow0\),
\[
 \beta^2 B(\beta)=\frac1{V(\beta)}
        -\frac{F''(s_*)}{2F(s_*)^2}\,\beta^2 d(\beta)^2+O(\beta^3).
 \tag{4}
\]
Both bracketing frequencies lie within \(O(\beta)\) of the peak. Their Taylor values are \(V(\beta)+\tfrac12 F''(s_*)(\beta c_l-s(\beta))^2+O(\beta^3)\), uniformly, and the largest of the two values picks the smaller squared distance up to the same remainder. Taking a reciprocal proves (4), even arbitrarily close to a switch.

In particular the cluster set of \((\beta^2 B(\beta)-1/V(\beta))/\beta^2\) is the entire interval
\[
 \left[0,\ -\frac{\pi^2 F''(s_*)}{8F(s_*)^2}\right].
 \tag{5}
\]
The continuous decreasing variable \(s(\beta)/\beta\) traverses every sufficiently late gap, whose length tends to \(\pi\). Its distance to the nearest endpoint therefore realizes every limiting value from zero to \(\pi/2\). At an exact lattice peak the difference in (5) is exactly zero.

The corners persist in the derivative even though their height in (4) is of second order. The right derivative of \(\beta^2B(\beta)\) minus its left derivative at \(\beta_l\) tends to
\[
                    \frac{\pi s_* F''(s_*)}{F(s_*)^2}<0 .
\]
In fact the derivative of the \(l+1\) maximizing branch minus that of the \(l\) branch at the tie is \(\beta_l\Delta_l D_l'(\beta_l)\to \pi s_*F''(s_*)\), and differentiation of the reciprocal gives the stated sign and value for the cost. These switches concern the fixed-fraction limiting law. The joint finite-row theorem locates its failing nodes to leading order; the second-order switching assertions here allow the rank to tend to infinity first.
