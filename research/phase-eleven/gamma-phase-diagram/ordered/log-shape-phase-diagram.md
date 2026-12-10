# A shape phase diagram at logarithmic scale square root of the cutoff

Let \(j\to\infty\), write \(\rho=\log(1+\kappa)>0\), and suppose
\[
 \frac{\rho}{\sqrt j}\longrightarrow c\in(0,\infty),\qquad
 e^{2\pi i j/\rho}\longrightarrow e^{i\theta}.
\]
Write \(X_j(w)=\sum_{m=1}^{j-1}w^m/m!\), \(Y_j(w)=\sum_{m\ge j}w^m/m!\). For each fixed pair \((j,\kappa)\) first take the row limit \(n\to\infty\). Rescale its limiting zero measure to the mark
\[
             a=-\frac{xY_j(\rho)}{e^\rho(\rho/j)} .
\]
Thus negative real physical marks correspond to positive real \(a\). Put \(B=2\pi^2/c^2\). For \(0\le\beta\le\pi\), define \(h(\beta)=1-\cos\nu\), where \(0\le\nu\le\pi\) is the unique solution of \(\nu-\sin\nu=\beta\). Put \(\beta=\operatorname{dist}(\theta,2\pi\mathbb Z)\).

**Theorem.** In the stated joint shape and cutoff limit the rescaled measures converge weakly to a probability measure with potential
\[
 U(a)=-\min_{\substack{k\in\mathbb Z,\ z\in\mathbb C\\
                       z e^{-z}=a e^{k^2B+ik\theta}}}
                 \bigl(\Re z+k^2 B\bigr).
 \tag{1}
\]
The measure is \(\Delta U/(2\pi)\). Its support is wholly real exactly when \(B\ge h(\beta)\). In this regime it is the principal Lambert zero law on \([e^{-1},\infty)\), with density \(dv/\pi\) in the coordinate \(a=(v/\sin v)e^{-v\cot v}\), \(0<v<\pi\). If \(B<h(\beta)\) it has positive mass off the real axis. In particular the threshold depends on the limiting fractional part of \(j/\log(1+\kappa)\) as well as on the scale constant \(c\).

**Corollary.** At the opposite phase \(\theta=\pi\), if \(c>\pi\), the limiting nonreal mass is \(v_B/\pi\), with \(v_B\in(0,\pi)\) the unique solution of
\[
                       v_B\cot(v_B/2)=2\pi^2/c^2 .
\]
For \(c\le\pi\) the limiting measure is real for every phase. At phase zero it is real for every \(c>0\).

## The limiting potential

For \(\delta=\rho/j\), substitution \(x=-a e^\rho\delta/Y_j(\rho)\) in the denominator equation gives
\[
 e^w-e^\rho-\left(1+\frac{a e^\rho\delta}{Y_j(\rho)}\right)Y_j(w)=0.
 \tag{2}
\]
Near \(w=\rho+2\pi i k+\delta z\), for fixed integer \(k\) and bounded complex \(z\),
\[
 \frac{Y_j(\rho+2\pi i k+\delta z)}{Y_j(\rho)}
       =\exp(z+k^2 B+ik\theta)+o(1).
 \tag{3}
\]
Indeed \(Y_j(w)=(w^j/j!)U_j(w)\) with \(U_j(w)=1+O(j^{-1/2})\) uniformly on \(|w|=O(\sqrt j)\), by bounding the successive power-series ratios. The expansion of \(j\log(w/\rho)\) has terms \(2\pi i k j/\rho\), \(z\), \(2\pi^2 k^2j/\rho^2\), and an error \(o(1)\). Also \(Y_j(\rho)/(e^\rho\delta)\to0\), for example by the same ratio bound and Stirling's formula. Dividing (2) by \(e^\rho\delta\) now gives the analytic local limit \(z-a e^{z+k^2B+ik\theta}\), uniformly on compact sets of \(z,a\). For its roots the corresponding scaled log modulus is
\[
 j\log|(\rho+2\pi i k+\delta z)/\rho|=\Re z+k^2 B+o(1).
 \tag{4}
\]

All minimizers are accounted for by this expansion. For any sequence \(a_j\to a\), a root on the \(k=0\) branch of the limiting equation gives an actual root of (2) within radius \(\rho+O(\delta)\) by Rouché. Existence of a limiting \(k=0\) root follows also from the radial analysis below. If an actual root is within this radius, positivity of the coefficients of \(Y_j\) gives \(|Y_j(w)|/Y_j(\rho)=O(1)\). It follows from (2) that \(e^{w-\rho}=1+O(\delta)\), so \(w=\rho+2\pi i k+O(\delta)\) for some \(k\). This \(k\) stays bounded because the radial bound gives \((2\pi k)^2=O(\rho\delta)=O(1)\). The coordinates \(z\) are bounded as well. Every limit of minimizers satisfies the equation in (1), and conversely each fixed solution there gives actual roots by the same Rouché argument. Hence if \(r(x)\) is the smallest denominator root modulus, \(-j\log(r(x)/\rho)\) converges to (1), locally uniformly in \(a\).

