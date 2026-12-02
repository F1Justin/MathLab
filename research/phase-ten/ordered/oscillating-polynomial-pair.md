# Two exponential scales and orthogonal support crossings inside the large-shape real interval

Fix \(j\ge6\), and use the [two actual switches](finite-shape-nonreal-expansion.md) in the physical marking \(x=-s_\kappa a\). Put \(m=j-1,\ \varphi=2\pi/m,\ b=1-\cos\varphi,\ E_\eta=e^{-b(\eta+1)}\), \(X(\eta)=\kappa\). Write \(a_0=be^{-b}\), \(a_b=(v_b/\sin v_b)e^{-b}\), \(v_b\cot v_b=b\), and let \(M_\kappa\) be the fixed-shape limiting mass of the real interval strictly between the two actual switches \(a_{0,\kappa},a_{b,\kappa}\). This is also the limit of the actual fraction of real row roots in that interval, by the transverse sign count, closed-set upper bound and the absence of endpoint atoms.

There are arbitrarily large shapes with
\[
    M_\kappa\sim \frac j\pi(a_b-a_0)\,\frac{E_\eta}{\eta},
\]
and other arbitrarily large shapes with
\[
    M_\kappa\sim \frac j\pi(a_b^2-a_0^2)\sin\varphi\,
                            \frac{E_\eta^2}{\eta}.
\]
Moreover for **each** prescribed \(a_*\in(a_0,a_b)\), infinitely many shapes have at \(x=-s_\kappa a_*\) two true limiting-support arcs crossing at right angles: the real line and a nonreal real-analytic arc, both carrying mass at all nearby regular points. Their density vanishes linearly at the intersection.

The [stationary two-branch fold theorem](stationary-two-branch-folds.md) obtained stationary phases and actual row recoveries on prescribed small intervals near the first switch. The two-switch classification here extends the support-crossing statement across the entire open interval between switches and determines its total real mass on both exponential scales.

## The moving pair

