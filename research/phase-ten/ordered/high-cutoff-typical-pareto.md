# A Pareto law for the logarithmic size of the Gamma zeros at large cutoff

Put \(Y_j(w)=e^w-P_j(w)\), \(P_j(w)=\sum_{k<j}w^k/k!\) (the sum starts at zero). In the order of limits \(n\to\infty\), \(\kappa\to\infty\), let \(S_j\) have the zero law in the marking \(s=x/\kappa\). Its potential is \(-j\log\min_{Y_j(w)=1/s}|w|\), with Riesz normalization \(1/(2\pi)\). The measure is a probability and gives no mass to zero. [Fixed-cutoff typical law](typical-large-shape-law.md)

As \(j\to\infty\), the variables \(-j^{-1}\log|S_j|\) converge in distribution to the Pareto law on \([1,\infty)\) with survival \(1/a\) at \(a\ge1\). Moreover, all but \(O(\sqrt{\log j/j})\) of the mass belongs to one interval of the negative real axis. Actual finite rows have a corresponding bound. If \(N_{n,j,\kappa}\) counts their nonreal zeros with multiplicities, then
\[
 \limsup_{\kappa\to\infty}\limsup_{n\to\infty}
       \frac{N_{n,j,\kappa}}{\lfloor n/j\rfloor}
 \le 1-\frac{j}{\pi}\arctan\frac{\pi}{L_j}+O(j L_j^{-11}),
 \qquad L_j=j+12\sqrt{j\log j}.
\]
All estimates below are uniform for sufficiently large \(j\). The proof of the finite-row estimate uses negative real zeros detected by sign changes.

## A uniform inner ray

For \(L\ge L_j\) and \(|w|\le L+1\), the functions \(e^{-L}P_j(w)\) and their first two \(w\)-derivatives are \(O(L^{-12})\). Indeed each is bounded in modulus by \(e\Pr\{\mathrm{Pois}(L+1)<j\}\). The exponential Markov bound at negative parameter gives \(\Pr\{\mathrm{Pois}(b)\le j\}\le \exp(-(b-j)^2/(2b))\) for \(b\ge j\), using \(1-v+v\log v\ge (1-v)^2/2\) on \([0,1]\). When \(L\le2j\) the exponent is at least \(144j\log j/(4j+2)\). For \(L\ge2j\) it is at least \((L+1)/8\).

Write \(s=e^{-L+i\phi}\), \(-\pi\le\phi\le\pi\). For bounded \(|2\pi k-\phi|\), the map
\[
       w\longmapsto L+i(2\pi k-\phi)+\log(1+sP_j(w))
\]
has a unique fixed point in the disk of radius \(C L^{-12}\) about the displayed center. These disks lie in \(|w|\le L+1\) for sufficiently large \(j\). The map preserves each disk and has derivative \(O(L^{-12})\). Both \(L\)- and \(\phi\)-derivatives of the displacement from its center are \(O(L^{-12})\) by implicit differentiation.

The \(k=0\) solution bounds the minimum radius by \(|L-i\phi|+O(L^{-12})\). Any minimizer then satisfies \(\Re w=L+O(L^{-12})\) by the modulus equation, and \(|\Im w|^2\le\phi^2+O(L^{-11})\) by squaring. Its logarithm equation puts it in one of the contraction disks. An adjacent center can compete only close to \(\phi=\pi\) or \(-\pi\). There the difference of the two squared moduli has derivative of absolute value \(4\pi+O(L^{-11})\) and vanishes on the negative real ray by conjugation. Thus the minimum is unique away from that ray and exactly the conjugate pair attains it there. Its upper member is \(w_+(L)=L+i\pi+O(L^{-12})\); its angle \(\theta(L)\) has derivative \(-\pi/(L^2+\pi^2)+O(L^{-12})<0\).

The two-branch jump in the potential gives mass \((j/\pi)|d\theta|\) along the ray. Since \(\theta(\infty)=0\), for every \(L\ge L_j\),
\[
 \Pr\{|S_j|\le e^{-L}\}
   =\frac j\pi\theta(L)
   =\frac j\pi\arctan(\pi/L)+O(jL^{-13}).
\]
Taking \(L=aj\) gives survival \(1/a\) for \(a>1\). For \(a\le1\), monotonicity and \(a'\downarrow1\) give survival one. At \(L=L_j\) the missing mass is \(O(\sqrt{\log j/j})\).

## Counting actual real zeros before taking the shape limit

Fix \(j\) as above and \(M>L_j\). On the compact interval \(s=-e^{-L}\), \(L_j\le L\le M\), the limiting conjugate pair is simple with a uniform relative radius gap to every other zero. This follows locally by isolating the two roots inside a zero-free bounding circle, and globally by compactness. The perturbed denominators
\[
 D_{\kappa,s}(w)=1-sY_j(w)-(P_j(w)-1)/\kappa
\]
retain this pair and the gap for all sufficiently large finite \(\kappa\). The pair and its \(L\)-derivative converge uniformly by analytic root continuation on a finite cover. In particular the angle \(\theta_\kappa(L)\) of its upper member is strictly decreasing.

For fixed such \(\kappa\), expansion of \(D_{\kappa,s}^{-\kappa}\) at the two simple dominant roots, in the branch equal to one at the origin, gives
\[
 \frac{[w^n]D_{\kappa,s}(w)^{-\kappa}}
 {2(\kappa)_n\, |C_\kappa(L)|\,|w_+(L,\kappa)|^{-n}/n!}
  =\cos\!\left(n\theta_\kappa(L)-\arg C_\kappa(L)\right)+O_{j,M,\kappa}(n^{-1}).
\]
Here \(C_\kappa\) is the nonzero analytic leading coefficient of the singularity in the local variable \(1-w/w_+\). The errors are uniform by expanding the two analytic factors on a finite family of radially slit disks with the next root outside a common relative enlargement. The argument of \(C_\kappa\) has a bounded continuous derivative along this interval. Successive integer multiples of \(\pi\) in the phase therefore give alternating signs, producing at least \(n(\theta_\kappa(L_j)-\theta_\kappa(M))/\pi-O_{j,M,\kappa}(1)\) distinct negative zeros. The same count applies to the original rows since their scalar normalizations are positive and \(\kappa>0\). Divide by \(\lfloor n/j\rfloor\), take the row limit followed by the shape limit, and then let \(M\to\infty\). This yields the asserted bound with the stronger error \(O(jL_j^{-13})\).