The fixed-cutoff zero-measure formula identifies the Laplacians of these potentials with the rescaled row limits. Local uniform convergence implies vague convergence. To see that the limit has mass one, at \(a\ne0\) use the modulus of the equation in (1) to write \(U(a)=\log|a|-\log t(a)\), where \(t(a)\) is the smallest modulus of any \(z\) in (1). The inequality \(|z|e^{|z|}\ge |a|\) gives \(t(a)\ge W(|a|)\), where \(W\) is the positive inverse of \(x e^x\). The \(k=0\) solution gives \(t(a)=O(\log|a|)\) as \(|a|\to\infty\), by the radial description below. Thus \(U(a)=\log|a|-\log\log|a|+O(1)\) uniformly in angle. The circular-mean formula for a subharmonic function identifies the coefficient of \(\log|a|\) at infinity with the total Laplacian mass divided by \(2\pi\). This mass is one, and the convergence of probabilities is therefore weak. [Fixed-cutoff zero-measure formula](../../../phase-ten/ordered/fixed-cutoff-zero-measure.md)

## Sharp radial comparison for the Lambert branches

For \(t>0\) and \(0\le\phi\le\pi\), let \(v_\phi(t)\) be the largest \(v\in[0,\pi]\) with
\[
                             v-t\sin v=\phi .
\]
For \(\phi=0\), this is zero through \(t=1\), and is the positive solution beyond \(t=1\). Among \(z\) on \(|z|=t\) for which \(z e^{-z}\) has argument of absolute value \(\phi\), this angle gives the largest image modulus
\[
                       M_\phi(t)=t\,e^{-t\cos v_\phi(t)} .
\]
Indeed, at angles larger than \(v_\phi(t)\), the function \(v-t\sin v\) increases strictly from \(\phi\) to \(\pi\), so no larger angle has the same required argument modulo \(2\pi\). And the image modulus increases as the absolute angle of \(z\) increases at fixed \(t\). On the defining branch \(1-t\cos v_\phi>0\) away from the single point \((t,\phi)=(1,0)\), and
\[
 \partial_t\log M_\phi
 =\frac{(1-t\cos v_\phi)^2+t^2\sin^2 v_\phi}{t(1-t\cos v_\phi)}
 =\frac2t+\frac{t^2-1}{t(1-t\cos v_\phi)}.
 \tag{5}
\]
Consequently \(M_\phi(t)\) increases strictly from zero to infinity. Its inverse in \(t\) gives the smallest solution modulus at that image argument. In particular \(v_0(t)\to\pi\) as \(t\to\infty\), so every \(M_\phi(t)\ge M_0(t)\ge t e^{t/2}\) for all sufficiently large \(t\). This gives the bound on \(t(a)\) used above.

