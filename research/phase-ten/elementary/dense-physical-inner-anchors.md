# The physical innermost sampled Turán inequalities near the full eligible set

At threshold four take \(n\) labels with \(e=n-b\) eligible, where \(0\le b\le C\sqrt n\) for any fixed \(C<\infty\). Use the physical activity \(\eta=1\), and denote the actual marked partition polynomial by \(M_{n,e}\). Set
\[
\begin{split}
 U&=M_{n,e},\quad L=M_{n-3,e-3},\quad D=M_{n-6,e-6},\\
 A&=\binom{e-1}{2},\quad B=\binom{e-4}{2},\quad T=A L^2-B U D,\\
 U^*&=M_{n,e-1}=U+A(1-t)L,\qquad
 F=M_{n-3,e-4}=L+B(1-t)D .
\end{split}
\]
For every fixed \(K\), all sufficiently large \(n\), uniformly over these defect counts, have \(K\) simple rightmost negative roots \(z_{n,i}\) of the actual sampler \(F\), ordered outwards from zero. Each satisfies \(T(z_{n,i})>0\). There are no additional complex roots in the centered disk up to any fixed scaled radius between the \(K\)-th and \((K+1)\)-st limiting roots. In the same order, the corresponding negative roots of both \(L\) and \(U^*\) lie strictly closer to zero than \(z_{n,i}\).

