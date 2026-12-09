# Eulerian-square rows: a relative estimate in the transition annulus

I obtain two results, with different implications for the finite gap.

1. **Transition theorem.** If \(\log n\ge 1200\), every zero of \(H_n\) in
   \[
   \frac{\sqrt n}{51}\ \le\ \log|x|\ \le\ 100\sqrt n
   \]
   is simple and negative. This replaces \(2{,}000{,}000\) by \(1200\) **for the entire annular comparison** in `explicit_eventual_cutoff.md`. The improvement comes from estimating the mixed term on the scale of the *alternating* scalar sums, not on the scale of their absolute coefficient sums.
2. **An edge result that reaches the finite certificate.** In every row, the largest twelve nonzero roots in modulus (or all the nonzero roots, if fewer) are simple and negative. These ranks strictly interlace across consecutive rows, in the same-rank and cross-rank comparisons involving only these ranks. More generally, there is an explicit growing-rank certificate with threshold
   \[
   n\ \ge\ (k+2)^2\log\!\big(10^4(k+2)^5\big)
   \]
   for the first \(2k+2\) ranks. This part uses no theta functions.

I do **not** infer a global cutoff of \(\log n=1200\) just from the use of the disk and exterior theorems in the supplied cutoff proof. For that inference their own numerical hypotheses must hold at the lower start. I give a separate, exact algebraic criterion for bridging from degree 1040, and low-degree obstructions to simplifying it to a scalar Eulerian or three-term recurrence.

All logarithms are natural. No code was run.

## 1. The transition theorem

Write \(R_n(w)=w^nH_n(1/w)\). Eulerian symmetry gives the exact formula
\[
 R_n(w)=\sum_{\substack{A,B\ge1\\ A+B\le n+1}}
 E(n,A-1)E(n-A+1,B-1)w^{A+B-2}.                                      \tag{1}
\]
One useful elementary estimate, also used below for the edge result, is
\[
 0\le (d+1)^m-E(m,d)\le(m+1)d^m,\qquad m\ge1,\ d\ge0.                    \tag{2}
\]
Indeed the ordered-bin identity is
\((d+1)^m=\sum_{j=0}^d E(m,j)\binom{m+d-j}{m}\): sort within bins and insert separators, requiring a separator at every descent. After removing the \(j=d\) term, the ratio of each binomial to its counterpart for \(d-1\) is at most \(m+1\).

Fix \(T\) in the asserted interval, put \(s=n/T\), and choose the integer maximizer \((P,Q)\) of
\[
 W(A,B)=A^n B^{n-A+1}e^{-T(A+B-2)}
\]
on the domain in (1). As in the supplied cutoff proof, the backward comparisons give \(P,Q\le s+1\), so both forward steps are feasible. They give
\[
 P+1\ge n/(T+\log Q),\qquad Q+1\ge(n-P+1)/T.
\]
In particular, already for \(\log n\ge1200\),
\[
 .99s<P,Q<1.01s,\quad h:=\min(P,Q)>e^{590},\quad
 \max(P,Q)<1.03h.
\]
Here \(s\in[\sqrt n/100,51\sqrt n]\) and \((\log Q)/T\le51(\log n)/\sqrt n\).

For \((p,m,L)=(P,n,T+\log Q)\) or \((Q,n-P+1,T)\), define
\[
 d=m/p^2,\quad t=m/p-L,\quad
 u_j=(1+j/p)^m e^{-Lj}\quad(j\ge1-p),
 \qquad U(y)=\sum_{j\ge1-p}(-1)^j u_j e^{jy}.
\]
Call the second scalar \(V\) when both occur together. Each has integer mode at offset zero. The adjacent comparisons, or the two adjacent logarithms expanded about \(p\), give
\[
 1/4000\le d\le20000,\qquad |t|\le d/[2(1-1/p)].
\]
Use the theta model and its real zero lattice
\[
 \Theta(y)=\sum_{j\in\mathbb Z}(-1)^j e^{(t+y)j-dj^2/2},
 \qquad \mathcal L=\{d(j+1/2)-t:j\in\mathbb Z\}.
\]

