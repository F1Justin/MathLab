# The critical tag density has a two-sided exponential edge

Fix \(j\ge4,\ r=j-1,\ c=j!/j^r,\ n=jN+s,\ 0\le s<j\). Consider any sequence \(N\to\infty,\ e\to\infty,\ e\le n,\ \eta>0\) with
\[
         \frac{c\,\eta e^r}{r!\,N^{j-3}}\longrightarrow D\in(0,\infty).
\]
No upper growth restriction on \(e\) other than \(e\le n\) enters this edge limit. Set \(A=1/(j+1)\), \(x=j!N^{j+1}/t\), \(T_N=n!/((j!)^N N!)\). On compact subsets of \(\mathbb C\setminus\{0\}\), in the variable \(x\),
\[
       \frac{U_{n,e,\eta}(t)}{T_N N^s t^N}
           \longrightarrow h_s(x;A,D),\quad
 h_s(w^j;A,D)=\frac{w^{-s}}{j}
       \sum_{\omega^j=1}\omega^{-s}\exp(Aw\omega+D/(w\omega)).
                                                                     \tag{1}
\]
Fix the residue along a subsequence when needed. Every zero of \(h_s\) is simple negative, and consecutive sections strictly interlace, including the wrap from \(s=j-1\) to zero. There are infinitely many zeros approaching zero and infinitely many tending to negative infinity. On a compact annulus with boundaries avoiding the two limiting sections' zeros, the actual upper and lower rows therefore have exactly one simple negative root at each corresponding limiting rank for all sufficiently large indices, in the same strict order. The reciprocal transformation back to physical \(t\) reverses the order on the negative ray. This statement controls the entire critical transition on compact annuli; the roots outside them require their own estimates.

## The full coefficient limit

Use the eligible-block expansion with \(a_k=(e)_{\underline{rk}}/((r!)^k k!)\). For one admissible \(k\) write \(\delta=\lfloor(s+k)/j\rfloor,\ u=s+k-j\delta,\ b=N-k+\delta\), hence \(n-rk=jb+u\). The normalized \(k\)th term of (1) is exactly
\[
 a_k(c\eta/N^{j-3})^k\,w^{-j\delta}(1-1/t)^k
 \frac{(n-rk)!(jN)^{rk}}{n!}
 \frac{N!}{b!N^{N-b}}
 \sum_{\ell=0}^{b}\frac{(b)_{\underline\ell}w^{j\ell}}
                  {N^{(j+1)\ell+u}}
           [z^{u+j\ell}]e^{S(z)}H(z)^{b-\ell},
                                                                     \tag{2}
\]
where \(S=\sum_{a=1}^{j-1}z^a/a!\), \(H=j!(e^z-1-S)/z^j=1+Az+O(z^2)\). This is the full descending ordinary row, including all of its lower coefficients. For fixed \(k,\ell\), the two factorial corrections and \((1-1/t)^k\) tend to one. The coefficient of order \(m=u+j\ell\) is a degree-\(m\) polynomial in \(b-\ell\) with leading term \(A^m(b-\ell)^m/m!\). Also \(a_k(c\eta/N^{j-3})^k\to D^k/k!\). [Exact ordinary expansion](power-range-tags.md)

For termwise convergence on a compact annulus in \(w\), take \(C_0>2\max|w|\) and extract at \(|z|=C_0/N\). The modulus of \(e^SH^{b-\ell}\) is uniformly bounded, and \((b)_{\underline\ell}\le N^\ell\); thus each term of the \(\ell\)-sum is \(O((\max|w|/C_0)^{j\ell})\). The factorial correction with \(b\) is at most one. For the other correction, \((n)_{\underline h}\ge(n/e_{\rm E})^h\) for \(0\le h\le n\), where \(e_{\rm E}=\exp(1)\): the mean of the logarithms of the largest \(h\) integers among \(1,\ldots,n\) dominates their full mean, which is at least \(\log n-1\). Since \(jN\le n\), that correction is at most \(\exp(rk)\). The remaining factors are bounded by \(C^{k+1}/k!\), with the constant uniform on the annulus since \(w\) stays away from zero and the density in the hypothesis is bounded. Dominated convergence now gives the sum
\[
 w^{-s}\sum_{k\ge0}\frac{(D/w)^k}{k!}
             \sum_{h\equiv s+k\pmod j,\ h\ge0}\frac{(Aw)^h}{h!}.
 \]
