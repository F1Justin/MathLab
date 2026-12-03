# Actual inner Turán anchors throughout the high-density phase

At threshold four and physical activity one, fix \(\epsilon>0\) and an inner root count \(K\). Take \(n\) labels, \(e=n-b\) eligible, with \(e/n\ge2/3+\epsilon\). Use the actual upper, lower and twice-lower rows \(U,L,D\) and the updated rows \(U^*,F\) from the [sampled deletion identity](dense-physical-inner-anchors.md). Set
\[
 T=\binom{e-1}{2}L^2-\binom{e-4}{2}UD,\qquad
 N=n-3b-6,\quad R=\sqrt N,\quad d=b/N,\quad
 s=R-\tfrac12+3d+3d^2 .
\]
Let \(a_1<a_2<\cdots\) be the positive simple zeros of \(\Phi(u)=\sum_{k\ge0}(-u)^ke^{-k^2/4}/k!\). For all sufficiently large \(n\), the \(K\) rightmost negative roots \(z_{n,i}\) of \(F\), counted outwards from zero, are simple. Uniformly over the indicated defect counts and \(1\le i\le K\),
\[
  -e^s z_{n,i}=a_i+o(1),\qquad
  \frac{N\,T(z_{n,i})}{L(0)U^*(0)}
         =\frac94[a_i\Phi'(a_i)]^2+o(1)>0.                            \tag{1}
\]
The corresponding roots of \(L\) and \(U^*\) have magnitude \(|z_{n,i}|(1-3/(2R)+o(1/R))\). Each of the three rows has precisely its first \(K\) negative roots and no further complex zeros in \(|t|<C e^{-s}\) for \(a_K<C<a_{K+1}\). The theorem allows every fixed density strictly above the [composition threshold](eligible-density-transition.md), including the full eligible set.

The final two sections give the physical interval \(N(1-\eta)=O(1)\) and strict positivity of \(T\) throughout every compact inner marking interval, with an explicit limit for the curvature between samples as well.

## The positive coefficient array

For a row with \(H\) ineligible labels let \(J\) be its eligible count minus \(2H\), so its total size is \(J+3H\). The rows used below have \(J=N+O(1)\), \(H=b+O(1)\). Write \(h_v(\lambda)=[x^v]\exp(\lambda x+x^2/2)\), and define
\[
\begin{split}
 H_H(x;\lambda)&=H![z^H]\exp\{z(\lambda+x+x^2/2)+z^2(1+x)/2+z^3/6\},\\
 A_{J,H}(\lambda)&=2^H[x^{J+2H}]e^{\lambda x+x^2/2}H_H(x;\lambda).
\end{split}                                                           \tag{2}
\]
All coefficients in these expressions are nonnegative for \(\lambda\ge1\). The true normalized row at \(t=-u e^{-s}\) is
\[
       \sum_{k\ge0}\frac{t^k}{k!}
                         \frac{A_{J,H}(1+k)}{A_{J,H}(1)}
                    +o(R^{-1})                                        \tag{3}
\]
locally uniformly in \(u\). To see its origin, put
\[
 P(x,z)=x+z+(x+z)^2/2+\big[(x+z)^3-x^3\big]/6 .
\]
The two-color partition generating function is \(\exp[(1-t)P(x,z)+t(e^{x+z}-1)]\). Expand \(e^{t e^{x+z}}\). Replacing \(1-t\) by one in each remaining small block gives exactly (2) with \(\lambda=1+k\). Each coefficient monomial contains at most the total number of labels in these blocks. Accordingly the absolute replacement error, including \(e^{-t}\), is at most \(O(n|t|e^{2n|t|})\) times the positive majorant of the series (3). That majorant is uniformly bounded on each disk, as proved below.

Passing to a subsequence, let \(b/N\to d_0\ge0\). The assumed density bounds \(d_0\) on a compact interval. The elementary involution recurrence for \(r_m(\lambda)=m h_m(\lambda)/h_{m-1}(\lambda)\) gives
\[
  \frac{\lambda+\sqrt{\lambda^2+4m-4}}2\le r_m(\lambda)
        \le\frac{\lambda+\sqrt{\lambda^2+4m}}2,\qquad \lambda\ge1 .
\]
In particular \(\partial_\lambda\log h_m(\lambda)=m/r_m(\lambda)\le\sqrt m\). At fixed \(k\), integration gives
\[
 \frac{h_m(1+k)}{h_m(1)}
  =\exp\{k(\sqrt m-\tfrac12)-k^2/4+O_k(m^{-1/2})\}.                  \tag{4}
\]
These estimates follow by the [two-sided recurrence induction](dense-physical-inner-anchors.md).

## How many eligible positions remain unused

Call \(i\) the difference between \(2H\) and the exponent of \(x\) in a monomial of \(H_H(x;\lambda)\). First give the coefficient of \(x^{2H-i}\) the weight \(2^H R^{-i}\). Its generating function in \(v^i\) is
\[
 Z(v)=H_H(R/v;\lambda)/[((R/v)^2/2)^H].
\]
At each fixed \(v>0\) and \(\lambda\ge1\),
\[
 \frac{\log Z(v)}{R}\ \longrightarrow\ 2d_0v+2d_0^2v^3.             \tag{5}
\]
Indeed put \(x=R/v,\ P_1=\lambda+x+x^2/2,\ P_2=1+x\). Relative to \(P_1^H\), the polynomial value in (2) has expansion
\[
  \sum_{a,c\ge0}\frac{(H)_{\underline{2a+3c}}}{a!c!}
           \left(\frac{P_2}{2P_1^2}\right)^a
           \left(\frac1{6P_1^3}\right)^c ,
\]
with the falling factorial zero at unavailable counts. It is bounded above by \(\exp(L_2+L_3)\) for \(L_2=H^2P_2/(2P_1^2)\), \(L_3=H^3/(6P_1^3)\). These satisfy \(L_2/R\to2d_0^2v^3\), \(L_3=O(1)\). When \(d_0>0\), retain only \(c=0\) and \(a\le 2(L_2+1)\). The ratio \((H)_{\underline{2a}}/H^{2a}\) is bounded below by a positive constant there since \(a=O(R)\), \(H\asymp R^2\). This part is at least a constant times \(e^{L_2}\) by Markov's bound for a Poisson variable of mean \(L_2\). When \(d_0=0\) the term \(a=c=0\) already suffices. Finally \((P_1/(x^2/2))^H\) contributes \(2d_0v\) in (5).

Under the corresponding probability law, \(i/R\) concentrates at
\[
                         \gamma=2d_0+6d_0^2.                            \tag{6}
\]
For example, for an upper deviation apply Markov's bound with \(v=e^\theta>1\), divide (5) by \(Z(1)\) in the exponential moment, and take a sufficiently small fixed \(\theta>0\). The derivative of the limiting logarithm at \(\theta=0\) is \(\gamma\). The lower deviation follows with \(\theta<0\). Both deviations are exponentially small in \(R\).

In the coefficient \(A_{J,H}(\lambda)\) the original power \(R^{-i}\) is replaced by \(h_{J+i}(\lambda)/h_J(\lambda)\). For fixed \(\lambda\) their quotient is at most \(e^{C_\lambda i/R}\) everywhere and at least \(c_{M,\lambda}>0\) for \(i\le MR\), by multiplying the bounds on \(r_m(\lambda)/m\). Thus (6) remains valid for the true probability weights, with convergence in every fixed moment of \(i/R\). To control the upper tail, at any fixed \(v>1\), \(Z(v)\le e^{C_v R}\) by (5), and above \(MR\) the factor \(v^{-i}\) absorbs \(e^{C_\lambda i/R}\). This also gives uniform integrability of \(\exp(C i/R)\) for each fixed \(C\).

We will need a weaker uniform fact for increasing \(\lambda=1+k\) with \(k\le L R\), where \(L\) is fixed. In this range the true weights satisfy \(\mathbb E_\lambda i=O_L(R)\). Indeed the replacement quotient is at most \(C_L^i\) by the upper bound on \(r_m(\lambda)\). At every fixed \(v>0\) the same elementary upper bound for \(Z(v)\) is \(e^{C_{L,v}R}\), since \(\lambda=O_L(R)\), \(P_1/(x^2/2)=1+O_{L,v}(1/R)\) and \(L_2=O(R)\). The coefficient at \(i=0\) is one in this normalization. Therefore the probability above \(i\ge M R\) has a geometric tail by testing at a fixed \(v>C_L\) and choosing \(M\) large.

## The marking tilt and the two finite row shifts

Let \(A^0_{J,H}(\lambda)\) denote (2) with \(H_H(x;1)\) and the same outside factor \(e^{\lambda x+x^2/2}\). For each fixed \(k\), using (4) at \(m=J+i\) and then (6) for the baseline law at \(\lambda=1\) gives
\[
 e^{-k(R-1/2)}
 \frac{A^0_{J,H}(1+k)}{A_{J,H}(1)}
                  \longrightarrow \exp(k\gamma/2-k^2/4).             \tag{7}
\]
Indeed \(\sqrt{J+i}-R\to\gamma/2\) in probability, and the global upper bound on the logarithmic derivative provides the uniformly integrable majorant \(e^{C_k(1+i/R)}\).

For either array, ratios at a fixed upward index shift \(l\) are positive averages of \(h_{J+i+l}(\lambda)/h_{J+i}(\lambda)\). For fixed \(\lambda,l\), the recurrence bounds yield, uniformly on \(i\le MR\),
\[
 R\left[R^l\,\frac{h_{J+i+l}(\lambda)}{h_{J+i}(\lambda)}-1\right]
             =\frac l2(\lambda-i/R)+O_{M,l,\lambda}(R^{-1}).
\]
For larger \(i\), the absolute left side is bounded by a constant times \(1+i/R\), since \(i\le2H=O(N)\). The same assertions apply to \(A^0\) using the polynomial at \(\lambda=1\) with the true coefficient weights at \(\lambda\). Consequently
\[
 R\left[R^l\,\frac{A_{J+l,H}(\lambda)}{A_{J,H}(\lambda)}-1\right]
                       \longrightarrow \frac l2(\lambda-\gamma).       \tag{8}
\]
At \(1\le\lambda\le1+LR\), the absolute left side of (8) is \(O_{l,L}(1+\lambda)\). Indeed each individual \(Rr_{J+i+j}(\lambda)/(J+i+j)\) is bounded by a fixed constant and differs from one by \(O_L(\lambda/R+(i+j+1)/N)\). Use \(\mathbb E_\lambda i=O_L(R)\).

Increasing the number of ineligible labels at fixed \(J\) gives the exact recurrence
\[
\begin{split}
 A_{J,H+1}={}&A_{J,H}+2A_{J+1,H}+2\lambda A_{J+2,H}\\
 &+4H(A_{J+3,H-1}+A_{J+4,H-1})
                 +8\binom H2 A_{J+6,H-2}.
\end{split}
\]
Terms with negative indices in \(H\) are omitted. This is the derivative in \(z\) of (2); for \(A^0\) replace the displayed scalar \(\lambda\) by one. The recurrence gives monotonicity in \(H\). In the range \(\lambda\le1+LR\), each upward shift of size \(l\) costs at most \((C_L/R)^l\), directly from the scalar coefficient ratios. Thus \(1\le A_{J,H+1}/A_{J,H}\le1+C_L/R\), also for \(A^0\). For each fixed \(\lambda\), the leading coefficients of these shifts in (8) and the preceding \(H\)-ratio give
\[
        R\left[\frac{A_{J,H+1}(\lambda)}{A_{J,H}(\lambda)}-1\right]
                              \longrightarrow 2+4d_0 .                \tag{9}
\]
The contribution \(4d_0\) comes from \(A_{J+3,H-1}\); the \(J+4\) and \(J+6\) terms tend to zero after multiplication by \(R\).

Restoring the singleton tilt in the ineligible labels gives the exact series
\[
 \frac{A_{J,H}(1+k)}{A^0_{J,H}(1+k)}
 =\sum_{\ell=0}^H \binom H\ell(2k)^\ell
           \frac{A^0_{J+2\ell,H-\ell}(1+k)}{A^0_{J,H}(1+k)}.
\]
This is the expansion of \(e^{kz}\) in (2). A fixed term tends to \((2d_0k)^\ell/\ell!\) by (8) and the \(H\)-ratio estimate. When \(d_0=0\) bounded \(H\) is allowed and the missing terms tend to zero. For fixed \(L\), \(k\le LR\), the termwise bound \([2Hk(C_L/R)^2]^\ell/\ell!\) follows from monotonicity in \(H\) and the scalar index-shift bound. Hence at fixed \(k\) the restoration multiplier tends to \(e^{2d_0k}\). Combining with (7) and \(\gamma/2+2d_0=3d_0+3d_0^2\) proves
\[
      e^{-ks}\frac{A_{J,H}(1+k)}{A_{J,H}(1)}
                        \longrightarrow e^{-k^2/4}.                   \tag{10}
\]

## Uniform summation and the physical samples

For \(k\le LR\), the left side of (10) is at most \(C_L e^{C_L k}\). The ineligible restoration was just bounded by such an exponential. For (7) before restoration the base expectation is at most \(e^{Ck}\mathbb E[e^{k i/(2R)}]\) by the scalar logarithmic derivative bound. Below \(i=MR\) this is at most \(e^{C_M k}\). Above \(MR\) use \(e^{ki/(2R)}\le e^{Li/2}\) and the exponential upper-tail estimate following (6), testing \(Z(v)\) at a fixed \(v>e^{L/2+1}\) and then enlarging \(M\). Thus the contribution from that tail is bounded independently of \(k\) after the factor \(e^{Ck}\).

For larger \(k\) one can bound the entire positive bivariate coefficient in (2) directly at \(x=R/2,\ z=1\). Its denominator at \(\lambda=1\), expressed as a bivariate coefficient before the common factor \(2^H H!\), is at least \(h_J(1)/(2^H H!)\). The single term with \(\lfloor J/2\rfloor\) pairs gives \(h_J(1)\ge J^{-J/2}\) for \(J\ge1\). Since \(J=N+O(1)\), \(H=O(N)\) and \(H!/R^{2H}\le (H/N)^H\) for \(H>0\), the resulting estimate for (10) is
\[
                         \exp\{C_0 N-kR/3\}
\]
for all sufficiently large \(N\), with \(C_0\) uniform under the density condition. Fix \(L>6C_0+1\); the sum over \(k>LR\) against \(|u|^k/k!\) is then exponentially small even after multiplication by \(R\). Together these bounds prove the majorant required for (3) and justify (10) under the sum.

The same bounds pass the first differences through (3). At fixed \(k\), (8) implies that changing \(J\) to \(J+l\) in the normalized coefficient in (10) multiplies it by \(1+lk/(2R)+o(R^{-1})\). Changing \(H\) to \(H+1\) multiplies it by \(1+o(R^{-1})\) by (9), whose limit is independent of \(\lambda\). For \(k\le LR\), the scaled ratio differences are bounded respectively by \(C_L(1+k)\) and \(C_L\) by the uniform estimates after (8) and (9). Fixed decreasing changes in \(H\) are handled by taking reciprocals. For \(k>LR\) use the bivariate bound separately on the two neighboring arrays. This gives locally uniform convergence of each normalized row to \(\Phi\). Its first difference, multiplied by \(R\), tends to \((l/2)u\Phi'(u)\) for a change of \(l\) in \(J\) and any bounded change in \(H\). The scale \(s\) used in these comparisons is the same physical one for all three rows.

For \(F\) the indices are \((J,H)=(N,b+1)\), for \(L\) they are \((N+3,b)\), and for \(U^*\) they are \((N+3,b+1)\). The simple positive zeros of \(\Phi\) and the absence of further complex zeros follow from its [separated real-rooted Jensen polynomials](dense-physical-inner-anchors.md). Rouché locates the actual first \(K\) roots of all three rows. At each zero of \(F\), both neighboring normalized row values times \(R\) converge to \((3/2)a_i\Phi'(a_i)\). Their exact product equals \((1-z_{n,i})T(z_{n,i})/[L(0)U^*(0)]\). This proves (1); uniform derivative convergence and the mean value theorem give the relative gaps. The subsequential choice of \(d_0\) disappears after centering by \(s\), so the conclusions are uniform in the full indicated density interval.

## A physical activity interval below one

All conclusions of (1), including the root gap and the zero count, remain uniform for \(0\le \sigma=N(1-\eta)\le C\), for each fixed \(C\). Use the same activity in all five rows, and replace \(s\) by
\[
                   s=R-\tfrac12+3d+3d^2-\sigma/4 .
\]
In the deletion identity the exact factor multiplying \(T\) becomes \(\eta(1-z_{n,i})\), which tends uniformly to one.

To verify the extension set \(\delta=1-\eta\) and replace \(P(x,z)\) by \(P(x,z)+\delta x^3/6\). Thus (2) simply gains \(e^{\delta x^3/6}\) outside the polynomial \(H_H\). Expand this factor and write \(g\) for its summation index. Before restoring the scalar coefficient weights, the distribution used in (5) now has an independent Poisson index \(g\) of mean \(\delta R^3/6=\sigma R/6\). In each summand the scalar involution index is \(m=J+i-3g\), with \(h_m=0\) for \(m<0\). Pass to a subsequence with \(d\to d_0\), \(\sigma\to\sigma_0\). The effective deficit \((i-3g)/R\) concentrates exponentially about \(\gamma-\sigma_0/2\) by (5) and the Poisson exponential moment. This includes \(\sigma_0=0\).

For fixed \(\lambda\), the restoration multiplier is now \(R^{i-3g}h_{J+i-3g}(\lambda)/h_J(\lambda)\). It stays bounded above and away from zero when \(i,g\le MR\), by the scalar recurrence in both directions. Over the full nonnegative range of \(m\), its upper bound is \(C e^{C_\lambda i/R}\). For positive \(i-3g\) this is the earlier estimate. For a downward index change, the inverse factors \(j/(Rr_j(\lambda))\le\sqrt j/R\) are at most \(\sqrt J/R=1+O(1/N)\). The zero weight at negative \(m\) can be included in the upper bound. Thus the true weights retain the effective concentration in all fixed moments and the integrability of \(\exp(C i/R)\). Equation (7) gains the exponent \(-k\sigma_0/4\). The tilt in the finite polynomial \(H_H\) and its singleton-restoration identity are exactly the ones proved above.

Here are details for the scalar index shifts near a truncated summation boundary. They ensure that the terms with zero denominator in a termwise quotient give negligible **absolute** errors in the arrays. Use \(R_J=\sqrt J\) in the following estimates whenever \(J\) ranges over \(N-O(1)\le J\le C' N\). The constants remain uniform for \(H\le C'N\), \(\delta\le C/N\) and \(1\le\lambda\le1+LR\). In the normalization by \(h_J(\lambda)\) the summand with \(i=g=0\) equals one. Positive index increments in the restoration multiplier are bounded by \(C_L^i\), and negative increments by one with \(R_J\). The unnormalized sum of the decoupled \(i\)-weights times any fixed exponential in \(i\) is at most \(e^{C_{L,v}R_J}\), as in the proof after (6); the corresponding \(g\)-weights have sum \(e^{O(R_J)}\). Hence \(i+g\) under the true tilt has expectation \(O_L(R_J)\) by exponential Markov and the unit lower bound. Moreover \(g>J/7\) has unnormalized weight \(\exp[-cJ\log J]\), even after those factors \(e^{O_L(R_J)}\) and \(C_L^i\), by the factorial tail of the Poisson sum with mean \(O(R_J)\).

On \(m\ge J/2\), scalar shifts by any fixed nonnegative \(l\) have the earlier uniform bounds with \(|i-3g|\) in place of \(i\). For fixed \(\lambda\) their first-order expansion is uniform on \(i+g\le M R\). If \(0\le m<J/2\), then \(g>J/7\) for large \(J\), and the shifted scalar ratios grow only polynomially in \(J\) for fixed \(l\), by \(r_j(\lambda)\le\sqrt j+\lambda\). If \(m<0\) while \(m+l\ge0\), give the numerator term its absolute shifted multiplier \(R_J^{i-3g+l}h_{m+l}(\lambda)/h_J(\lambda)\). Here \(0\le m+l<l\); the inverse recurrence to zero gives \(R_J^{-J}/h_J(\lambda)\le1\), and the remaining \(R_J^{m+l}h_{m+l}(\lambda)\) is polynomially bounded. These last two regions are absorbed by the same factorial tail. This yields (8) with \(\gamma-\sigma_0/2\) in place of \(\gamma\), including its \(O_L(1+\lambda)\) scaled difference bound. In particular a one-step index increase costs at most \(C_L/R\) uniformly throughout the enlarged \(J\)-range. Iterating this bound justifies the earlier nonnegative exponential majorant for the singleton-restoration series even when its index \(\ell\) grows.

The ineligible-label recurrence and (9) still hold with the same coefficient \(2+4d_0\). The dominant-index limits remove \(\gamma-\sigma_0/2\) upon dividing by the baseline tilt, just as in (8). The proof of uniform summation at \(k\le LR\) continues to use \(\sqrt{J+i-3g}\le\sqrt{J+i}\) and the controlled upper tail in \(i\). At \(k>LR\), the bivariate Cauchy majorant gains only \(e^{\delta(R/2)^3/6}=e^{O(R)}\), which is absorbed in \(e^{C_0 N}\). This proves (3) and all its required first differences at the new common scale. Repeating the simple-root and deletion argument gives (1) throughout the stated physical interval.

## Strict curvature on the full compact inner interval

Under the same density and activity hypotheses take the adjusted \(s\) above. For every fixed \(M\), \(0\le u\le M\), \(t=-u e^{-s}\), one has uniformly
\[
\frac{N T(t)}{\binom{e-1}{2}L(0)^2}
=\left(\frac92-\frac3{1+2d}\right)\Phi(u)^2
   +\frac94\left[(\Theta\Phi(u))^2-\Phi(u)\Theta^2\Phi(u)\right]+o(1),
\qquad \Theta=u\partial_u .                                           \tag{11}
\]
The right side before its error is bounded below by a positive constant on this compact interval, uniformly in \(d\ge0\). Thus \(T(t)>0\) at every such physical marking, including the points between the actual samples.

For the second difference of the scalar coefficients set \(Y_m=h_{m+3}(\lambda)/h_m(\lambda)\), \(q_m=Y_{m+3}/Y_m\). For fixed \(\lambda\ge1\),
\[
          q_m=1-\frac9{2m}+O_\lambda(m^{-3/2}).
\]
One elementary derivation sharpens the involution recurrence by inserting the trial sequence
\[
 v_m=\sqrt m+\lambda/2+(\lambda^2-2)/(8\sqrt m)-\lambda/(8m).
\]
Expansion gives \(\lambda+(m-1)/v_{m-1}-v_m=O_\lambda(m^{-3/2})\). The propagation factor \((m-1)/(r_{m-1}v_{m-1})\le1-c_\lambda/\sqrt m\) for large \(m\), by the earlier two-sided bound. Induction gives \(|r_m-v_m|=O_\lambda(m^{-1})\). Multiplying three consecutive scalar ratios gives
\[
  Y_m=m^{-3/2}\big[1+3\lambda/(2\sqrt m)+C_\lambda/m+
                              O_\lambda(m^{-3/2})\big],
\]
with a constant \(C_\lambda\), which proves the formula for \(q_m\). We also need the coarser bound \(|q_m-1|\le C/m\) uniformly over all \(\lambda\ge1,\ m\ge1\). Indeed for \(u_m=(\lambda+\sqrt{\lambda^2+4m})/2\), \(1\le r_{m+3}/r_m\le u_{m+3}/u_{m-1}\le1+C/m\); the lower bound uses \(u_{m+2}\ge u_m\). The three factorial denominators change relatively by \(O(1/m)\) as well.

Use \(A=A^\delta\) for the actual positive array with the optional cubic factor and keep the same \(H=b\) at all three indices \(N,N+3,N+6\). Apart from the exponentially small absolute boundary terms treated in the preceding section, its ratio of second differences is
\[
 \frac{A_{N+6,H}(\lambda)A_{N,H}(\lambda)}
          {A_{N+3,H}(\lambda)^2}
               =\frac{\mathbb E_\lambda[Y_m^2 q_m]}
                      {(\mathbb E_\lambda Y_m)^2},
       \qquad m=N+i-3g .                                                \tag{12}
\]
For fixed \(\lambda\), the expansion used in (8) with \(l=3\) gives
\[
 R(R^3Y_m-1)\ \longrightarrow\
        \tfrac32(\lambda-\gamma+\sigma_0/2)
                              \quad\text{in }L^2(\mathbb P_\lambda).
\]
On \(m\ge N/2\) this follows from convergence of the effective deficit in every fixed moment and the bound \(C_\lambda(1+(i+g)/R)\). For \(m<N/2\) a polynomial factor in \(N\) is absorbed by the factorial tail. In particular \(\operatorname{Var}(Y_m)/(\mathbb E Y_m)^2=o(1/N)\). Also \(m/N\to1\) in probability, with the same tail control. Substitution into (12) proves, at every fixed marking tilt,
\[
 \frac{A_{N+6,H}(\lambda)A_{N,H}(\lambda)}
          {A_{N+3,H}(\lambda)^2}
                       =1-\frac9{2N}+o(N^{-1}).                        \tag{13}
\]
For \(1\le\lambda\le1+LR\) the absolute deviation of this ratio from one is at most \(C_L(1+\lambda)^2/N\). On \(m\ge N/2\), the product estimate after (8) bounds \(|R(R^3Y_m-1)|\) by \(C_L(1+\lambda+(i+g)/R)\). The exponential moment bounds give \(\mathbb E_\lambda(i+g)^2=O_L(R^2)\). Since \(m\le N+2H=O(N)\), \(R^3\mathbb E_\lambda Y_m\) is bounded away from zero by the lower scalar bound on the part \(m\ge N/2\). The uniform estimate for \(q_m\) and the negligible small-\(m\) terms in (12) prove the claim.

Now write \(D_J^{\rm row}=M_{J+3H,J+2H}(t)/M_{J+3H,J+2H}(0)\), with activity \(\eta\) understood. Formula (3) approximates each row with error \(O(n e^{-s})\) on the compact disk, hence also after multiplication by \(N\). For the \(k\)-th normalized summand before its factorial weight, the forward difference at spacing three divided by its initial value is \(3k/(2R)+o(R^{-1})\) at fixed \(k\). Its consecutive multiplicative curvature is \(1+o(N^{-1})\) by dividing (13) at \(\lambda=1+k\) by the same formula at \(\lambda=1\). The elementary identity \(b_2-2b_1+b_0=b_0[(b_1/b_0-1)^2+(b_1/b_0)^2(b_0b_2/b_1^2-1)]\), for positive coefficient values \(b_j\), gives
\[
 N[D_{N+6}^{\rm row}-2D_{N+3}^{\rm row}+D_N^{\rm row}]
                      \longrightarrow \tfrac94\Theta^2\Phi(u).
\]
For \(k\le LR\) the scaled relative second difference is bounded by \(C_L(1+k)^2\) using the uniform bounds after (8) and (13) and the bounded ratio of the adjacent normalized coefficients. For \(k>LR\) the bivariate majorant still sums to an exponentially small quantity after multiplication by \(N\). This justifies the displayed passage under the series including the derivatives on compact subdisks.

The exact constant-term multiplier in \(T\), after division by \(\binom{e-1}2 L(0)^2\), equals
\[
 \frac{\binom{e-4}2 U(0)D(0)}{\binom{e-1}2 L(0)^2}
  =\frac{e}{e-3}\frac{A_{N+6,H}(1)A_{N,H}(1)}{A_{N+3,H}(1)^2}
  =1+\frac{3/(1+2d)-9/2}{N}+o(N^{-1}).
\]
Here \(e=N+2b+6\). Applying the first and second row differences to
\((D_{N+3}^{\rm row})^2-D_N^{\rm row}D_{N+6}^{\rm row}\) gives exactly the bracket in (11). Finally for a polynomial \(p\) with only positive real roots \(\alpha_i\),
\[
    (\Theta p)^2-p\Theta^2p
               =p^2\sum_i \frac{\alpha_i u}{(u-\alpha_i)^2}\ge0
                  \qquad (u\ge0)
\]
with continuation at the zeros. The separated Jensen approximants give the same weak inequality for \(\Phi\). At every zero of \(\Phi\) its value on the left is \([a_i\Phi'(a_i)]^2>0\). Elsewhere the square term in (11) has coefficient at least \(3/2\). Compactness now gives the asserted strict lower bound.