### 1.1 The scale of cancellation

Let \(\delta=10^{-6}\), \(\Delta(b)=\operatorname{dist}(b,\pi+2\pi\mathbb Z)\), and set
\[
 S_d(b)=
 \begin{cases}
 \sqrt{2\pi/d}\,\exp[-\Delta(b)^2/(2d)],&d\le1,\\
 1,&d>1 .
 \end{cases}
\]
Thus \(S_d>e^{-20000}\), but a displacement of size \(\delta\) changes it by a factor of at most \(\exp(4000\pi\delta)\). The second fact, not the absolute lower bound, is what permits inexpensive differentiation.

The following bounds hold on \(|\Re y|\le4\delta\), with \(S=S_d(\Im y)\):
\[
 \begin{split}
 |U|,\ |\Theta|&\le e^5 S,\\
 |U-\Theta|&\le e^{45} S/p,\\
 |\Theta(y)|&\ge e^{-12} S\min(1,\operatorname{dist}(y,\mathcal L))
                         \qquad (|\Im y|\le\pi).                       \tag{3}
 \end{split}
\]

**Proof for \(d>1\).** For \(|j|\le p/2\) the scalar continuous log-curvature in absolute value is at least \(d/3\). Summing integer log-ratios out from the mode bounds \(u_j\) by \(\exp(-d|j|(|j|-1)/6)\). Beyond this range the outgoing ratios are at most \(e^{-p/10}\) by log-concavity. The Gaussian coefficients have the envelope \(2\exp(-d|j|(|j|-1)/6)\), using the displayed bound on \(t\), in particular at \(|j|=1\). On the central range the two log-coefficients differ by at most \(2d|j|^3/p\). The zeroth moment of either envelope with weight \(e^{4\delta|j|}\) is less than 20; its third absolute moment is less than \(e^{15}\) (split at \(|j|=20\)). The mean-value bound for the exponential and the geometric tails give the first two estimates. For the third, the real-lattice Jacobi product estimate in `explicit_eventual_cutoff.md`, section “Absolute theta-function lower bounds,” before uniformizing in \(d\), gives the multiplier \(0.1\exp[-5\pi^2/(6d)]>e^{-12}\).

