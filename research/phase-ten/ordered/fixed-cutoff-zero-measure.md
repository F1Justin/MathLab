# The complex zero measure of every fixed-cutoff Gamma family

Fix \(j\ge2\), \(\kappa>0\), and use the two-parameter rows
\[
 P_n(x)=[w^n]D_x(w)^{-a},\qquad
 D_x(w)=1-\{X(w)+xY(w)\}/\kappa,\quad
 X(w)=\sum_{k=1}^{j-1}w^k/k!,\quad Y(w)=e^w-1-X(w).
\]
Write \(r(x)=\min\{|w|:D_x(w)=0\}\). For every fixed \(a>0\), the probability measures placing equal mass at all \(\lfloor n/j\rfloor\) complex roots, with multiplicities, converge weakly to the same measure
\[
                 \mu_{j,\kappa}=-\frac{j}{2\pi}\Delta_x\log r(x).       \tag{1}
\]
Here \(\Delta_x=\partial_{\operatorname{Re}x}^2+\partial_{\operatorname{Im}x}^2\) acts in the sense of distributions. Formula (1) applies without a hypothesis on the number or reality of the inner roots. The measure has no atoms. On an arc along which precisely two distinct simple branches \(w_1,w_2\) share the smallest modulus, with nonzero gradient of their log-modulus difference, the measure has density
\[
              \frac{j}{2\pi}
              \left|\frac{w_1'(x)}{w_1(x)}-\frac{w_2'(x)}{w_2(x)}\right|
                    \,|dx| .                                           \tag{2}
\]
In particular any such open arc disjoint from the real line forces a positive fraction of nonreal zeros in every sufficiently large row. A fixed number of finite-row folds alone supplies no such fraction.

## Existence and continuity of the minimal modulus

At \(x=0\) the denominator is a nonconstant polynomial, and at \(x=1\) its zeros are explicit. For all other \(x\) it is a nontrivial exponential plus a polynomial of degree \(j-1\). If it were zero-free, its entire logarithm \(L\) would have \(\operatorname{Re}L(w)\le C(1+|w|)\). This forces \(L\) to be affine: on each circle use the Fourier formula for each Taylor coefficient of its real part, after subtracting its circle maximum. The average of that difference is bounded in absolute value by \(C(1+R)-\operatorname{Re}L(0)\); hence the coefficient of degree \(k\ge2\) is \(O(R^{1-k})\). An exponential of an affine function cannot have modulus asymptotic to a nonconstant power of \(|w|\) along the negative real axis. Thus \(0<r(x)<\infty\) everywhere. Its continuity follows by excluding all zeros on a compact disk of radius slightly less than \(r(x)\) and retaining a zero in a small disk about one minimizer by Rouché.