Let \(p\) be the upper root of \(X(p)=\kappa\) near \((\eta+1)e^{i\varphi}-1\), and write \(\psi(a)\) for its upper continuation solving \(X(\psi)-\kappa=a s_\kappa Y(\psi)\). Set
\[
  D=\frac{s_\kappa Y(p)}{pX'(p)},\qquad
  T=p\left(\frac{Y'(p)}{Y(p)}-\frac{X''(p)}{2X'(p)}\right)-\frac12.
\]
For any fixed bounded \(a\)-disk, with the same error orders for the first two \(a\)-derivatives,
\[
     \log\frac{\psi(a)}p=aD+a^2D^2 T+O_j(E_\eta^3/\eta).
 \tag{1}
\]
In fact \(\delta=\psi-p\) satisfies \(\delta=a d H(\delta)\), \(d=pD\), where
\[
 H(z)=\frac{Y(p+z)}{Y(p)}
       \frac{X'(p)z}{X(p+z)-X(p)} .
\]
This function is holomorphic and uniformly bounded with derivatives on a small fixed disk, since \(\Re p\sim\eta\cos\varphi\) grows linearly, and the second factor tends to one there. Also \(H(0)=1,\ H'(0)=Y'/Y-X''/(2X')\) at \(p\). Inverting in \(ad\) gives \(\delta=ad+(ad)^2H'(0)+O_j(|d|^3)\) and hence (1), with the derivative bounds following on a slightly larger \(a\)-disk.

The polynomial-root expansion \(p=(\eta+1)e^{i\varphi}-1+O_j(1/\eta)\) gives
\[
   D=\frac{E_\eta}{\eta}\exp(i(\eta+1)\sin\varphi)
                     (1+O_j(1/\eta)),\qquad
   \Im T=\eta\sin\varphi+O_j(1),\qquad |T|=O_j(\eta).
 \tag{2}
\]
Here \(Y(p)=e^p-1-\kappa=e^p(1+O_j(e^{-c\eta}))\), \(Y'(p)/Y(p)=1+O_j(e^{-c\eta})\) for some \(c>0\), and \(X'(\eta)/(pX'(p))=\eta^{-1}(1+O_j(1/\eta))\), since \(e^{im\varphi}=1\). In particular the argument of \(D\) has a continuous unwrapping \(\Gamma=(\eta+1)\sin\varphi+O_j(1/\eta)\).

Between the switches the true real mass is \(M_\kappa=(j/\pi)\int|\theta_p'(a)|\,da\), where \(\theta_p=\arg\psi\). From (1),
\[
 \theta_p'(a)=\Im D+2a\,\Im(D^2 T)+O_j(E_\eta^3/\eta).
 \tag{3}
\]
Along any sequence with \(\Gamma\equiv\pi/2\pmod\pi\), the derivative has absolute value \((1+o(1))E_\eta/\eta\) uniformly over the interval. Along a sequence with \(\Gamma\equiv0\pmod\pi\), \(D^2=|D|^2\) exactly. Hence \(\theta_p'(a)=(2a\sin\varphi+o(1))E_\eta^2/\eta>0\) uniformly there, since \(a_0>0\). Both sorts of sequences exist by the continuous unbounded phase in (2), and the true endpoints tend to \(a_0,a_b\). Integrating proves the two equivalents.

## The optimal lower and upper scales

Write \(\Delta=a_b-a_0>0\). The sharp extrema over all large shapes are
\[
 \limsup_{\eta\to\infty}\frac{\eta M_\kappa}{E_\eta}
       =\frac{j\Delta}{\pi},\qquad
 \liminf_{\eta\to\infty}\frac{\eta M_\kappa}{E_\eta^2}
       =\frac{j\sin\varphi}{2\pi}\Delta^2 .
\]
The first bound follows from (2)–(3) and is attained on the quadrature-phase sequence above. For the second, any sequence with bounded rescaled mass must have \(\Im D=O(E_\eta^2/\eta)\), by integrating (3) and using \(|D^2T|=O(E_\eta^2/\eta)\) and the positive limiting interval length. Thus \(\sin\Gamma=O(E_\eta)\) and \(\eta\,\Im(D^2T)/E_\eta^2\to\sin\varphi\). Along a further subsequence put \(\eta\,\Im D/E_\eta^2\to q\). Equations (2)–(3) give the complete finite transition profile
\[
      \frac{\eta M_\kappa}{E_\eta^2}
             \longrightarrow \frac j\pi
                       \int_{a_0}^{a_b}|q+2a\sin\varphi|\,da .
\]
Every real \(q\) occurs: the continuous normalized phase ordinate \(\eta\,\Im D/E_\eta^2\) has arbitrarily large values of alternating signs at successive quadrature phases. The integral is minimized when its zero is the midpoint of \([a_0,a_b]\); direct integration gives the displayed lower constant. This proves that even optimally tuned shapes retain real mass of order \(E_\eta^2/\eta\) in the central interval.

## The interior crossing

Fix \(a_*\) as in the theorem. At shapes with \(\Gamma=\pi/2+k\pi\), (3) has alternating nonzero values at \(a_*\). There is therefore a sequence of intermediate shapes tending to infinity with \(\theta_p'(a_*)=0\). At these shapes (3) implies \(|\sin\Gamma|=O_j(E_\eta)\), so \(D^2=|D|^2(1+O_j(E_\eta))\). Differentiating (3) once more gives
\[
        \theta_p''(a_*)=(2\sin\varphi+o(1))E_\eta^2/\eta>0.
\]
All other denominator roots are strictly separated on a fixed compact subinterval around \(a_*\) by the two-switch theorem. Thus locally the two competing branches are \(\psi(a)\) and \(\widetilde\psi(a)=\overline{\psi(\bar a)}\). A local holomorphic \(Q=\log(\psi/\widetilde\psi)\) is purely imaginary on the real interval, with \(Q'(a_*)=0,\ Q''(a_*)=2i\theta_p''(a_*)\ne0\). Consequently \(Q(a)-Q(a_*)=i z(a)^2\) in a conformal coordinate \(z\) real on the real axis and vanishing at \(a_*\): take the analytic positive square root of the nonzero real quadratic cofactor. Their equality of moduli is exactly the union of the two coordinate axes in \(z\). The maximum of the two harmonic inverse-root log potentials has positive jump density proportional to \(|Q'|\) on the regular pieces of both axes. Since \(Q'\) vanishes simply, that density vanishes to first order at the intersection. The real linear conversion \(x=-s_\kappa a\) preserves the right angle.