**Proof for \(d\le1\).** Put \(a=t+\Re y\), so \(|a|\le .53d\). Under Poisson summation the scalar and Gaussian respectively have summands \(I(v)\) and \(G(v)\), where \(v=a+i\xi\), \(\xi=\Im y-(2j+1)\pi\), and
\[
 \begin{split}
 I(v)&=\int_{-p}^{\infty}(1+x/p)^m e^{(-dp+v)x}\,dx\\
 &=\sqrt{2\pi/d}\ e^{\epsilon_m-vp}(1-v/(dp))^{-m-1},\\
 G(v)&=\sqrt{2\pi/d}\ e^{v^2/(2d)} .
 \end{split}                                                           \tag{4}
\]
The identity uses \(m=dp^2\) and the Stirling remainder \(0<\epsilon_m<1/(12m)\) (Robbins, *A Remark on Stirling's Formula*, Amer. Math. Monthly 62 (1955), p. 26, formulas (1)–(2)). For Poisson summation the scalar integrand is extended by zero on the left; it vanishes to order \(m\) at \(-p\), and its Fourier series of integral values is absolutely summable.

For \(|\xi|\le p^{1/8}\), expansion of the logarithm in (4), cancelling the linear and quadratic main terms, gives
\[
 |\log(I/G)|\le 10(1+|\xi|)^3/(d^2p)<1/10 .
\]
Indeed the terms to bound are \(1/(12m)\), \(|v|/(dp)\), \(|v|^2/(2d^2p^2)\), and at most \(2(m+1)|v/(dp)|^3\). After division by \(S\), the Gaussian modulus is at most \(2e^{-(\xi^2-\Delta^2)/(2d)}\). The sum of this last exponential without the 2, weighted by \((1+|\xi|)^3\), is below \(e^{12}\): there are at most four frequencies of modulus at most 10, and on the rest the exponent is below \(-0.45\xi^2\).

For clarity, truncating the Poisson sum in this argument costs \(O(1/p)\) **relative to \(S\)**, not just an absolute \(o(1)\). With \(D=dp-a\) one has
\[
 |I(a+i\xi)|=I(a)(1+\xi^2/D^2)^{-(m+1)/2},\qquad I(a)<3\sqrt{2\pi/d}.
\]
Up to \(|\xi|=D\) the decay factor is at most \(e^{-\xi^2/(5d)}\). Beyond \(D\), use \(1+u^2\ge2u\) at \(u=|\xi|/D\); the sum of decay factors there is at most \(2^{-(m+1)/2}(2+2D)\) by an integral comparison. Even multiplying by \(3e^{20000}\), the tails beyond \(p^{1/8}\) cost less than \(1/p\), since \(p>e^{590}\); the Gaussian tail satisfies the same comparison. This proves the second estimate of (3). The unweighted Gaussian comparison (at most four small frequencies and a tail of sum below one) gives the first.

For the lower bound one must retain zeros rather than subtract an absolute Poisson-tail error. Take \(0\le b=\Im y\le\pi\); conjugation handles the other half. Factor the frequency \(\xi=b-\pi\) out of the Gaussian sum. Its modulus is \(S e^{a^2/(2d)}\). The remaining factor by the Jacobi triple product is
\[
 \prod_{j\ge1}(1-q^j)(1+v_0 q^{j-1})(1+q^j/v_0),
 \qquad q=e^{-4\pi^2/d},\quad v_0=e^{2\pi i(t+y)/d}.
\]
Indeed the remaining sum is \(\sum_{\ell\in\mathbb Z}q^{\ell(\ell-1)/2}v_0^\ell\). Since \(\sqrt q\le |v_0|\le1\), all factors apart from \(1+v_0\) have product of moduli greater than \(1/2\), by summing the geometric losses. For the nearest real lattice point \(c\),
\[
 |1+v_0|=\big|1-e^{-2\pi b/d}e^{2\pi i(\Re y-c)/d}\big|.
\]
For \(b\ge d/4\) use \(1-e^{-\pi/2}\); otherwise use the squared modulus and \(|\sin(\pi(\Re y-c)/d)|\ge2|\Re y-c|/d\). This gives at least \(0.3\min(1,|y-c|/d)\). It proves (3), and also exhibits the simple lattice zeros.

One consequence needed for the mixed estimate is that on \(|\Re y|\le2\delta\),
\[
 |U^{(\ell)}(y)|\le e^6\ell!\delta^{-\ell} S_d(\Im y).                 \tag{5}
\]
This is just the Cauchy estimate on a circle of radius \(\delta\), using the log-Lipschitz bound on \(S_d\). The same estimate applies to \(\Theta\); for the first derivative of \(U-\Theta\) the corresponding bound is \(e^{46}\delta^{-1}S_d/p\).

### 1.2 The mixed estimate

In the rest of the proof \(S_U,S_V\) are the two scales at the point in question. Define
\[
 F(y)=\frac{R_n(-e^{-T+y})}{W(P,Q)(-e^y)^{P+Q-2}} .
\]
The estimate that changes the cutoff is
\[
 \boxed{\displaystyle
 |F-UV+Q^{-1}U'V'|\le \frac{e^{90}}{Q^2} S_U S_V
 }\qquad (|\Re y|\le2\delta).                                          \tag{6}
\]
In particular \(|F-UV|\le e^{50} S_U S_V/Q\). A first-order Taylor expansion with an absolute bound on its remainder does **not** prove (6).

Here are details of the higher-order expansion and its truncation. Write \(A=P+i,\ B=Q+j\), with \(i,j\) integer offsets. In the power model the mixed factor multiplying the two scalar coefficients is \((1+j/Q)^{-i}\). Put \(K=h^{1/8}\). For \(|i|,|j|\le K\) expand this factor through degree 255 in \(j/Q\). On the auxiliary circle \(|v|=h^{-1/4}\), \(|(1+v)^{-i}|\le e^{2K h^{-1/4}}<2\); the ratio of radii is at most \(h^{-5/8}\). Thus the pointwise remainder is bounded by \(4h^{-160}\).

We record the tail comparisons to specify where an *absolute* estimate is still safe:

* On \(s/2\le A,B\le 2s\) the scalar log-curvatures, including two further lattice steps, have modulus at least \(1/14000\), since \(m/(2s+2)^2>n/(5s^2)\). Thus the mode envelopes are \(e^{-|i|(|i|-1)/28000}\), and likewise for \(j\). Each sums to less than \(1000\) with weight \(e^{2\delta |i|}\), by completing the square. On this rectangle the mixed modulus is at most \(e^{3|ij|/Q}\), since \(B/Q>0.49\). For the portion with some offset larger than \(K\) in modulus, absorb \(3|ij|/Q\le(i^2+j^2)/100000\) in the envelopes. The resulting summed tail is below \(e^{-K^2/200000}\). On the retained square the mixed modulus is below 2, and by (2) the relative bin error against the powers is at most \(4(n+1)e^{-.45T}\).
* For the actual sum outside the rectangle, drop \(B^{1-A}\le1\) and use scalar powers \(A^nB^ne^{-(T-1)(A+B)}\) at cost \(e^{P+Q+2T}\) before normalization. Relative to their continuous maxima at \(s'=n/(T-1)\), some coordinate loses \(n(v-1-\log v)>.18n\), with \(v\le .501\) or \(v\ge1.99\). Moving both maxima from \(T-1\) back to \(T\) costs less than \(3s\) in logs. For a lower bound on \(W(P,Q)\), rounding \(A=B=s\) to the nearest integer loses at most \(2n/s^2+2s\log(2s)\) from the squared continuous maximum times \(e^{2T}\), by the scalar second derivative and the factor \(B^{1-A}\). All the losses \(P+Q+3s+2n/s^2+2s\log(2s)\) are less than \(.03n\) at the present threshold, using \(s\le51\sqrt n\) and \(n/s^2\le10000\). The normalized tail is below \(n^2e^{-.15n}\).
* In extending the separated Taylor terms from the square to the full independent scalar ranges, the extra absolute multipliers are bounded by \((1+|i|+256)^{256}(1+|j|+256)^{256}\). At the first integer with \(|i|>K\) the scalar weight is below \(e^{-K^2/30000}\); successive outward ratios are at most \(e^{-K/20000}\) by the curvature up to \(K\) and global log-concavity thereafter. The polynomial multiplier and \(e^{2\delta |i|}\) leave this scalar tail below \(e^{-K^2/50000}\). The other full scalar sum with multiplier is at most \(1000(2K)^{256}+1\), by splitting it at \(K\). Even summing 256 extensions costs less than \(e^{-K^2/100000}\).

Together, all these errors, including \(4\cdot10^6 h^{-160}\) for the Taylor remainder, are less than \(e^{-40000}/Q^2\). For example \(K^2=h^{1/4}\), \(Q<1.03h\), and \(160\log h>94400\). The bin error here is exponentially small in \(T\ge\sqrt n/51\), not merely exponentially small in \(\log h\).

Writing \(\partial=d/dy\), we have consequently compared \(F\) to
\[
 \sum_{\ell=0}^{255} Q^{-\ell}
       \left[\binom{-\partial}{\ell} U(y)\right] V^{(\ell)}(y)
\]
to error at most \(S_U S_V/Q^2\). In particular the term of order one has the **minus** sign. The sum of the absolute operator coefficients in \(\binom{-\partial}{\ell}\) is 1, by evaluating the rising factorial at 1 and dividing by \(\ell!\). By (5), the terms \(\ell\ge2\) are bounded in total, after dividing by \(S_U S_V\), by
\[
 e^{12}\sum_{\ell=2}^{255}(\ell!)^2(\delta^{-2}/Q)^\ell
 \ \le\ 8e^{12}\delta^{-4}/Q^2 .
\]
The term ratios are at most \(256^2\delta^{-2}/Q<1/2\). This proves (6).

### 1.3 Counting at a possible zero

Let \(b_*=e^{-12}\), \(\eta=e^{-100}\). For a lattice point \(c\) within \(11\eta\) of 0, (3) and Rouché on \(|y-c|=\eta/100\) give one scalar zero there, real and simple. On \(|y|\le30\eta\) the scalar derivative differs from \(\Theta'(c)\) by less than \(.01 b_* S_d(0)\): use the derivative approximation at \(c\), then integrate the second-derivative bound (5) over length at most \(41\eta\). Here \(|\Theta'(c)|\ge b_* S_d(0)\) by (3), and on this small disk the scale differs from \(S_d(0)\) by a factor between \(0.999\) and \(1.001\).

Suppose \(F(i\theta)=0\), \(|\theta|\le\pi\). At least one scalar, say \(U\), has \(|U|/S_U\le e^{25}/\sqrt Q\). By (3) this puts \(i\theta\) within \(\eta/100\) of a real lattice point \(c_U\); both \(|\theta|\) and \(|c_U|\) are smaller than \(\eta/100\). Relabeling scalars here does not change the \(Q\) in (6).

If the second lattice has no point within \(10\eta\) of 0, on \(|y-c_U|=\eta\) each scalar has relative modulus at least \(b_*\eta/2\) by (3). Their product has exactly one zero inside, by comparison to the two theta functions. Since \(e^{50}/Q<(b_*\eta/2)^2\), \(F\) also has exactly one, real by conjugation and simple.

Otherwise use the circle \(|y|=30\eta\). The same comparisons count two zeros of \(F\). Multiply \(F\) by the product of the two real scalar derivative signs. At the two real endpoints the signed \(UV\) is positive and dominates the error \(F-UV\). At the midpoint of the two nearby scalar zeros the signed \(UV\) is nonpositive, and the signed correction \(-U'V'/Q\) is at most
\[
 -0.99^2 b_*^2 S_U(0)S_V(0)/Q .
\]
This dominates the error in (6). There are two distinct real crossings, exhausting the count with both simple. This treats a coincidence of the scalar zeros as well as a near coincidence.

Thus the proposed zero is always real in the \(y\) coordinate, hence is at \(\theta=0\). The coordinate change has nonzero derivative. Applying this test at the modulus of each possible reciprocal root proves the transition theorem.

## 2. A square-specific edge bound with a finite-to-uniform match

Here is a different way to get an unconditional conclusion for *every* \(n\) at some of the missing ranks. Use the drops \(a=A-1,\ b=B-1\) in (1). Fix \(k\ge0\) and put
\[
 A_0=k+1,\quad B_0=k+2,\quad \rho=A_0/B_0,\quad H=\rho^k,\quad w=\rho^n z .
\]
In this section write \(A=A_0,\ B=B_0\) for short. The individual rate \((a+1)\rho^a\) has equal maxima at \(k,k+1\). Keeping these two choices in **each** coordinate, the normalized power model is exactly
\[
 Q_k(z)=1+(H+1/A)z+(H/B)z^2,                                         \tag{7}
\]
with normalizing factor \(C z^{2k}\), \(C=(A\rho^k)^{2n}A^{-k}\). In particular it is not the square of a linear factor: the correction \((b+1)^{-a}\) matters even in this four-term model.

**Uniform comparison.** Suppose \(n\ge B^2\log(10^4 B^5)\). Then on \(1/4\le |z|\le3B\),
\[
 \left|\frac{R_n(\rho^n z)}{Cz^{2k}}-Q_k(z)\right|
       <\frac{1}{16 B^{3/2}}.                                        \tag{8}
\]
To see this, put \(\mu=e^{-n/B^2}\). By the adjacent ratios, the normalized scalar rate to power \(n\) is at most \(\mu^{\operatorname{dist}(a,\{k,k+1\})}\): the first outgoing ratios before powering are \(1-1/B^2\) on the right and \(1-1/A^2\) on the left when there is a left side. The mixed weight obeys
\[
 A^k/(b+1)^a\ \le\ A^{(k-a)_++(k-b)_+}.
\]
For \(b<k\) use \(\log(b+1)\ge (b/k)\log A\) by concavity; for \(b\ge k\) the bound is immediate. This also holds for \(k=0\).

Thus, with \(\tau=4B\mu\), each scalar majorant has central sum at most \(1+3B\) and off-center sum at most \((1+3B)\tau/(1-\tau)\), by geometric summation in both directions. The total off-square cost is at most \((1+3B)^2((1-\tau)^{-2}-1)\). The four retained bin terms cost at most \(2(1+3B)^2(n+1)e^{-(n-k-1)/B}\) in error by (2). Here \((n+1)e^{-(n-k-1)/B}\le\mu\): writing \(t=n/B^2\), one has \(2\log B+\log(t+1)+1\le t(B-1)\) at \(t\ge\log(10^4 B^5)\). Using \((1-\tau)^{-2}-1\le4\tau\) at \(\tau\le1/4\), the combined bound is at most \(210 B^3\mu<1/(16 B^{3/2})\).

Write the two zeros of (7) as \(-\alpha,-\beta\), \(0<\alpha<\beta\). With \(q=1/(AH)\le1\) the polynomial in \(Hz\) has coefficients \(1,1+q,\rho q\); the inequality on \(q\) follows from \((1+1/A)^k<e\) for \(A\ge3\) and direct substitution otherwise. The quadratic formula gives
\[
 \alpha\ge1/2,\qquad \beta\le 2B,\qquad
 \beta/\alpha\ge(1+B^{-1/2})/(1-B^{-1/2}).
\]
For the last bound use \(4q/(1+q)^2\le1\). Take circles centered at the two zeros with radii \(\epsilon\alpha,\epsilon\beta\), where \(\epsilon=1/(8B)\). On either, the vanishing linear factor of \(Q_k\), normalized to have constant 1, has modulus \(\epsilon\); the other has modulus greater than \(1/(2\sqrt B)\) by the ratio bound. These circles are disjoint. On \(|z|=3B\), \(|Q_k|\ge1/4\). Comparing **after multiplying back by \(z^{2k}\)**, (8) gives a simple negative zero in each small disk and exactly \(2k+2\) zeros within the large circle.

The thresholds are increasing in \(k\), and the preceding cluster's large circle lies before the current small disks even across a one-row shift:
\[
 3A\rho_{k-1}^{\,n}<\rho_k^{\,n+1}/4,\qquad
 \rho_{k-1}/\rho_k=1-1/A^2 \quad(k\ge1),
\]
where \(\rho_j=(j+1)/(j+2)\). This follows from \(e^{-n/A^2}\le\mu\). Induction therefore identifies the two new zeros as complex-modulus ranks \(2k+1,2k+2\) in increasing reciprocal modulus. Each same-rank reciprocal modulus strictly decreases at the next row since \(\rho(1+\epsilon)<1-\epsilon\). Within a pair, the cross-rank inequality follows from
\[
 \rho\,\beta/\alpha\ \ge\ (1+B^{-1/2})^2>(1+\epsilon)/(1-\epsilon).
\]
Inverting the moduli gives the claimed interlacing order for \(H_n\).

For \(k=5\), \(49\log(10^4\,7^5)<1040\). Hence this argument covers twelve ranks from row 1040 onward, **including** the comparison 1040 to 1041. For the earlier rows I use the supplied verified result `finite_graeffe_interlacing.md` (complete replay through 1040), not an extrapolation or a new numerical calculation.

## 3. Algebraic recurrences: exact tests and the remaining sign criterion

Put \(D_j=A_j/x\), \(p_n=H_n/x\). Direct integer arithmetic gives the monic rows
\[
\begin{array}{c|l}
 n&p_n\\ \hline
 1&1\\
 2&x+2\\
 3&x^2+8x+6\\
 4&x^3+22x^2+66x+24\\
 5&x^4+52x^3+418x^2+602x+120 .
\end{array}
\]
Three tempting reductions fail:

* In \(p_4=(x+a)p_3+b p_2\) the two highest nonleading coefficients force \(a=14,\ b=-52\); the constant would be \(-20\), not 24.
* In \(p_4=(a+bx)p_3+c x(1-x)p_3'\), the constant and the two highest coefficients force \(a=4,b=3,c=1\); the linear coefficient would be 58, not 66.
* Even freeing the two derivative coefficients, \(p_5=(a+bx)p_4+x(c+d x)p_4'\) fails. The constant and degrees \(4,3,2\) force \(a=5,\ b=77/26,\ c=46/13,\ d=-17/26\); the linear coefficient would be \(8250/13\), not 602.

There is nevertheless an exact surplus formula. With \(e_j=E(n,j-1)\), let
\[
 S_n(x)=\sum_{j=1}^n(n-j)e_j\big[(j-1)D_j(x)+(1-x)D_j'(x)\big].
\]
Then
\[
 p_{n+1}=(n+1+nx)p_n+x(1-x)p_n'+xS_n .                              \tag{9}
\]
Indeed the outer insertion gives \(\sum_j e_j[jD_j+(n+1-j)D_{j+1}]\); substitute \(D_{j+1}=(1+jx)D_j+x(1-x)D_j'\). The surplus has nonnegative coefficients, but that is **not** a residue sign proof: already \(S_3=8\) has residues of opposite signs upon division by \(p_3\).

Here is exactly one criterion that would bridge the short-range checks. In a row with simple negative roots \(r\) of \(p_n\), it suffices, and is necessary for strict adjacent interlacing, that
\[
                     1-r+\frac{S_n(r)}{p_n'(r)}>0
                         \qquad\text{at every such }r .                 \tag{10}
\]
In fact (9) then gives \(p_{n+1}(r)/p_n'(r)<0\). The intervals between the roots, the interval from the largest root to 0 (positive constant), and the interval to the left of the smallest root (monicity) give all \(n\) crossings. Conversely strict interlacing gives these signs. For \(n\ge1040\) the first twelve roots in decreasing modulus need no further sign test: the edge proof orders them, and for the twelfth the counting circle at row \(n+1\) still extends past its row-\(n\) reciprocal modulus, since \(2B(1+\epsilon)<3B\rho\) at \(B=7\). Thus no extra root can intrude from the unclassified ranks.

Equivalently set \(C_n=(n-1)p_n+(1-x)p_n'+S_n\), of degree at most \(n-2\). The integer coefficient matrix in powers \(0,\ldots,n-2\) of
\[
       \frac{p_n(x)C_n(y)-C_n(x)p_n(y)}{x-y}                            \tag{11}
\]
must be positive definite. Evaluation at the roots is an invertible Vandermonde congruence giving diagonal entries \(p_n'(r)C_n(r)\), proving the equivalence under the induction hypothesis. For example \(C_3=10x+28\) gives matrix \(\left(\begin{smallmatrix}164&28\\28&10\end{smallmatrix}\right)\), determinant 856. Establishing (10) on the unclassified roots for each induction step starting at \(n=1040\) would prove all-row interlacing. For just all-row reality it would suffice to reach a valid global eventual cutoff.

**Status.** The relative annular estimate, the growing-rank edge estimate, and the recurrence tests above are deductions. The finite Graeffe comparisons are supplied computational certificates. The absolute-norm method loses a small-divisor factor of order \(\exp(\pi^2/(2d))\) per alternating scalar near the negative axis; the relative method avoids it except on a high-order remainder. This explains the cutoff improvement but does not imply that 1200 is close to optimal. Neither positivity of (11) in general nor a match of **all** ranks from 1040 to the asymptotic regime has been established here.