If \(0\le\phi_1\le\phi_2\le\pi\), formula (5) shows that \(\log M_{\phi_2}-\log M_{\phi_1}\) increases through \(t=1\) and decreases thereafter. At \(t=1\) it is \(h(\phi_2)-h(\phi_1)\). The function \(h\) is increasing and concave since \(h'(\phi)=\cot(v_\phi(1)/2)\) on the open interval. Therefore
\[
           \log M_{\phi_2}(t)-\log M_{\phi_1}(t)
                        \le h(\phi_2-\phi_1).
 \tag{6}
\]
The difference between the absolute principal arguments of \(a\) and \(a e^{ik\theta}\) is at most \(\operatorname{dist}(k\theta,2\pi\mathbb Z)\). By concavity and \(h(0)=0\), its corresponding \(h\)-value is at most \(|k|h(\beta)\). If \(B\ge h(\beta)\), then \(k^2B\ge |k|h(\beta)\) for each \(k\ne0\). Formula (6) implies that multiplying \(|a|\) by \(e^{k^2B}\) and rotating the argument by \(k\theta\) cannot decrease the smallest \(z\)-modulus. Thus \(k=0\) gives (1) throughout the plane. This principal branch is simple and uniquely minimal off the ray \([e^{-1},\infty)\). On the ray its two conjugate minimal branches have upper imaginary part \(v\), with \(a=(v/\sin v)e^{-v\cot v}\). The jump of the normal derivative of the harmonic potentials is \(2\,dv/da\), giving the claimed real density.

If \(B<h(\beta)\), take \(a=e^{-1}\). The \(k=0\) minimum has modulus one. Since \(e^{-1+B}<M_\beta(1)\), the \(k=1\) solution has smaller modulus. Strict inequality persists at some \(a_*<e^{-1}\) by continuity. Near zero the \(k=0\) branch wins uniquely, since its smallest modulus is \(|a|(1+O(|a|))\), whereas for any fixed \(k\ne0\) it is \(e^{k^2B}|a|(1+O_k(|a|))\). Only finitely many \(k\) can compete there, by \(|a|e^{k^2B}\le |z|e^{|z|}\). If the limiting measure were supported on the real axis, \(U\) would be harmonic on the upper half-plane. On a connected upper neighborhood of \((0,a_*]\), the analytic positive branch from zero continues regularly through the real interval, all of which precedes the fold. The harmonic potentials must agree there by unique continuation from zero. Continuity to the real line contradicts the strict improvement at \(a_*\). This proves positive nonreal mass.

## Exact nonreal mass at the opposite phase

If \(\theta=\pi\), even \(k\ne0\) have the same argument as \(k=0\) with larger modulus, and odd \(|k|>1\) similarly lose to \(k=\pm1\). On the positive real \(a\)-axis the competition is therefore between \(M_0^{-1}(a)\) and \(M_\pi^{-1}(a e^B)\). By definition,
\[
 \log\frac{M_\pi(t)}{M_0(t)}
 =\begin{cases}
   2t,&0<t\le1,\\
   v_0(t)\cot(v_0(t)/2),&t>1 .
  \end{cases}
\]
For \(0<B<2\) this exceeds \(B\) exactly on \(B/2<t<v_B/\sin v_B\), with \(v_B\) as in the corollary. Thus the rotated branch wins on the corresponding open \(a\)-interval. Both \(k=\pm1\) then give the same harmonic function, since their scaled Lambert arguments and radial offsets are identical. Below that interval the \(k=0\) branch is simple and real, and above it the \(k=0\) real cut begins with imaginary part \(v_B\). On the negative real \(a\)-axis the \(k=0\) branch is uniquely minimal and simple everywhere. Continuity of the potential excludes atoms at the two switches. The real mass is consequently \(\int_{v_B}^{\pi}dv/\pi\), giving nonreal mass \(v_B/\pi\).

## Consequence for the finite-cutoff phase diagram

One can choose \(\rho_j=j/(m_j+\tau)\) with integers \(m_j\sim\sqrt j/c\), realizing any fixed limiting phase \(\theta=2\pi\tau\) at any fixed \(c>0\). If \(B<h(\beta)\), weak convergence gives a positive lower bound on the nonreal mass of the fixed-cutoff limiting row law for all sufficiently large \(j\) in the chosen sequence. At each of those fixed parameters, weak convergence of the physical rows gives a positive lower bound on the fraction of nonreal zeros for all sufficiently large row sizes. For the wholly real side, the statement concerns the rescaled limiting measure. It leaves open whether an asymptotically thin set of nonreal zeros can approach its real support.

## Explicit finite-cutoff preemption

For a fixed \(j,\kappa\), the positive branch from \(X_j(\eta)=\kappa\) reaches its real fold at \(w_c>\eta\) determined by
\[
 \kappa=\Phi_j(w_c),\qquad
 \Phi_j(w)=X_j(w)-X_j'(w)\frac{Y_j(w)}{Y_j'(w)},
 \qquad x_c=-\frac{X_j'(w_c)}{Y_j'(w_c)}.
\]
Indeed \(\Phi_j\) increases from zero to infinity. Its derivative at positive \(w\) is \(X_j'(Y_j/Y_j')(Y_j''/Y_j'-X_j''/X_j')>0\), since the last two logarithmic derivatives multiplied by \(w\) are weighted averages over disjoint exponent ranges. For \(w\in[\eta,w_c)\), the marking \((\kappa-X_j(w))/Y_j(w)\) decreases strictly. If the smallest modulus \(r(x_c)\) is strictly below \(w_c\), then by continuity the positive branch loses minimality somewhere in the open real interval \((x_c,0)\). The same harmonic continuation argument used for (1) shows that the fixed-cutoff zero measure has positive nonreal mass. The inequality persists on an open interval of shapes by continuity of \(w_c,x_c\) and \(r\).

**Proposition.** At \(j=6\) and \(\kappa=e^6-1\), and on an open shape interval containing this point, the fixed-cutoff zero measure has positive nonreal mass. In particular at \(\kappa=e^6-1\), a positive proportion of roots is nonreal in every sufficiently large row.

For the finite check use \(\rho=6\) and \(\delta=\rho/j\). The test for \(w_c\) is the sign of \(e^{w-\rho}(1-Y_j(w)/Y_j'(w))-1\), equivalent to \(\Phi_j(w)-\kappa\). A rational bracket is obtained by bisection with directed enclosures. With \(w=\rho+2\pi i+\delta z\), the fold denominator equation is tested as
\[
 g(z)=\frac{e^{\delta z}-1}{\delta}
       -\frac{(1-x_c)Y_j(\rho)}{e^\rho\delta}\frac{Y_j(w)}{Y_j(\rho)}=0.
\]
The rational \(z\)-disc of radius \(10^{-4}\) about \((-4390781020+2068773285i)/10^9\) contains one zero. At its centre the lower bound for the linear term on the boundary exceeds the upper bound for the constant and quadratic remainder by more than \(6\cdot10^{-5}\). Throughout the corresponding \(w\)-disc the modulus is below the lower fold bracket by more than \(0.012\). The directed calculation uses the geometric series remainder for each truncated \(U_j\), including those in \(Y_j'\) and \(Y_j''\). It also certifies further preemptions, including \(j=36,\rho=24\) on the opposite-phase sequence. [Arb checker](check_fold_preemption.py) · [Guarded replay](../verification/fold-exact.log)
