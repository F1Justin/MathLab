# Early failures concentrate near odd cubes

Let \(X_j\) be either the [first failed strict window or the first
nonreal row](ordinary-first-window.md) at ordinary weight one.
For every sufficiently large cutoff both indices are finite. Put
\[
 z=(2j)^{1/3},\qquad A_j=2j\exp(z^2),\qquad
 T_j=\frac{2j-p^3}{6p},
\]
where \(p\) is a positive odd integer nearest to \(z\), taking the
smaller in case of a tie. For real \(T\) define
\[
 D(T)=\frac{\pi^2}6+\frac5{16}+\frac32T,\qquad
 F(T)=\frac{\exp((w-1/2)^2/3-2\pi^2/9)}{w},\qquad
 w=\sqrt{1+4D(T)}-1
\]
when \(D(T)>0\). Put \(F(T)=+\infty\) otherwise.

**Theorem.** For \(j\to\infty\) along any sequence with \(T_j\to T\)
finite, \(X_j/A_j\to F(T)\). If \(|T_j|\to\infty\), then
\(X_j/A_j\to\infty\). In particular the set of finite subsequential
limits for either index is exactly
\[
 [C_*,\infty),\qquad
 C_*=\frac23\exp(1/3-2\pi^2/9)=\exp(-4H_*/3),
\]
where \(H_*\) is the third [upper-envelope constant](../../row-cones-and-runner-thresholds/threshold/upper-envelope-next-constant.md).

For \(C>C_*\), write \(T_-<T_+\) for the two solutions of \(F(T)=C\).
Then
\[
 \#\{2\le j\le J:X_j\le C A_j\}
       \sim\frac34 (T_+-T_-)(2J)^{2/3}.                            \tag{1}
\]
At \(C=C_*\) the count is \(o(J^{2/3})\), and below \(C_*\) it
is bounded. Thus \(X_j/A_j\) tends to infinity in natural density.
An early failure at any fixed multiple of this scale requires
\(|2j-p^3|=O_C(p)\) for an odd \(p\).

**Proof.** Put \(R=z^2,\ r_0=R+\tfrac12\log R\) and
\(N=\lfloor r_0e^{r_0}\rfloor\). Then
\(N\sim A_j,\ W(N)=r_0+O(1/N)\). In the notation of the
[first failure theorem](ordinary-first-window.md), Taylor expansion yields
\[
 H_N=o(1),\qquad
 j/W(N)=z/2-\frac{\log R}{4z}
                  +O\big((\log R)^2/z^3\big).
\]
Indeed \(j/\sqrt{r_0}=R/2-\tfrac18\log R+o(1)\).
If \(T_j\) stays bounded, then \(z-p=O(1/z)\), so
\(j/W(N)\) is near the odd half-integer \(p/2\) and
\[
 \tau_N=z(z-p)/2+o(1)=T_j+o(1).
\]
The second equality follows from
\(T_j-z(z-p)/2=(z-p)^3/(6p)\). Conversely if \(\tau_N\) stays
bounded, the expansion of \(j/W(N)\) forces
\(z\) to lie within \(O(1/z)\) of the corresponding odd integer.
That integer is then uniquely nearest and \(T_j\) stays bounded.
Thus \(|T_j|\to\infty\) forces escape of \(|\tau_N|\).
The first failure theorem applies in all cases. When \(D(T)>0\)
its exponent simplifies by
\[
         2T+1/2-w=(w-1/2)^2/3-2\pi^2/9.
\]

Every finite \(T\) occurs as a limit by taking \(p\) odd tending
to infinity and rounding \(p^3/2+3pT\) to the nearest integer.
In terms of \(w>0\) the derivative of the logarithm of \(F\) is
\((2w-3)(w+1)/(3w)\). Since \(F\) tends to infinity at both
ends, the unique minimum is at \(w=3/2\) with value \(C_*\).
This proves the limit-set assertion. More precisely, the
minimum is approached if and only if \(T_j\to T_*=2/3-\pi^2/9\),
or equivalently
\[
                    j=p^3/2+(2-\pi^2/3)p+o(p).
\]
Here necessity follows by taking subsequences in the extended real
line. At the minimum \(dw/dT=3/(w+1)\); the second derivative
in \(w\) of \(\log F\) is \(2/3+1/w^2\). Consequently
\[
 \log(F(T)/C_*)=\tfrac45(T-T_*)^2+O(|T-T_*|^3).
\]

For fixed \(C>C_*\) and sufficiently small \(\epsilon>0\),
all sufficiently large indices with \(X_j\le C A_j\) have
\(T_j\in[T_--\epsilon,T_++\epsilon]\). Conversely all those
with \(T_j\in[T_-+\epsilon,T_+-\epsilon]\) satisfy the bound.
Both statements follow by taking subsequences, using escape at
infinity and the strict inequalities on the respective limits.
For any fixed bounded interval \([a,b]\) of positive length,
the indices with \(T_j\in[a,b]\) at a sufficiently large odd \(p\)
are precisely the integers in
\[
                  [p^3/2+3pa,\ p^3/2+3pb].
\]
These intervals are disjoint and their associated odd integers
are uniquely nearest for large \(p\). Each contributes
\(3p(b-a)+O(1)\). Put \(Y=(2J)^{1/3}\). The endpoint truncation
affects at most a bounded number of intervals with \(p=Y+O(1)\),
hence costs \(O(Y)\). Summing with
\(\sum_{p\le Y,\ p\ {\rm odd}}p=Y^2/4+O(Y)\) and letting
\(\epsilon\) decrease proves (1). At equality shrink the outer
interval to the single minimizing argument. Below the minimum
no infinite sequence can satisfy the bound. The Taylor expansion
gives \(T_+-T_-\sim\sqrt{5\log(C/C_*)}\) as \(C\downarrow C_*\)
after the limit in (1).

There is also a uniform comparison on this scale. Define
\(G=1/F\), with \(1/\infty=0\). Then \(G\) is continuous on
the extended real line with value zero at both ends. Compactness
and the sequential limits give \(A_j/X_j=G(T_j)+o(1)\) along
all integers. For each fixed \(C>0\), on the cutoffs with
\(N_{\rm win}\le C A_j\) one therefore has
\(N_{\rm nr}/N_{\rm win}=1+o(1)\) uniformly. The count of
\(j\le J\) with \(N_{\rm win}\le C A_j<N_{\rm nr}\) is
\(o(J^{2/3})\), by subtracting the counts. \(\square\)
