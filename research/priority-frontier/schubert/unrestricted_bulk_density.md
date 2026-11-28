# An arcsine law and density-one real zeros for every Schubert board

For every positive Schubert shape of rank \(n\), let \(Z\) be its matroid \(Z\)-polynomial in [Alexandersson's Motzkin–rook formula](https://www.symmetricfunctions.com/schubertMatroidZ.htm). Uniformly over **all** such shapes, at least \(n-O(n/\log n)\) zeros are simple and strictly negative. For every \(0\le a<b\le\pi\), the number of these zeros with \(a<2\arctan\sqrt{-t}<b\) equals \(n(b-a)/\pi+O(n/\log n)\), with an absolute implied constant uniform over shapes and intervals. Thus the transformed zeros have the limiting arcsine distribution. This determines an asymptotic density; it leaves open the signs and reality of the exceptional zeros of general boards.

In fact one may take an arbitrary probability distribution on the subsets \(J\subseteq[n-1]\), without any rook feasibility requirement, and average the transformed path polynomials \(F_{n,J}\) requiring positive height at every time in \(J\). This stronger theorem has the same root count and the same uniformity. Actual Schubert placements supply such a distribution after division by their total number. Independent nonnegative weights on whole placements work as well if the total weight is positive. An arbitrary weighted model may have endpoint zeros, which are excluded from the stated simple negative count.

Write \(x=(1+t)/(1-t)=\cos\phi\), \(u=\sin\phi\), \(A_b=P_b^{(1,1)}(x)/(b+1)\), and \(y=-u^2/4\). The first-return path sum of length \(b\) is \(f_1=x,\ f_b=yA_{b-2}\) for \(b\ge2\). Every path splits uniquely into these first returns. Define \(q_i=0\) for \(i\in J\) and \(q_i=1\) for \(i\notin J\); no restriction applies at \(0,n\). A sequence of consecutive first-return pieces consequently has weight the product of the \(f_b\)'s times the factors \(q_i\) at its intermediate return times.

## Uniform decay with arbitrary forbidden times

For \(s=e^{2\mathrm i\phi},\ \omega=e^{\mathrm i\phi}\), put \(\widehat f_b(s)=\omega^b f_b(\cos\phi)\). Each is a polynomial with real coefficients, defined also on \(|s|\le1\):
\[
 \widehat f_1(s)=(1+s)/2,\qquad
 \widehat f_b(s)=\frac{(1-s)^2}{16}\,
   \mathbb E(1-U+Us)^{b-2}\quad(b\ge2),\qquad U\sim{\rm Beta}(3/2,3/2).
\]
This follows from the [normalized Jacobi integral](wide_ferrers_prefix.md). For every compact \(K\subseteq\{|s|\le1,\ s\ne1\}\),
\[
             |\widehat f_b(s)|\le C_K(1+b)^{-3/2}
                    \qquad(s\in K).
\]
Indeed \(|1-U+Us|^2\le1-U(1-U)|1-s|^2\). Integrating the resulting exponential decay against the beta density near each endpoint gives the claimed power, uniformly including complex \(s\).

The corresponding generating function in a second variable is
\[
 f_s(v)=\sum_{b\ge1}\widehat f_b(s)v^b
 =\frac{1+(1+s)v/2-\sqrt{(1-v)(1-sv)}}2 .                        \tag{1}
\]
The square root is one at zero. Crucially,
\[
             \sup_{s\in K,\,|v|\le1}|f_s(v)|\le\rho_K<1 .           \tag{2}
\]
To prove it take the unilateral shift \(S\), the projection \(P=I-e_0e_0^*\), and
\(T_s=(1+s)I/2+(s-1)(S+S^*)/4\).
Its spectrum is the line segment between \(s\) and \(1\). It strictly decreases the norm of every nonzero vector when \(|s|\le1,\ s\ne1\): the affine spectral multiplier has modulus strictly below one at interior spectral points, and \(S+S^*\) has no eigenvectors at its endpoints \(\pm2\), by its explicit second-order recurrence. The same description holds for the compression to the positive heights, which is a shifted copy. For \(|v|<1\), solve \(b=PT_s(e_0+vb)\) on the positive heights. First return gives \(T_s(e_0+vb)=(f_s(v)/v)e_0+b\). Comparing squared norms gives the Schur bound. For \(|v|=1\) this argument gives strictness wherever \(I-vPT_sP\) is invertible on the positive heights. The possible exceptions are \(v=1\), and \(v=\bar s\) if \(|s|=1\); these are the endpoints of the line segment after inversion. At each exception the root in (1) vanishes and \(|1+(1+s)v/2|/2<1\). Continuity in \(s,v\), also from the uniform absolute coefficient bound, gives (2).

For any sequence of allowed-return weights \(0\le q_i\le1\), consider on \(\ell^2(\mathbb Z)\) the operators
\[
 K_s(i,j)=\begin{cases}\widehat f_{j-i}(s)&j>i,\\0&j\le i,\end{cases}
 \qquad Q=\operatorname{diag}(q_i).
\]
The convolution norm of \(K_s\) is bounded by (2) via the Fourier transform. Thus \(I-K_sQ\) has inverse norm at most \((1-\rho_K)^{-1}\), uniformly over all choices of \(Q\). Its entries satisfy the exponent-\(3/2\) off-diagonal bound uniformly, including the unit diagonal. The [norm-controlled Jaffard theorem of Gröchenig and Klotz, Theorem 1.2](https://arxiv.org/pdf/1211.2974#page=3) therefore gives
\[
  |(I-K_sQ)^{-1}(i,j)|\le C'_K(1+|j-i|)^{-3/2} .                  \tag{3}
\]
The quantitative theorem bounds the inverse entry constant solely in terms of the original weighted supremum norm, inverse operator norm and decay exponent. All three bounds just obtained are independent of \(n\), the time restrictions, and any finite truncation. One may extend a finite sequence by zero weights to all of \(\mathbb Z\). The inverse entry from \(i\) to \(j\ge i\) is the finite sum over all increasing return sequences between them, including weight \(q_j\) at \(j>i\). This follows by the Neumann expansion and triangularity; at most \(j-i\) factors can contribute. For \(i=j\) it equals one. Conversely this identifies each entry as a polynomial in \(s\). Denote by \(g_i^L(s)\) the entry from time zero to time \(i\) with the forward sequence of masks, and by \(g_j^R(s)\) the analogous entry from zero to \(j\) after reversing the time mask around \(n\). Each satisfies (3).

## The unique return piece crossing the midpoint

Let \(m=\lfloor n/2\rfloor\). Each complete path has a unique consecutive pair of zero visits \(i\le m<n-j\), counting its initial and terminal visits. Necessarily \(0\le i\le m,\ 0\le j\le n-m-1\). At \(s=e^{2\mathrm i\phi}\), set \(b_i^L=\omega^{-i}g_i^L(s)\) and \(b_j^R=\omega^{-j}g_j^R(s)\), which are real. Reversal preserves first-return weights. We have the exact factorization
\[
 F_{n,J}(x)=\sum_{i=0}^m\sum_{j=0}^{n-m-1}
                 b_i^L b_j^R f_{n-i-j}(x).                       \tag{4}
\]
Both ends of the crossing piece have already been checked against the mask by the two endpoint entries, except for the unmarked endpoints \(0,n\).

On each compact subinterval of \(0<\phi<\pi\), (3) holds and \(|f_l|\ll(1+l)^{-3/2}\). After multiplication by \(n^{3/2}\), the contribution to (4) with \(\max(i,j)>H\) is \(O(H^{-1/2}+n^{-1})\), uniformly in the mask. If \(n-i-j\ge n/4\), use its \(O(n^{-3/2})\) factor and sum the endpoint tails. Otherwise both \(i,j\ge n/4-O(1)\), so their product is \(O(n^{-3})\). At fixed middle length \(l=n-i-j\) there are at most \(l+1\) pairs crossing the midpoint. The sum over this case is \(O(n^{-3}\sum_{l\le n/4}(l+1)^{-1/2})=O(n^{-5/2})\).

Form a complex amplitude polynomial by multiplying the two endpoints and then averaging over the given placement distribution:
\[
 \Phi_n(s)=\mathbb E_J\left[\left(\sum_{i=0}^m g_i^L(s)\right)
                     \left(\sum_{j=0}^{n-m-1}g_j^R(s)\right)\right].
\]
No independence between the two endpoints is required. On every compact \(K\) of the slit closed disk above, truncating both endpoint sums at \(H\) has uniform error \(O_K(H^{-1/2})\), by (3). For fixed \(H\) the truncated functions range over the convex hull of finitely many polynomials, since there are finitely many endpoint masks of length \(H\). Thus every sequence admits a subsequence on which \(\Phi_n\) converges uniformly on every such compact set to a limit \(\Phi\). One can take a diagonal subsequence of the finitely many joint endpoint probabilities for each \(H\). The limit is holomorphic in the open unit disk, continuous on its closure away from \(1\), and \(\Phi(0)\ge1\). Indeed all first-return polynomials at \(s=0\) are nonnegative, and each endpoint sum includes its term 1. The same compactness argument would work by bounded coefficients for masks with entries in \([0,1]\).

Let \(F_n=\mathbb E_J F_{n,J}\). For fixed \(i,j\), the [Darboux formula](https://dlmf.nist.gov/18.15#i) for \(f_{n-i-j}=yA_{n-i-j-2}\) gives, uniformly on compact angular intervals,
\[
 F_n(\cos\phi)=\frac{2^{3/2}yn^{-3/2}}{\sqrt\pi\,(\sin\phi)^{3/2}}
  \left\{\Re\!\left[e^{\mathrm i((n-1/2)\phi-3\pi/4)}
                      \overline{\Phi(e^{2\mathrm i\phi})}\right]+o(1)\right\}.
                                                                    \tag{5}
\]
For finite \(H\), the phases \(\omega^{-i-j}\) in this Darboux term multiply the real return weights in (4), yielding the conjugate of the truncated amplitude. First take \(n\to\infty\) on the chosen subsequence and then \(H\to\infty\), using both uniform tail bounds. The prefactor is nonzero in the open angular interval.

## Counting simple roots

The boundary zero set of \(\Phi\) away from \(1\) has angular measure zero by the boundary uniqueness theorem for holomorphic functions with vanishing angular limits on a set of positive measure. Only the local bounded version is needed. For example, intersect the disk with a half-plane cutting off a small neighborhood of \(1\); \(\Phi\) is bounded there. A conformal map from the disk to this circular segment extends analytically with nonzero derivative at interior points of its circular boundary arc by Schwarz reflection. A positive-measure zero set on that arc transfers to one on the unit circle. For a nonzero bounded analytic function with nonzero central value, Jensen's inequality bounds the circle averages of \(-\log(|\Phi|/\|\Phi\|_\infty)\) from above. Fatou's lemma excludes a positive-measure set of radial limit zero. The conformal map can send zero to any point with nonzero value. Exhausting the boundary away from \(1\) proves the assertion.

Given any fixed angular interval, compact subarcs on which \(|\Phi|\) is bounded below cover all but arbitrarily small total length, using a finite union at each desired accuracy. On any one such arc choose a continuous bounded argument of \(\Phi\). The phase in (5) has net increase \(n\ell+O(1)\) over an arc of length \(\ell\). By successive first hitting times, its intervening integer multiples of \(\pi\) give alternating signs for the actual real polynomial, yielding \(n\ell/\pi-O(1)\) distinct odd-multiplicity roots. Monotonicity of the limiting argument is unnecessary. Applying the same lower bound on the complement, and using degree at most \(n\), gives the desired limiting proportions of distinct odd roots. At most \(o(n)\) degrees remain after counting each of the \(n-o(n)\) distinct odd roots once, so the same proportions hold for simple roots. The inverse change \(-t=\tan^2(\phi/2)\) gives the stated counts in the original variable. Any sequence violating uniformity would have one of the subsequences just analyzed, which completes the proof.

## A quantitative uniform count

We give absolute error \(O(n/\log n)\), simultaneously for every interval. Set \(\delta=|1-s|\). The spectral argument provides an explicit gap in (2). Write
\[
 X=(2I+S+S^*)/4,\qquad T_s=I-(1-s)X.
\]
For \(|s|\le1\), \(I-T_s^*T_s\ge\delta^2 X(1-X)\). For every vector \(H\) with \(H_0=1\), Cauchy–Schwarz gives \(\langle H,X(1-X)H\rangle\ge1/8\). Indeed the spectral measure of \(X\) at \(e_0\) is \({\rm Beta}(3/2,3/2)\): the sine transform of the half-line sends \(S+S^*\) to \(2\cos\theta\) and gives \(e_0\) density \(2\sin^2\theta/\pi\) in \(\theta\). Consequently \(\langle e_0,[X(1-X)]^{-1}e_0\rangle=\mathbb E[1/U+1/(1-U)]=8\) in quadratic-form sense. Taking \(H=e_0+vb\) in the norm identity from (2) gives
\[
 1-|f_s(v)/v|^2\ \ge\ \|H\|^2-\|T_s H\|^2
                     \ \ge\delta^2/8,\qquad |v|<1 .
\]
Thus the inverse operator norm in (3) is \(O(1+\delta^{-2})\). The beta-integral estimate gives \(|\widehat f_b(s)|\ll (1+\delta^{-1})(1+b)^{-3/2}\): multiply the integral bound \(O((1+(b-2)\delta^2)^{-3/2})\) by \(\delta^2/16\) for \(b\ge2\), absorbing the first few indices. The cited quantitative Jaffard theorem is polynomial in these two norms. There are absolute \(C,B\) such that (3) holds with \(C'_K\) replaced pointwise by \(C(1+\delta^{-1})^B\), for all \(s\ne1\) in the closed disk.

Let \(H=\lfloor n^{1/3}\rfloor\), and let \(\Phi_{n,H}\) truncate each endpoint sum at \(H\) (or its actual endpoint, if smaller). This is a polynomial of degree at most \(2H\), since \(\deg\widehat f_b\le b\). It satisfies \(\Phi_{n,H}(0)\ge1\) and on the disk
\[
       |\Phi_{n,H}(s)|\le C'(1+|1-s|^{-1})^{2B}\qquad(s\ne1).
\]
The boundary integral of \(\log^+|\Phi_{n,H}|\) is uniformly bounded since the logarithmic singularity is integrable. Jensen's formula and the positive value at zero give the same absolute bound for the integral of \(\log^-|\Phi_{n,H}|\). In particular the angular length where \(|\Phi_{n,H}(e^{2\mathrm i\phi})|\le n^{-1/16}\) is \(O(1/\log n)\).

On \(u=\sin\phi\ge1/\log n\), (5) holds with \(\Phi_{n,H}\) in place of \(\Phi\) and absolute error inside the braces \(o(n^{-1/16})\), uniformly over every distribution. To check the error, the bounds used in proving (4) now cost only powers of \(\log n\), including the reciprocal of the displayed \(y/u^{3/2}\) prefactor in (5). They give a cutoff error \(O((\log n)^{C_0}(H^{-1/2}+n^{-1}))\). For \(i,j\le H\) the Jacobi Darboux estimate has relative-to-amplitude error \(O((nu)^{-1}+H/n)\) when the common amplitude is written using \(n^{-3/2}\), since its index is \(n-i-j-2\). Here the absolute constant is uniform: for Jacobi index \(l\) the function \(Y=u^{3/2}A_l\) satisfies \(Y''+[(l+3/2)^2-3/(4u^2)]Y=0\). Compare from \(\phi=\pi/2\) to the cosine of frequency \(l+3/2\) by variation of constants. In the normalized norm \(|Y|+|Y'|/(l+3/2)\), the integral perturbation costs \(O((lu)^{-1})\) relatively, since \(\int_\phi^{\pi/2}(\sin\theta)^{-2}\,d\theta=O(1/u)\) for \(\phi\le\pi/2\), and parity handles the other half. The central even value and odd derivative from the Jacobi recurrence and Stirling's formula give the initial cosine and its derivative with relative-to-amplitude error \(O(1/l)\) and the phase and constant in (5). Summing the errors against (3) costs a further power of \(\log n\). Since \(H\asymp n^{1/3}\), all these errors are \(o(n^{-1/16})\).

Discard the two angular ends with \(u<1/\log n\) and the just-bounded sublevel set. Only \(O(1/\log n)\) total length is discarded, and the rest has \(O(H+1)\) components: the level equation for the square modulus of a degree-\(2H\) polynomial on the circle has \(O(H+1)\) solutions unless identically satisfied, which is impossible by its value at zero and the maximum principle. The variation of the argument of \(\Phi_{n,H}\) over the retained arcs is also \(O(H+1)\). For each linear factor of the polynomial, the circle centered at its negative root winds monotonically in angle if it surrounds the origin. If the origin is outside, the angle has two monotone arcs with total variation at most \(2\pi\); a boundary zero obeys the same bound away from that point. Sum over at most \(2H\) factors. The variable \(2\phi\) traverses the circle once.

In any prescribed angular interval the retained phase in (5) therefore passes enough successive integer multiples of \(\pi\) to give at least \(n(b-a)/\pi-O(n/\log n+H)\) distinct sign-changing roots. The error includes the two sign endpoints of each retained component. Each test is strict by \(|\Phi_{n,H}|>n^{-1/16}\) and the uniform approximation. Taking the full interval leaves \(O(n/\log n)\) degree excess over the distinct odd roots. Removing nonsimple ones and using the two complementary intervals for the upper bound proves the asserted uniform error.