More precisely put \(N=n-3b-6\), \(s_N=\sqrt N-1/2\) and
\[
 \Phi(u)=\sum_{k\ge0}\frac{(-u)^k e^{-k^2/4}}{k!}.
\]
Its positive roots \(a_1<a_2<\cdots\) are simple. For each fixed \(i\),
\[
 \begin{split}
   &-e^{s_N}z_{n,i}\longrightarrow a_i,\\
   &\frac{N\,T(z_{n,i})}{L(0)U^*(0)}
             \longrightarrow \frac94\,[a_i\Phi'(a_i)]^2>0.             \tag{1}
 \end{split}
\]
Each of the two neighboring rows has its \(i\)-th negative root of magnitude \(|z_{n,i}|(1-3/(2\sqrt N)+o(N^{-1/2}))\). The proof below uses elementary inequalities for finite positive coefficient recurrences and power-series convergence.

## The common ordinary coefficient model

Write \(h_N(\lambda)=[x^N]\exp(\lambda x+x^2/2)\) and \(I_N(\lambda)=N!h_N(\lambda)\). For \(\lambda\ge1\), \(r_N=I_N/I_{N-1}\) satisfies \(r_1=\lambda\), \(r_N=\lambda+(N-1)/r_{N-1}\). Set \(v_k=(\lambda+\sqrt{\lambda^2+4k})/2\). Induction gives \(v_{N-1}\le r_N\le v_N\). For the lower bound at the next step use \(\lambda+N/v_N=v_N\). For the upper one put \(x=v_{N-1}\), so that \(\lambda+N/x=x+1/x\) and
\[
 (x+1/x)^2-\lambda(x+1/x)=N+1-\lambda/x+1/x^2\le N+1.
\]
In particular \(N/r_N\le\sqrt N\), since \(v_{N-1}(\lambda)\ge v_{N-1}(1)\ge\sqrt N\). At each fixed bounded range of \(\lambda\),
\[
 r_N(\lambda)=\sqrt N+\lambda/2+O_\lambda(N^{-1/2}),\qquad
 \partial_\lambda\log h_N(\lambda)=N/r_N(\lambda)
             =\sqrt N-\lambda/2+O_\lambda(N^{-1/2}).
\]
Hence for every fixed nonnegative integer \(k\)
\[
 B_{N,k}=e^{-ks_N}\frac{h_N(1+k)}{h_N(1)}
          \longrightarrow e^{-k^2/4},\qquad 0<B_{N,k}\le e^{k/2}.
 \tag{2}
\]
The limit follows by integrating the logarithmic derivative from \(1\) to \(1+k\). Its global upper bound \(\sqrt N\) proves the last inequality even when \(k\) is unbounded.

Throughout use the same physical argument \(t=-u e^{-s_N}\), also for nearby indices. For a fixed integer \(d\ge0\) define
\[
 D_{N+d}(t)=\sum_{k\ge0}\frac{t^k}{k!}\frac{h_{N+d}(1+k)}{h_{N+d}(1)}.
\]
Equation (2) gives \(D_N(t)\to\Phi(u)\) locally uniformly. For each fixed \(k,d\), changing \(N\) to \(N+d\) in the unscaled quotient multiplies it by
\[
 \prod_{i=1}^d\frac{r_{N+i}(1+k)}{r_{N+i}(1)}
       =1+\frac{dk}{2\sqrt N}+O_{d,k}(N^{-1}).
\]
Uniformly in \(k\), each factor is at most \(1+(1+k)/\sqrt N\) and at least \(1-O_d(1/N)\), using the upper and lower bounds by \(v_{N+i},v_{N+i-1}\). The product difference from one multiplied by \(\sqrt N\) is consequently bounded by \(C_d(1+k)^d\) for \(d\ge1\). Factorial summation yields the locally uniform first difference
\[
 \sqrt N\,[D_{N+d}(t)-D_N(t)]
                   \longrightarrow \frac d2\,u\Phi'(u).               \tag{3}
\]
Every locally uniform convergence here gives its fixed \(u\)-derivatives on smaller disks by Cauchy's formula.

The exact ordinary threshold-three coefficient is
\[
 [x^j]\exp\{x+x^2/2+t(e^x-1-x-x^2/2)\}
   =e^{-t}(1-t)^{j/2}
        \sum_{k\ge0}\frac{t^k}{k!}
                 h_j\left(\frac{1+k-t}{\sqrt{1-t}}\right).
\]
At \(j=N+d\) its quotient by \(h_j(1)\) differs from \(D_j(t)\) by \(O_{d,C}(N e^{-s_N})\) on \(|u|\le C\). Indeed the argument change from \(\lambda=1+k\) costs at most \(C'(1+k)|t|\). For a complex change \(\delta\), positive coefficients in \(\lambda\) and the logarithmic derivative bound give
\[
 |h_j(\lambda+\delta)-h_j(\lambda)|
        \le h_j(\lambda)\,[e^{\sqrt j|\delta|}-1].
\]
The geometric-in-\(k\) majorants are absorbed by \(k!\). The prefactor differs from one by \(O_d(N|t|)\).

## The shift due to finitely many ineligible labels

For this calculation take a row of total size \(v\) with \(h\) ineligible labels, \(h\) fixed, and put \(J=v-3h\). If \(x\) marks eligible labels and \(z\) ineligible ones, the exponent of the joint generating function is
\[
 S_2(x+z)+tT_3(x+z)
      +(1-t)\big[(x+z)^3-x^3\big]/6,
 \quad S_2(x)=x+x^2/2,\quad T_3(x)=e^x-1-S_2(x).
\]
After extracting the \(h\) ineligible labels, the remaining coefficient at \(x^{J+2h}\) is the ordinary exponential times a finite polynomial in \(x,t,t e^x\). Indeed this polynomial is the complete Bell polynomial in the first \(h\) derivatives of the exponent in \(z\) at zero. Those derivatives are
\[
 (1-t)(1+x+x^2/2)+t e^x,\quad
 (1-t)(1+x)+t e^x,\quad
 (1-t)+t e^x,\quad t e^x,\ldots
\]
The two highest powers of \(x\), when \(t e^x\) is treated as a separate variable, are \(2^{-h}(1-t)^h(x^{2h}+2h x^{2h-1})\). They come solely from the \(h\)-th power of the first derivative. When \(h=0\) the term with coefficient \(2h\) is omitted. Every other monomial has the form \(c(t)x^{2h-i}(t e^x)^\ell\), \(2\le i\le2h\), with \(\ell\) bounded and \(c\) a fixed polynomial.

Suppose \(J=N+d\) with \(d\ge0\) fixed and keep the scale \(t=-u e^{-s_N}\). After dividing by \(h_J(1)\), any such lower monomial contributes \(O_{h,d,C}(N^{-i/2})\). Indeed the index becomes \(J+i\), with \(h_{J+i}(1)/h_J(1)=O_{h,d}(N^{-i/2})\) by the positive recurrence. The remaining sum has \(1+k+\ell\) in place of \(1+k\) and the extra factor \(t^\ell\). Bound it as in (2), using \(\sqrt{J+i}-s_N=O_{h,d}(1)\). The preceding complex argument comparison also applies with this shift. The factorial factor \((v-h)!\) cancels when normalizing the row by its true constant term.

It follows that
\[
 \frac{M_{v,v-h}(t)}{M_{v,v-h}(0)}=D_J(t)+O_{h,d,C}(N^{-1}).
 \tag{4}
\]
Before division by its true constant term the two leading pieces, after the same common constant is removed, are \(D_J(t)+2h\,h_{J+1}(1)D_{J+1}(t)/h_J(1)\), up to \(O(N^{-1})\). The common \((1-t)^h=1+O_h(e^{-s_N})\) is harmless. At zero each \(D\) equals one. Since \(D_{J+1}(t)-D_J(t)=O(N^{-1/2})\) by (3), the term of order \(N^{-1/2}\) cancels in the normalization. This cancellation also holds on a complex disk, so (4) applies through the limiting zeros.

## The rightmost roots and the sampled sign

For completeness put \(q_0=e^{-1/2}\in(0,1)\) and \(P_d(z)=\sum_{k=0}^d\binom dk q_0^{\binom k2}z^k\). Then \(P_{d+1}(z)=P_d(z)+zP_d(q_0z)\). The positive roots \(r_i\) of \(P_d(-x)\) are simple with \(r_{i+1}>r_i/q_0\). To induct, the new polynomial at \(r_i\) and at \(r_i/q_0\) has the same sign \((-1)^i\). There is a root in each \((r_{i-1}/q_0,r_i)\) with \(r_0=0\), and a final root beyond \(r_d/q_0\). These exhaust the degree and retain the separation. Now \(P_d(-e^{-1/4}u/d)\to\Phi(u)\) locally uniformly. Thus every zero of \(\Phi\) is positive real and simple, since the fixed multiplicative separation prohibits coalescence at a nonzero finite point. There are infinitely many zeros. The defining series gives \(\log\max_{|u|\le R}|\Phi(u)|=O(1+\log^2(2+R))\), by completing a square in \(k\). If its finitely many zeros were divided out, the zero-free entire quotient would have an entire logarithm with real part bounded above by the same order on large circles. The Fourier coefficient bounds for its harmonic real part force all positive-degree coefficients of that logarithm to vanish. This would make \(\Phi\) a polynomial.

The row \(F\) has \(b+1\) ineligible labels and effective index \(N\). The row \(L\) has \(b\) ineligible labels, whereas \(U^*\) has \(b+1\). Both have effective index \(N+3\). By (2) and (4) for bounded \(b\), or by the common correction below for \(b=O(\sqrt n)\), each normalized row converges to \(\Phi(u)\) on this common \(u\)-scale. Small disjoint disks around its first \(K\) roots contain one simple real root each by Rouché and conjugation, and no other roots occur inside a disk ending between \(a_K,a_{K+1}\). In particular these are the actual rightmost negative roots.

At their lower sample \(z_{n,i}\), the index difference (3), with the same defect correction in all three rows, gives
\[
 \sqrt N\frac{L(z_{n,i})}{L(0)},\quad
 \sqrt N\frac{U^*(z_{n,i})}{U^*(0)}
           \ \longrightarrow\ \frac32 a_i\Phi'(a_i).
\]
The finite deletion identities give \(L(z_{n,i})U^*(z_{n,i})=(1-z_{n,i})T(z_{n,i})\). Since \(z_{n,i}\to0\), this proves (1). On the same scale the derivative of each normalized neighboring row tends to \(\Phi'(a_i)\). The mean value theorem gives its displacement from the sampling root as \(-3a_i/(2\sqrt N)+o(N^{-1/2})\) in the \(u\) variable, proving the stated relative gap.

## The common correction through the square-root defect scale

Put \(R=\sqrt N\). Keep \(J=N+d\) with fixed \(d\ge0\), and suppose the actual ineligible count \(h\) satisfies \(h/R\to c<\infty\). At \(t=-u e^{-s_N}\), locally uniformly in \(u\),
\[
 R\left[\frac{M_{v,v-h}(t)}{M_{v,v-h}(0)}-D_J(t)\right]
                  \longrightarrow 3c\,u\Phi'(u),\qquad J=v-3h.       \tag{5}
\]
For \(F,L,U^*\) the counts \(h\) differ by at most one. Consequently (5) cancels identically in their first differences. Extracting a convergent subsequence of \(b/\sqrt N\) proves (1) uniformly on every fixed square-root range.

To prove (5), initially replace the factor \(1-t\) by one in the small-block part of the ineligible-label polynomial. Its exact replacement error will be bounded below. Introduce a separate variable \(Z=t e^x\). The coefficient of \(Z^\ell\) is then the positive-coefficient polynomial
\[
 H_{h,\ell}(x)=h![z^h]\frac{(e^z-1)^\ell}{\ell!}
   \exp\{z(1+x+x^2/2)+z^2(1+x)/2+z^3/6\}.
\]
Write \(A=1+x+x^2/2\), \(B=1+x\). In \(H_{h,0}\), the configurations with only singleton groups of ineligible labels contribute \(A^h\). At any real \(x>0\), the ratio \(H_{h,0}(x)/A^h\) is between one and
\[
                  \exp\{h^2 B/(2A^2)+h^3/(6A^3)\},
\]
by bounding a falling factorial for the labels used in double and triple groups by the corresponding power of \(h\).

Consider a monomial \(x^{2h-i}\). Normalize its coefficient in \(H_{h,0}\) by multiplying it by \(2^h R^{-i}\). The generating function of these positive weights in \(z^i\) is \(H_{h,0}(R/z)/[(R/z)^2/2]^h\). At every fixed \(z>0\), the preceding bound makes it converge to \(e^{2cz}\), since the contribution from \(A^h\) equals \((1+2z/R+2z^2/R^2)^h\). Convergence holds on compact complex \(z\)-disks by positivity, local boundedness and uniqueness of the analytic limit. If the factor \(R^{-i}\) is replaced by \(h_{J+i}(1)/h_J(1)\), the quotient of the new and old weights tends to one for fixed \(i\) and is bounded by \(e^{C_d i/R}\) for all \(0\le i\le2h\) by the recurrence bounds. After division by their sum the new weights therefore converge to a Poisson law of mean \(2c\), with uniformly bounded exponential moments of every fixed order.

For these monomials the normalized ordinary kernels at index \(J+i\) differ from \(D_{J+i}(t)\) by \(O(N e^{-s_N})\) uniformly for \(i\le2h=O(R)\). In the earlier proof replace \(\sqrt{J+i}-s_N\) by its uniform \(O(1)\) bound. For fixed \(i\), \(R[D_{J+i}(t)-D_J(t)]\to (i/2)u\Phi'(u)\) by (3). Uniformly in \(i\le 2h\) this scaled difference is \(O_C(i)\) on \(|u|\le C\). Indeed for the \(k\)-th term the product of \(i\) successive ratio factors, after subtraction of one, has magnitude at most
\[
 \frac{C i(1+k)}{R}\exp\{C i(1+k)/R\}
\]
using the bounds in (3), and \(i/R\) is bounded. The resulting geometric-in-\(k\) bound sums against \(1/k!\). Averaging over the Poisson limit gives contribution \(c\,u\Phi'(u)\) to (5) from the \(\ell=0\) group.

For \(\ell\ge1\) use the exact expansion
\[
 H_{h,\ell}(x)=\sum_{k=\ell}^h \binom hk
                \left\{\begin{matrix} k\\\ell\end{matrix}\right\}
                   H_{h-k,0}(x).
\]
Here \(k\) counts ineligible labels assigned to the \(\ell\) groups carrying \(Z\), and the brace counts their set partitions. At \(x=R/z\), the extra normalized weight for these \(k\) labels is at most \((2hz^2/R^2)^k/k!\) times that brace. For fixed \(z>0\) the normalized \(H_{h-k,0}\) are uniformly bounded by the preceding exponential estimate. Even with any fixed factor \(C^\ell\), the weight summed over \(k\ge2\) is \(O(R^{-2})\) by the convergent identity
\[
 \sum_{k,\ell\ge0}\left\{\begin{matrix} k\\\ell\end{matrix}\right\}
             \frac{x^k C^\ell}{k!}=\exp[C(e^x-1)] .
\]
This estimate remains valid after using the true coefficient weights \(h_{J+i}(1)/h_J(1)\) as above. The summand from \(Z^\ell\) has \(t^\ell\) and a tilt \(1+k'+\ell\) in the ordinary kernel sum indexed by \(k'\). Equation (2) bounds the absolute kernel by \(C_1^\ell\) on each compact \(u\)-disk after factorial summation over \(k'\). The omitted factor \((1-t)\) in the small-block part raises each original monomial to an additional factor \((1-t)^p\) with \(0\le p\le h\); the total resulting error is \(O(h|t|e^{h|t|})\) times the same bounded majorant. All these errors are \(o(R^{-1})\) after the unperturbed constant-term normalization.

Only \(k=\ell=1\) remains. It contributes \(h H_{h-1,0}\) and increases the degree deficit \(i\) by two. Its total true coefficient weight divided by the \(\ell=0\) weight is \(2c/R+o(R^{-1})\). Indeed after multiplication by \(R\), the generating function of its original weights tends to \(2c z^2 e^{2cz}\); replacing \(R^{-i}\) by the true coefficient ratio preserves this limit by uniform exponential moments. Its normalized shifted kernel, for each fixed \(i\), tends to
\[
       \sum_{k'\ge0}\frac{(-u)^{k'+1}e^{-(k'+1)^2/4}}{k'!}
                   =u\Phi'(u).
\]
This limit also passes through the weight sum by the same bounded majorant. The \(Z\) terms vanish at \(u=0\), so the exact constant-term normalization involves only the \(\ell=0\) weights. The contribution to (5) is \(2c\,u\Phi'(u)\), proving the stated common correction.
