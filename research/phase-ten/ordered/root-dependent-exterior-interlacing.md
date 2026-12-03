# The interlacing window grows with the exterior root

Fix \(j\ge2\) and compact positive ranges of \(a,\kappa\). Use the denominator \(D_u\), coefficients \(F_n\), and exponentiated section limits \(H_r\) of the [exterior theorem](fixed-cutoff-exterior.md). At a negative physical marking put \(u=(\kappa j!/|x|)^{1/j}\).

There are common constants \(B,N,\eta>0\) such that every root \(x\le-B\) of \(P_n\), \(n\ge N\), and every nonzero integer \(h\) with \(|h|u\le\eta\) satisfy
\[
  \operatorname{sgn}\frac{P_{n+h}(x)}{P'_n(x)}
   =-\operatorname{sgn}(h)(-1)^{\lfloor(|h|-1)/j\rfloor}.             \tag{1}
\]
In particular \(n+h\ge n/2\) under these conditions, after decreasing \(\eta\). Given \(T\ge B\), any two sufficiently large rows separated by at most \(\eta(T/(\kappa j!))^{1/j}\) strictly alternate on \((-\infty,-T]\), in the sense of one intervening root between consecutive roots of either row there. At each fixed exterior root rank the admissible window has width at least \(c_{j,k}n\), with a uniform positive \(c_{j,k}\) on the given shape ranges. The [fixed-window theorem](exterior-interlacing-window.md) gives (1) for \(1\le|h|\le j\).

Write \(n=jm+r\), \(v=nu\), \(b_n=(a)_n/n!\), and let \(g=1/\kappa+1/(j+1)\). The bounded-scale convergence after removal of \(v^r\) gives \(v\ge v_0>0\) at every exterior root, uniformly for large \(n\). Taking \(\eta<v_0/2\) ensures \(|h|<n/2\). Factors \(u^n,b_n\) are positive and \(dx/du>0\), so the sign in (1) can be computed from \(F_{n+h}/\partial_vF_n\) in the common coordinate \(u=v/n\).

First take \(v_0\le v\le L\), for any fixed \(L\). Each \(v\) at a root approaches a zero of
\[
 H_r(v)=j^{1-a}(gv/j)^r E_{j,r}(-(gv/j)^j).
\]
The convergence of \((-1)^m F_n(v/n)/b_n\) and its derivative is uniform. The zeros in the compact range are simple and positive, and no two sections share one. This gives common positive lower bounds for \(|H'_r(v)|\) at these roots for large \(n\), and for the absolute values of all the other \(H_s(v)\). These statements follow also by taking a subsequence of the compact parameters.

If \(j\nmid h\), put \(s\equiv r+h\pmod j\), \(0\le s<j\). In the row's own coordinate its scaled argument is \((n+h)u=v+hu\). The normalized row \((-1)^{m+\lfloor(r+h)/j\rfloor} F_{n+h}(v/n)/b_{n+h}\) is \(H_s(v)+O_L(\eta+1/n)\) by the compact analytic transfer and the bounded derivative of \(H_s\). For positive \(h= qj+p\), \(1\le p<j\), the sign calculation for \(p\) therefore gains exactly \((-1)^q\). The negative case gains the same factor relative to \(-p\). The ordered residues of the section quotients in the fixed-window proof give (1).

If \(h=qj\), use the two-term slit transfer of that proof. Uniformly for all the branches on this bounded interval,
\[
 \zeta_\omega^{-h}=(-1)^q\big[1+h(g/j)\omega u+
                                  O((hu)^2+|h|u^2)\big].
\]
The difference of \(1/(n+h+a-1)\) and \(1/(n+a-1)\) is \(O(|h|/n^2)\). The two transfer remainders are \(O_L(n^{-2})\). Subtracting the common leading row and dividing by \(hu\) yields
\[
 \frac{(-1)^{m+q}}{hu}
 \left(\frac{F_{n+h}(v/n)}{b_{n+h}}-
                    (-1)^q\frac{F_n(v/n)}{b_n}\right)
                  = H'_r(v)+O_L(\eta+1/n).                              \tag{2}
\]
Indeed the main sum is the angular exponential sum differentiated in \(v\). The two bounds involving \(n^{-2}\) contribute \(O_L(1/n)\), since \(|h|\ge1\) and \(u\ge v_0/n\). At a root the earlier row vanishes, and the derivative is bounded away from zero. The sign becomes \((-1)^q\operatorname{sgn} h\), which equals (1) for all signed nonzero multiples of \(j\).

It remains to prescribe \(L\) and close the range \(v\ge L\). Write \(R=|\zeta_+|\), \(Z=n\theta-\arg c_+\), and \(\delta(u)=\pi/j-\theta(u)\). On a sufficiently small positive \(u\)-interval there are common \(0<c<C\) such that \(cu\le\delta(u)\le Cu\). The earlier row has the sign of \(\sin Z\) in its derivative and \(|\sin Z|\ge1/2\) at its roots. This follows from the unique simple cosine mark and sign change in the exterior theorem. In each of the two normalized rows \(R^k F_k/b_k\), \(k=n,n+h\), the slit error is \(O(1/n)\), since \(k\ge n/2\). The nonleading roots for the later row contribute \(O(e^{-cv/2})\).

For \(j\nmid h\), take \(C\eta<\pi/(2j)\). Then \(\sin(h\theta)=\sin(h\pi/j-h\delta)\) keeps the sign of \(\sin(h\pi/j)\) and is bounded away from zero. The normalized value at the previous root has sign \(-\operatorname{sgn}(\sin Z\sin(h\pi/j))\), as follows by expanding \(\cos(Z+h\theta)\) and using \(\cos Z=O(e^{-cv}+1/n)\). This gives (1).

For \(h=qj\) subtract \((-1)^q R^nF_n/b_n\) from \(R^{n+h}F_{n+h}/b_{n+h}\). Every branch acquires the multiplier
\[
             (R/\zeta_\omega)^h-(-1)^q=O(|h|u).
\]
In fact \(R\omega/\zeta_\omega=1+O(u)\) and \(|h|u\le\eta\). The entire nondominant contribution is thus \(O(|h|u e^{-cv})\). The main pair, divided by \(2|c_+|\), is
\[
       (\cos(h\theta)-(-1)^q)\cos Z-\sin(h\theta)\sin Z .
\]
Its first term is \(O((hu)^2)\), its second has size at least \(c'|h|u\) and sign \((-1)^q\operatorname{sgn}(h\sin Z)\). The slit error is \(O(1/n)\le O(|h|u/L)\). Choose \(L\) sufficiently large for these latter errors, then decrease \(\eta\) for the quadratic error and the bounded-\(v\) estimates. This proves (1) on the overlap and on its whole domain.

Applying the sign rule at either row excludes an extra intervening root. The fixed-rank statement follows from the positive limit of \(|x_{n,k}|/n^j\) in the exterior theorem. As a further consequence of (2), for any same-residue sequence \(j\mid h\ne0\), \(|h|=o(n)\), and fixed exterior rank \(k\),
\[
   \frac{|x_{n+h,k}|-|x_{n,k}|}{h n^{j-1}}
       = j\frac{\kappa j!(g/j)^j}{\lambda_{j,r,k}}+o(1).
\]
Here use (2) with its actual error \(O_L(|h|u+1/n)=o(1)\), the derivative of the later row in the same \(v\)-coordinate, and the mean value theorem. The resulting root displacement is \(-hu(1+o(1))\). Differentiating \(\kappa j! n^j/v^j\) gives the display, uniformly on compact positive parameter ranges.
