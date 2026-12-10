# Real-rootedness on the strict real side of the growing-threshold phase diagram

**Theorem.** Let \(P_{n,j}(t)\) count set partitions by the number of blocks of size at least \(j\). Put \(r=W(n)\), so \(re^r=n\). Suppose \(j/r^{3/2}\to b\in(0,\infty)\) and \(j/r\bmod1\to\alpha\) on the circle. Write \(\beta=\|\alpha\|\in[0,1/2]\). If
\[
                              b^2>\beta(1-\beta),
\]
then every sufficiently late row has exactly \(\lfloor n/j\rfloor\) simple negative zeros.

Together with the [nonreal count on the opposite strict side](../../quartic-colouring/threshold/critical-phase.md) and the [half-integer count](../../wide-board-interlacing/threshold/half-integer-count.md), this determines both open regions of the leading critical diagram. The equality curve requires comparison at a shrinking margin. The new step is to keep the phases of the first omitted angular periods when summing the outer coefficients.

## Inner ranks and the outer cases with absolute suppression

Use the shifted variable \(x=t-1\), and set \(d_0=n(1+r)/j^2\). For root indices \(O(d_0)\), use the central Lambert and Airy count in the [critical inner proof](../../../../papers/editions/growing-blocks/growing-blocks-proofs.tex). Its only condition on the secondary cells is a fixed gap at bounded mark amplitude. Under the strict phase hypothesis this gap follows from the [angular height inequality](../../quartic-colouring/threshold/critical-phase.md#which-secondary-can-win). For the period \(\ell\ne0\), if \(\beta_\ell=\|\ell\alpha\|\), then the maximum possible quadratic advantage in units of \(2\pi^2/b^2\) is \(\beta_\ell(1-\beta_\ell)\le|\ell|\beta(1-\beta)\). The Lambert height advantage is no greater. The finite competition gap is therefore bounded below by a positive constant. The central count and sign changes, including at the fold, carry over with this gap. They isolate every root of bounded relative index as simple and real.

For the outer count let \(k/d_0\to\infty\), \(1\le k<D=\lfloor n/j\rfloor\), and use the positive coefficient saddle
\[
\begin{gathered}
 m=n-jk,\qquad H(z)=\sum_{a\ge0}\frac{j!z^a}{(j+a)!},\qquad
 \nu(s)=s(\log H)'(s),\qquad V(s)=s\nu'(s),\\
 se^s+k\nu(s)=m,\qquad \sigma^2=s(1+s)e^s+kV(s),\qquad
 d=\frac{(j+\nu(s))^2}{\sigma^2}.
\end{gathered}
\]
The [outer-circle proof](../../../../papers/editions/growing-blocks/growing-blocks-proofs.tex) gives the desired count for \(m\le j^2/(20\log j)\) by real curvature and monomial dominance. For larger residuals it handles \(d\to d_*\in(0,\infty]\) because the error from the other angular cells in the coefficient integral tends to zero at each neighboring integer offset. These parts use no lower bound on \(b\) beyond \(b>0\). For \(d\to0\), the same proof suffices if \(s/r\to0\), using its absolute angular loss bound, or if \(s\) is bounded. Throughout the small-curvature regime \(dk\to\infty\) follows from \(k/d_0\to\infty\) and \(\sigma^2=O(nr)\), and \(d(D-k)\to\infty\) follows from \(\sigma^2=O(m(1+s))\) and \(j/(1+s)\to\infty\).

We can also use absolute suppression whenever \(s\ge c r\) for a fixed \(c>0\) and \(r-s\ge(9/4)\log r\). In this range \(se^s=o(n)\) and \(k\nu(s)=O(n/r^2)\), so \(k\sim n/j\). It follows that \(kV(s)\asymp n/r^2\) and
\[
                       \sigma^2=O(n/r^{5/4}).
\]
For a real offset \(|h|=O(1/d)\), the shifted saddle satisfies \(S/s=1+O(1/j)\) and \(k+h\sim k\). The estimates hold uniformly there, since \(S-s=O(r/j)=o(1)\) and the variance ratio tends to one. Outside the central arc of half-width \(\eta/s\), the \(H\) factors alone cost a loss \(\gg (k+h)V(S)/S^2\) in the log modulus, as follows from the zero and one masses of the positive \(H\)-tilt. Its product with \(d\) is \(\gg r^{1/4}\), so the usual absolute estimate beats the primary coefficient Fourier term, including at frequency \(\pi\). This also handles subsequences with limiting \(s/r>0\) and the stated displacement.

It remains to treat, along an outer subsequence,
\[
 d\to0,\qquad 0\le r-s\le(9/4)\log r.
 \tag{1}
\]
In (1), \(\sigma^2\sim s^2e^s\), \(d\) is exponentially small in \(r\), and
\[
       d e^s/s\longrightarrow b^2,\qquad
       j/s-j/r=O(\log r/\sqrt r)=o(1),\qquad
       k/\sigma^2=O(r^{-1/4}).
 \tag{2}
\]
For the variance comparison, \(kV(s)=O(n/r^2)\) while \(s^2e^s\gg n/r^{5/4}\). For the last bound use \(k\le n/j\).

## Analytic pieces of the coefficient at a complex index

For \(|h|\le120/d\) let \(w_0(h)\) be the central saddle in \(\log(z/s)\) for
\[
 E_h(w)=e^{s e^w}-1+(k+h)\log H(s e^w)-(m-jh)(\log s+w).
\]
The branch of \(\log H\) is analytic for \(|z|\le2s\), where \(H(z)=1+O(s/j)\). The inverse near the positive saddle gives \(w_0=O(1/j)\) and
\(\partial_w^2 E_h(w_0)=\sigma^2(1+o(1))\). Indeed the shift in the first derivative at zero is \(h(j+\nu(s))\) and \(|h|j/\sigma^2=O(1/j)\). On that scale the relative variance changes by \(O(s/j)+O(|h|(s/j)/\sigma^2)=o(1)\). These estimates justify the analytic inverse by contraction, with the same estimates on any fixed enlargement of the \(1/d\) disk.

Choose \(K=(2L+1)\pi\) with fixed \(L\) sufficiently large, then a small fixed \(\eta>0\). Write \(\theta_\ell=2\pi\ell/s\) for \(-L\le\ell\le L\). Let \(A_\ell(h)\) be the holomorphic coefficient piece
\[
 \frac{(j!)^{-(k+h)}}{2\pi\Gamma(k+h+1)}
       \int_{-\eta/s}^{\eta/s}
          \exp E_h\bigl(w_0(h)+i\theta_\ell+i u\bigr)\,du .
 \tag{3}
\]
At real supported integer offsets these are disjoint arcs of the ordinary Cauchy coefficient circle at \(S=s e^{w_0(h)}\). The central piece is nonzero on the complex disk. Its analytic logarithm \(f(h)=\log A_0(h)\) is real on real \(h\) and satisfies
\[
                f''(h)=-d(1+o(1))
 \tag{4}
\]
uniformly on \(|h|\le100/d\). For (4), on the central arc the third angular derivative is \(O(s\sigma^2)\), so small fixed \(\eta\) gives Gaussian domination. Uniform Gaussian evaluation gives the exponential of the central saddle times \((2\pi\,\partial_w^2 E_h(w_0))^{-1/2}(1+o(1))\) and the scalar in (3) without \(1/(2\pi)\). The saddle value has second derivative \(-(j+\nu(S))^2/\sigma^2(h)\). The Gaussian logarithm and its analytic relative error have bounded logarithm \(O(r)\) and second derivative \(O(rd^2)=o(d)\) on the smaller disk by Cauchy's bound. The factorial term has second derivative \(O(1/k)=o(d)\). The arcs at \(\ell=0\) are conjugation symmetric for real \(h\), and their central Gaussian is positive there.

The complement of the arcs in (3), at real supported \(|h|\le40/d\), contributes at most \(|A_0(h)|e^{-90/d}\) after taking \(L\) large. For \(|s\theta|>K\) the radial Bell loss starts at \((K^2/2+o(1))e^s/s\), increasing away from zero in the radial bound. Equation (2) makes the scaled loss as large as desired by choosing \(K\). For \(|s\theta|\le K\) but outside the arcs, the distance from \(S\sin\theta\) to \(2\pi\mathbb Z\) stays at least \(\eta/2\), since \(S/s=1+O(1/j)\). The Bell loss is then \(\gg_\eta e^s\). The \(H\) factors contribute no positive log-modulus difference on the real coefficient circle. All prefactors cost \(\exp(O(r))\), absorbed because \(rd=o(1)\).

## An upper bound with the secondary frequency retained

For each fixed \(\ell\ne0\), set
\[
  -L_\ell+iT_\ell=E_0(i\theta_\ell)-E_0(0),\qquad
   L_\ell\ge(2\pi^2\ell^2-o(1))e^s/s .
\]
The bound on \(L_\ell\) follows by expanding the Bell term at \(\theta_\ell=2\pi\ell/s\). The real log-modulus contribution from \(H\) has the same sign. Uniformly on \(|h|\le100/d\),
\[
 E_h(w_0+i\theta_\ell)-E_h(w_0)
       =-L_\ell+iT_\ell+i j\theta_\ell h+o(1/d).
 \tag{5}
\]
The \(m-jh\) term supplies the displayed linear frequency exactly. For \(|w|\ll1/j\), the \(w\)-derivative of \(e^{s e^{w+i\theta_\ell}}-e^{s e^w}\) is \(O_\ell(e^s)\): the difference of the two exponential arguments is \(2\pi i\ell+O_\ell(1/s+|w|)\). The difference of the two \(H\) logarithms and its \(w\)-derivative are \(O_\ell(1/j)\), from the \(O(s/j)\) bound on their radial derivatives and \(|\theta_\ell|=O_\ell(1/s)\). Thus the unscaled remainder in (5) is \(O_\ell(e^s/j+k/j^2+|h|/j)\). Multiplying by \(d\) gives \(O(r^{-1/2}+r^{-1/4}+1/j)=o(1)\) by (2).

The same derivative comparisons give
\[
 |\partial_w E_h(w_0+i\theta_\ell)|=O_\ell(e^s+k/j),\qquad
 \partial_w^2 E_h(w_0+i\theta_\ell)=\sigma^2(1+o(1)).
\]
For the second formula the relative Bell difference is \(O_\ell(1/s+s/j)\), and the \(H\) contribution is \(o(\sigma^2)\) in (1). On the entire secondary arc the third derivative is \(O_\ell(s\sigma^2)\). Taylor's formula and small \(\eta\) bound the change in real exponent along the arc by \(O_\ell(e^s+k/j)|u|-c\sigma^2 u^2\), with \(c>0\). Its largest possible increment is \(O((e^s+k/j)^2/\sigma^2)=o(1/d)\), since \(j(e^s+k/j)/\sigma^2=O(r^{-1/2}+r^{-1/4})\). Combining this with (5) and the central normalization gives the uniform complex estimate
\[
 \left|\frac{A_\ell(h)e^{-ij\theta_\ell h}}{A_0(h)}\right|
                    \le \exp[-L_\ell+o(1/d)] .
 \tag{6}
\]

## Fourier comparison and the full root count

Use the central interpolation \(F(h)=f(h)-f(0)-f'(0)h\). Choose the real tilt \(\gamma=o(1)\) of the [two-frequency circle argument](../../../priority-frontier/partitions/discrete_saddle_circles.md), with its primary stationary action \(E_\omega^*\) satisfying \(\Im E_\pi^*=0\). On \(0\le\omega\le\pi\),
\[
               d\Re E_\omega^*=(\gamma^2-\omega^2)/2+o(1).
\]
The central sum has the right-half-plane comparison in that proof. Its coefficient tails beyond a half-integer \(T=30/d+O(1)\) are exponentially smaller. The same holds for the true tails by positive log-concavity and the relative \(o(1)\) comparison of the central and true coefficients at the cutoff and its neighbors. The latter comparison follows by (2), (6), and the omitted-arcs bound. In the central range, replacing the outside-arc remainder costs \(\exp[-(90-o(1))/d]\) after summation.

For a fixed secondary \(\ell\), its sum on \(|h|<T\) at angle \(\omega\) has log modulus at most
\[
 -L_\ell+\frac{\gamma^2-\|\omega+j\theta_\ell\|_{2\pi}^2+o(1)}{2d},
 \tag{7}
\]
where \(\|\cdot\|_{2\pi}\) is distance to \(2\pi\mathbb Z\). To prove (7), take \(\xi\in[0,2\pi]\) representing the combined frequency \(\omega+j\theta_\ell\). At integer \(h\) the remaining factor \(A_\ell(h)e^{-ij\theta_\ell h}/A_0(h)\) is the holomorphic function bounded in (6). Sum its product with \(\exp(F(h)+(\gamma+i\xi)h)\) using the residue kernel \(1/(e^{2\pi i h}-1)\) on the rectangle with sides \(\Re h=\pm T\) and horizontal heights \(\xi/d+1\) and \((\xi-2\pi)/d-1\). On the upper edge the kernel is bounded, and on the lower edge it costs a factor of order \(\exp(2\pi\Im h)\). The scaled quadratic \(d F(h)=-(d h)^2/2+o(1)\) from (4), completing the real square, gives losses \(\xi^2/(2d)\) and \((2\pi-\xi)^2/(2d)\), respectively, with common upper scale \(\gamma^2/(2d)\). The vertical edges have a much larger quadratic loss. All lengths contribute \(o(1/d)\) in the logarithm. This proves (7), including frequencies near zero.

Now (2) implies \(j\theta_\ell\bmod2\pi\to2\pi\ell\alpha\). Uniformly in \(\omega\), the largest quadratic advantage in (7) is bounded by
\[
 \omega^2-\|\omega+j\theta_\ell\|_{2\pi}^2
      \le4\pi^2\beta_\ell(1-\beta_\ell)+o(1)
      \le4\pi^2|\ell|\beta(1-\beta)+o(1).
\]
On the other hand \(d L_\ell\ge2\pi^2 \ell^2 b^2+o(1)\). The strict hypothesis makes (7) smaller than the primary modulus by a fixed positive exponential margin in \(1/d\), uniformly on the semicircle. Thus the secondaries preserve the central right-half-plane comparison. The true polynomial has winding \(k\) on the chosen circle, exactly as in the central two-frequency proof.

This gives the required circle for every outer index, by subsequences across the saddle regimes above. Combine it with the bounded-relative-index count. If a multiple or nonreal zero persisted, its shifted modulus rank would either be bounded relative to \(d_0\) and excluded by the inner count, or have unbounded relative rank. In the latter case the two successive outer counts isolate it alone, with multiplicity one, between two circles centered at zero. Use a circle beyond the entire row for the count at the last rank. Conjugation forces each isolated root to be real. In the original variable, positive coefficients and positive constant term force every real root to be strictly negative.
