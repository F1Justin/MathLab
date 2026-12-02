# Every finite Gamma shape has the full interlacing window at its exterior roots

Use \(j\ge2\), \(P_n\), \(F_n\), and the independent positive compact ranges of \(a,\kappa\) from the [exterior-root theorem](fixed-cutoff-exterior.md). There are common \(B,N\) such that for \(n\ge N\), every negative root \(x\le-B\) of \(P_n\), and \(1\le |h|\le j\),
\[
                  \operatorname{sgn}\frac{P_{n+h}(x)}{P'_n(x)}
                      =-\operatorname{sgn}h .                            \tag{1}
\]
In particular every two rows in the window \(n,\ldots,n+j\) strictly alternate throughout the exterior region, with one root of the other row between any two of its consecutive exterior roots. All these roots are already known to be simple, and there are no nonreal zeros outside the same disk. The bounded interior can have different behavior.

Equation (2) of the exterior theorem also has an adjacent **same-residue gap**. For \(n=jm+r\), fixed \(k\), and \(A_{j,r,k}=\kappa j!(g/j)^j/\lambda_{j,r,k}\),
\[
 \frac{|x^{\rm exterior}_{n+j,k}|-|x^{\rm exterior}_{n,k}|}{n^{j-1}}
               = j^2 A_{j,r,k}+o(1).                                      \tag{2}
\]
The estimate is uniform on the positive compact parameter ranges.

## Separating the residues on a bounded scaled interval

Let \(E_s=E_{j,s}\) be the \(j\)-sections of \(e^z\). At any negative zero \(\alpha\) of \(E_r\),
\[
       \frac{E_s(\alpha)}{E'_r(\alpha)}>0\quad(s>r),
       \qquad
       \frac{E_s(\alpha)}{E'_r(\alpha)}<0\quad(s<r).                    \tag{3}
\]
Here is the strictness argument. The cyclic phase ordering of the sections on the upper half-plane passes to \(e^z\) by approximation with \((1+z/M)^M\). Their phases satisfy \(\psi_0\ge\cdots\ge\psi_{j-1}\ge\psi_0-\arg z\), as in the [section proof](../elementary/mixed-high-sections.md). Simplicity follows from the pole and reconstruction argument of the exterior theorem. Consecutive sections have no common negative zero, including the cyclic pair. Indeed the sections of \(e^{\lambda z}\) are \(h_s(\lambda,x)=\lambda^s E_s(\lambda^j x)\). Every negative zero moves at speed \(-j\alpha/\lambda>0\) with \(\lambda\). Its differentiated identity has \(\partial_\lambda h_s=h_{s-1}\) for \(s>0\) and \(\partial_\lambda h_0=xh_{j-1}\); this is nonzero at a simple moving root.

If two nonadjacent sections vanished together, take the ordered phases at \(\alpha+i0\). A simple zero has half-integral phase in units of \(\pi\), and a nonvanishing value has integral phase. The two half-integral phases at a common zero either agree or differ by \(\pi\). If they agree, all intervening phases agree. If they differ by \(\pi\), the complementary cyclic interval has constant phase after the \(\pi\)-shift at the wrap. Either case forces an adjacent common zero. No such pair exists. For \(s>r\), \(E_s/E_r\) has nonpositive imaginary part on the upper half-plane, so its now nonzero residue is positive at \(\alpha\). For \(s<r\) the sign reverses. This gives (3).

Let \(v=nu>0\) be bounded. At any possible root in this region \(v\) stays away from zero after division by the exact monomial at zero. For a subsequence of fixed residue \(r\), write
\[
 H_r(v)=j^{1-a}(gv/j)^r E_r(-(gv/j)^j),\qquad
 (-1)^m F_n(v/n)/b_n(a)\ \longrightarrow\ H_r(v).
\]
Convergence is holomorphic on compact sets, thus includes the \(v\)-derivative. If \(0<|h|<j\), the later expression in the same \(n\)-scale converges after its own residue sign to \(H_s(v)\), \(s\equiv r+h\pmod j\). At a simple zero the derivative of the marking \(-(gv/j)^j\) is negative. Equation (3), together with the sign \((-1)^{\lfloor(r+h)/j\rfloor}\) at a wrap, proves (1). The physical derivative \(dx/du=j\kappa j!/u^{j+1}>0\) preserves this sign. Positive normalizing factors do so as well at a root.

For \(h=\pm j\), both limits vanish at the same points, so one further order is needed. The uniform slit estimate (4) of the exterior theorem has the refinement
\[
 \frac{F_n(u)}{b_n(a)}
  =\sum_\omega\zeta_\omega^{-n}
       \left(c_\omega+\frac{d_\omega}{n+a-1}\right)
       +O\left(n^{-2}\sum_\omega|\zeta_\omega|^{-n}\right),             \tag{4}
\]
with bounded analytic \(d_\omega(u)\). Subtract the first Taylor coefficient of the analytic local factor as well as its constant. The model coefficient ratio is \(b_n(a-1)/b_n(a)=(a-1)/(n+a-1)\), using zero for the positive-degree coefficients at \(a=1\). The remaining factor is \(O(|1-z/\zeta_\omega|^2)\), improving the same circle and slit bounds by \(1/n\). For \(u=v/n\), (3) of that theorem yields \(\zeta_\omega^{-h}=-1-(h/j)g\omega v/n+O(n^{-2})\) when \(h=\pm j\). The terms involving \(d_\omega\) therefore cancel to order \(1/n^2\) in the sum of the two normalized rows. Consequently
\[
 n(-1)^m\left(\frac{F_{n+h}(v/n)}{b_{n+h}(a)}
                       +\frac{F_n(v/n)}{b_n(a)}\right)
                   \longrightarrow -h v H'_r(v).                      \tag{5}
\]
This is uniform on bounded complex disks. At an actual root of \(F_n\), the right side is bounded away from zero for each fixed scaled rank, with the sign required in (1) after division by the derivative. For \(h=j\), denote the two roots in this common \(n\)-scale by \(v_n,v'_n\), both tending to the same \(v_*>0\) for fixed parameters. The mean value theorem, holomorphic convergence of the derivatives and (5) give \(n(v'_n-v_n)=-jv_*+o(1)\). Substitution in \(|x|=\kappa j! n^j/v^j\) proves (2). Compactness gives the uniform forms, with \(v_*\) evaluated at the current parameters.

## The whole remaining exterior

Take \(u\) real positive, \(u\le u_0\), \(nu\ge L\), using the small radius and sufficiently large \(L\) of the exterior theorem. Write \(\theta=\arg\zeta_+\), \(R=|\zeta_+|\), \(Z=n\theta-\arg c_+\). The real exterior zero is simple and is the unique zero in the small neighborhood of its corresponding cosine zero. Thus \(\sin Z\) has modulus bounded below there. The sign of the \(u\)-derivative of \(F_n\) at the zero agrees with the derivative of \(\cos Z\), namely with \(\sin Z\), since \(Z'<0\) and the real signs on both sides of that neighborhood agree with the cosine. The positive normalization can be dropped at the zero.

For \(0<|h|<j\), \(\sin(h\theta)\) has the sign of \(h\) and is bounded away from zero on the entire small exterior \(u\)-interval. The same coefficient formula for \(n+h\), multiplied by the appropriate positive powers of \(R\), gives \(\cos(Z+h\theta)+O(e^{-cnu}+1/n)\) after removal of a uniformly positive amplitude. At the earlier root \(\cos Z=O(e^{-cnu}+1/n)\), so this has sign \(-\operatorname{sgn}(h)\operatorname{sgn}(\sin Z)\).

For \(h=\pm j\), instead take
\[
 R^{n+h}\frac{F_{n+h}}{b_{n+h}(a)}+
 R^n\frac{F_n}{b_n(a)} .
\]
The \(\omega\)th leading term of the coefficient expansion now carries the multiplier \(1+(R/\zeta_\omega)^h=O(u)\) for **every** branch, including the nondominant ones, since all \(\omega^j=-1\). Their combined error is \(O(u e^{-cnu})\). The two approximation remainders are \(O(1/n)\), at most \(O(u/L)\). After division by \(2|c_+|\), the main pair contributes
\[
             (1+\cos h\theta)\cos Z-(\sin h\theta)\sin Z .
\]
Here \(1+\cos h\theta=O(u^2)\) and \(|\sin h\theta|\ge c'u\), with the sign of \(h\), by the strictly negative angular derivative at \(u=0\). On taking \(u_0\) small, \(L\) large, and \(n\) large, the second term gives the strict sign on this full range. At the earlier root the added \(F_n\) is exactly zero. This proves (1). Applying it with both signs of the shift gives the stated strict alternation: the values change signs on two consecutive roots of either polynomial, and two consecutive intervening roots of the other polynomial would force a further root of the first between them.