Filtering by the \(j\)th roots of unity proves (1). The lower row has the adjacent residue, eligible count \(e-r\sim e\) and quotient \(N'=N\) or \(N-1\), so it has the same limiting \(A,D\) and the same coordinate up to \(1+O_j(1/N)\).

## Strict roots of the bilateral sections

The \(h_s\) are the Laurent sections of \(f(z)=\exp(Az+D/z)\), so \(f(z)=\sum_{s=0}^{j-1}z^s h_s(z^j)\). Approximate \(f\) locally uniformly on the punctured plane by
\[
        f_M(z)=(1+Az/M)^M(1+D/(Mz))^M,\qquad M\equiv0\pmod j .
 \]
The sections of \(f_M\) are those of a negative-real-rooted polynomial multiplied by the same power \(x^{-M/j}\). Thus their nonzero roots are negative and their upper-half-plane ratios have the cyclic phase order proved by multiplying positive linear factors. The root-of-unity formula gives locally uniform convergence of all sections; their values are strictly positive on the positive axis, so each limit is nonzero there and identically vanishing limits are excluded. Hurwitz gives absence of nonreal roots. The ratios of any two limit sections have one sign of imaginary part on the upper half-plane. In particular \(h_{s-1}/h_s\) for \(s>0\), and \(x h_{j-1}/h_0\) at the wrap, have nonnegative imaginary part. [Cyclic phase order and rational poles](mixed-high-sections.md)

At any real negative number, a meromorphic function with imaginary part of one sign in the upper half-plane can have at most a simple pole, as is seen from its principal part. If \(h_s\) had a multiple zero, each \(h_v\) would therefore vanish there, by applying this to \(h_v/h_s\). The section reconstruction would force \(f(w)=0\) at every \(j\)th root of that number. The exponential has no such zero. All section zeros are simple.

For a local root \(\alpha(A)\) the implicit function theorem gives a real analytic branch. The relations \(\partial_A h_s=h_{s-1}\) for \(s>0\) and \(\partial_A h_0=x h_{j-1}\) show that \(\partial_A h_s/h_s\) has nonnegative imaginary part above the axis. Consequently \(\alpha'(A)=-\operatorname{res}_\alpha(\partial_A h_s/h_s)\ge0\). This holds throughout a neighborhood of every positive \(A\). If two adjacent sections \(h_s,h_{s-1}\) vanished at the same negative \(x\) (indices read cyclically), then \(\alpha'=0\) there. Its nonnegativity on both sides gives \(\alpha''=0\), so twice differentiating \(h_s(\alpha(A);A,D)=0\) gives \(\partial_A^2 h_s=0\). Thus \(h_{s-2}\) vanishes as well, since the possible wrap factors are powers of \(x\ne0\). Applying the same argument to the newly obtained adjacent pair successively makes all sections vanish, which was just excluded. Therefore adjacent sections share no roots. Their Pick quotient increases between its simple poles, with a nonzero residue of the required sign at each pole, so between successive poles is exactly one zero.

For \(x=-R^j,\ \theta=\pi/j\), the two largest real exponential parts in (1) yield, as \(R\to\infty\) or \(R\downarrow0\),
\[
 h_s(-R^j)=\frac{2R^{-s}}{j}e^{(AR+D/R)\cos\theta}
   \left\{\cos\big((AR-D/R)\sin\theta-s\theta\big)
                +O_j(e^{-c_j(AR+D/R)})\right\}.
 \]
The other directions have cosines at most \(\cos(3\theta)<\cos\theta\). Both ends consequently have infinitely many sign changes. Local uniform convergence (1), real coefficients and Rouché now prove the assertion about both actual rows on compact annuli. At even \(j\) there is an exact central limiting root for \(s=j/2\): \(x=-(D/A)^{j/2}\). Setting \(w=\sqrt{D/A}\,e^{i\pi/j}\) makes opposite terms of the filtered sum cancel in pairs, and the general result makes this zero simple.