Locally in \(x\), choose a larger \(w\)-disk containing all minimal roots and having zero-free boundary near the base marking. The nonfixed roots are inverse branches of the meromorphic map
\[
        f(w)=(\kappa-X(w))/Y(w)
             =\kappa j!w^{-j}(1-gw+O(w^2)),\qquad
        g=1/\kappa+1/(j+1)>0.
\]
Except for a locally finite set of critical markings, all these branches are simple; isolated derivative zeros on the fixed, slightly enlarged closed disk give only finitely many critical values. At a removable common zero the meromorphic quotient is continued. A fixed root \(w_*\) has \(X(w_*)=\kappa,\ Y(w_*)=0\); there are only finitely many. It can be multiple for only one marking because \(Y'(w_*)=w_*^{j-1}/(j-1)!\ne0\).

Distinct moving branches cannot have equal modulus on an open set. Otherwise their quotient is a constant \(c\) of modulus one and \(f(cw)=f(w)\) identically by meromorphic continuation. The leading and next Laurent terms at zero force \(c^j=1,\ c^{1-j}=1\), hence \(c=1\). A moving branch cannot have constant modulus on an open set either. Consequently outside sets of planar area zero (local zero sets of nontrivial real analytic log-modulus differences), the minimal branches consist of a unique simple member or a pair of fixed roots of common modulus.

## A possible fixed tie

All fixed roots satisfy \(e^{w_*}=1+\kappa\). Writing \(L=\log(1+\kappa)>0\), they lie on \(L+2\pi i\mathbb Z\); the real member has \(Y(L)>0\). Thus equal-modulus distinct fixed roots must be a conjugate pair \(w_1,w_2\). Their leading amplitudes
\[
       c_i(x)=(-w_i D_x'(w_i))^{-a}
\]
are linearly independent as local analytic functions where both roots are simple (the prime here is the \(w\)-derivative). Indeed the two affine functions \(X'(w_i)+xY'(w_i)\) have distinct zeros. Their ratios satisfy
\[
      X'(w_i)/Y'(w_i)=(1+\kappa)(j-1)!/w_i^{j-1}-1 .
\]
If \(w_1^{j-1}=w_2^{j-1}\), the direction \(\omega=w_1/|w_1|\) would be a root of unity. Since \(\operatorname{Im}X(w_1)=0\), the real number \(|w_1|\) would then solve the nonzero polynomial \(\sum_{k=1}^{j-1}\operatorname{Im}(\omega^k)s^k/k!=0\) with real algebraic coefficients (the linear coefficient is nonzero). This would make \(\operatorname{Im}w_1\) algebraic, contradicting \(\operatorname{Im}w_1=2\pi k\) for a nonzero integer \(k\) and the transcendence of \(\pi\). The two logarithmic derivatives of the amplitudes consequently differ. This argument allows for these exceptional fixed roots without assuming they actually occur.

## Identification by the normalized logarithm

Let \(\nu_n\) be the empirical probability measures and \(d_n=\lfloor n/j\rfloor\). They are tight by the [exterior count](fixed-cutoff-exterior.md): all zeros beyond a fixed disk are on the negative axis, and for \(T\) large at most \(C n T^{-1/j}+C\) have modulus at least \(T\). There is also a common zero-free disk about zero. A weakly convergent subsequence \(\nu_n\to\nu\) therefore has
\[
  \frac1{d_n}\log\left|\frac{P_n(x)}{P_n(0)}\right|
     =\int\log|1-x/z|\,d\nu_n(z)
      \ \longrightarrow\ \int\log|1-x/z|\,d\nu(z)
                       \quad\hbox{in }L^1_{\rm loc}(d^2x).             \tag{3}
\]
To verify the last assertion on \(|x|\le M\), truncate the kernel below at \(-K\). The truncated kernel is bounded and continuous in the root coordinate away from the zero-free disk, with limit zero as \(|z|\to\infty\). Its integral converges pointwise in \(x\), then in \(L^1\) by boundedness. For \(|z|\ge2M+1\) no truncation occurs for \(K\ge1\), and for bounded \(|z|\) the integral of the omitted logarithmic singularity on \(|x-z|\le |z|e^{-K}\) is \(O_M(e^{-2K})\) uniformly by polar coordinates. This proves (3).

At a marking with a unique smallest simple root, the one-root coefficient estimate gives \(\log|P_n(x)|/n\to-\log r(x)\). This follows by factoring the isolated \(1-w/w_*\) and convolving its binomial coefficients with the analytic cofactor, or by the local slit estimate of the exterior theorem. It also holds at \(x=0\), where positivity forces the dominant root to be the positive real one.

Pass if necessary to a further subsequence along which the unit phases \((|w_i|/w_i)^n\) converge for all finitely many fixed roots. On any patch where one fixed pair is jointly dominant, the same two-root coefficient estimate, after multiplication by \(r(x)^n/b_n(a)\), converges uniformly on compact subpatches to \(\ell_1 c_1(x)+\ell_2 c_2(x)\), \(|\ell_i|=1\). Independence makes this analytic function nonzero except at isolated points. Local choices of logarithm agree with the factor continued from the inside; they only multiply each amplitude by a nonzero constant if a new branch convention is used. Thus the same limiting logarithm holds almost everywhere along this subsequence. The moving tie sets and critical points have area zero, using a countable cover by such local patches.

As \(n/d_n\to j\), (3) now identifies every subsequential logarithmic potential almost everywhere with \(j\log(r(0)/r(x))\). Applying \(\Delta_x\log|x-z|=2\pi\delta_z\) gives (1), since the weak limit is a probability measure and integration against compactly supported test functions commutes with the locally integrable logarithm. This identifies all subsequential limits. An atom would force the potential to be bounded above near the atom by a positive multiple of \(\log|x-z|\) plus a constant; the rest of the potential has a uniform upper bound on each compact set by the disk exclusion. This contradicts almost-everywhere equality there with a continuous function. Finally, near an arc in (2) the potential is the maximum of two harmonic functions plus a constant. Integration by parts on its two sides gives the jump of the normal derivative, namely \(j|\nabla\log|w_1/w_2||\); the complex derivative expresses this gradient in (2).

## Positive marks, ordered partitions and the tail

For \(s>0\), let \(w>0\) solve \(X(w)+sY(w)=\kappa\). It is the unique smallest-modulus root by the triangle inequality and the nonzero linear term, and remains isolated on a complex neighborhood of \(s\). The logarithmic derivative, for all fixed exponents \(a>0\), has limit
\[
    \int\frac{d\mu_{j,\kappa}(z)}{s-z}
       =-\frac{j w'(s)}{w(s)}
       =\frac{jY(w)}{w\{X'(w)+sY'(w)\}} .                              \tag{4}
\]
Indeed the positive-mark one-root coefficient expansion is uniform and holomorphic after extraction of its exponential factor. Its logarithmic derivative divided by \(d_n\) converges on smaller disks by Cauchy's bound. Such a disk contains no zeros for large \(n\), so its Cauchy kernel also passes to the weak limit.

For every fixed cutoff \(j\), the ordered point \(\kappa=a=1\) has eventual full-row real-rootedness by Schubr's Theorem 1.2. Thus (4) is the Stieltjes transform of the magnitudes of **all** limiting ordered roots. At \(j=2\) this interpretation holds for all fixed positive shapes by the [threshold-two theorem](quadratic-bounded-shapes.md). More generally the exterior part of (1) is always real. The exterior count and (3) of its proof give for \(T\to\infty\)
\[
  \mu_{j,\kappa}\{|z|>T\}\sim
       \frac{\sin(\pi/j)}{\pi}
       \left(\frac1\kappa+\frac1{j+1}\right)(\kappa j!)^{1/j}T^{-1/j}.
\]
There are no atoms on the boundary circles by the exterior simplicity and angular count (or by (2)). In particular positive absolute moments of the limiting measure are finite precisely for orders \(p<1/j\). This formula concerns the limiting measure, with the fixed-cutoff exponent \(1/j\); the outermost individual roots have the residue-dependent constants of the exterior theorem.
