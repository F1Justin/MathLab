# Independent review of the WT positive-measure projection

I checked the measure projection, the use of \(L^1\) target convergence alone, and approximation of the optimal half-line cover in [the full target cost proof](../wt/positive-measure-projection-cost.md). The formula there is valid for the specified entire class of smooth interior autocorrelations. This is a proof review by direct derivation.

* The real norm \(\int\widehat B|\widehat v|^2/(2\pi)\) is equivalent to \(H^{-1}\), including near frequency zero. Positivity and support persist under distributional convergence of \(\mu+v\). The feasible set contains \(K-\mu\). The Hilbert projection therefore determines a unique correction \(v\).
* Writing \(G=B*v\), the point evaluations against \(\delta_x\in H^{-1}\) give \(G\ge0\) on the closed half-line. A compact piece of the positive projected measure \(\tau\) is finite and is in \(H^{-1}\) in one dimension, so complementary slackness \(\int G\,d\tau=0\) holds locally, including for a possible atom at zero. Testing with increasing \(\chi_R G\to G\) in \(H^1\) and using the positive lower bound for the density of \(\mu\) outside a compact interval proves the required integrability of \(G\) and \(\int G\,d\mu=-\|v\|_B^2\).
* For the finite-window lower bound, the truncated correction \(\chi_R v\) is a finite signed measure, converges in \(H^{-1}\), and gives a positive dual because \(1-\chi_R\) avoids the negative part of \(\mu\). The potentially atomic pairing is continuous along the normalized windows under only \(L^1\) convergence of autocorrelations. Their nonnegative Fourier densities converge pointwise with identical finite integrals, hence in \(L^1\), giving uniform convergence after inversion. The atom and bounded density of \(K\) give the other pairing. This argument needs no bounded common radius or convergent exterior moment.
* Independently, in the infinite problem let \(h\in L^2\) be an increment to the exactly covering reference shoulder and \(Z=W_B*h\in H^1\), nonnegative on \([0,\infty)\). If the original objective is finite, cutoff pairing gives
\[
 \|d_B+h\|_2^2+\int Z\,dK
  =\|d_B\|_2^2-\tfrac14\|v\|_B^2
                +\|h-W_B*v/2\|_2^2+\int Z\,d\tau.
\]
Here \(d_B=W_B*(\mu-K)/2\). The closed half-line atom is included. Both last terms vanish at \(h=W_B*v/2\), since its surplus is \(G/2\). Multiplication by \(8/3\) gives precisely the coefficient \(2/3\) in the correction to the entropy.
* Multiplying \(G\) by a nonnegative compact cutoff preserves the positive-half-line inequality and converges in \(H^1\) and positive-half-line \(L^1\). For fixed cutoff, translating the function left by \(2\epsilon\) before smoothing with a positive radius-\(\epsilon\) kernel samples only its nonnegative part when \(x\ge0\). The approximations converge also at zero. The division by \(\sqrt{\widehat B}\) takes \(H^1\) to \(L^2\), and fixed smooth compact surplus yields exponentially decaying shoulder increment by strip inversion. This proves finite recovery with exact normalization and both covers.

The [compact support and regularity of the optimal surplus](../wt/compact-optimal-surplus.md) additionally give a single-parameter exponentially accurate recovery for each fixed target.
