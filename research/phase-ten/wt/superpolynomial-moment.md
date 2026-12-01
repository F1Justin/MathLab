# An exterior moment at exponent \(2\rho\) exceeds every polynomial prefactor

Let $A$ be the ramp autocorrelation, and let $z_0=y+i\rho$ be one of its simple upper-half-plane Fourier zeros. Take an even integrable window $V$ supported in $[-R,R]$, put $B=V*V$, and set
\[
 e_B=\int_{-1}^1|B-A|,\qquad T_B=\int_1^{2R}x|B(x)|\,dx,
 \qquad C_B(z)=\int_{-1}^1 B(x)e^{-izx}\,dx .
\]
We use $R\ge1$. There is $e_*>0$ such that for every $e_B\le e_*$ the function $C_B$ has a unique zero $\zeta_B$ in a fixed disk about $z_0$. This zero is simple and $|\zeta_B-z_0|\le C e_B$.

**Theorem.** For every fixed real $m\ge0$,
\[
 \inf_{V:\,e_B\le e_*}
   \frac{T_B\exp(2R\operatorname{Im}\zeta_B)}{R^m}
     \longrightarrow\infty\qquad(R\to\infty).                       \tag{1}
\]
In particular, along any sequence with $R e_B=O(\log R)$ one has
\[
       \frac{T_B e^{2\rho R}}{R^m}\longrightarrow\infty
                  \quad\text{for every fixed }m\ge0.                  \tag{2}
\]
The sign of $B$, its energy and its mass normalization are unrestricted. For WT windows with nonnegative autocorrelation the moment here is exactly the one in the cost identity. [Fourier convention and ramp zero](../../../../../package3/research/phase-eight/wt/ramp-root.md) · [Finite-radius circle bound](complex-zero-moment.md)

**The central zero.** Write $\widehat A(z)=(z-z_0)h(z)$ and take a small closed disk on which $|h|$ and $|\widehat A'|$ have positive lower bounds and $\operatorname{Im}z>\rho/2$. On this disk the function $C_B-\widehat A$ and its first two derivatives have supremum $O(e_B)$, since the defining difference is supported on $[-1,1]$. For a fixed sufficiently small $e_*$, Rouché's theorem on the boundary gives the unique simple zero, and $|h(\zeta_B)(\zeta_B-z_0)|=O(e_B)$ gives its displacement. The numbers $C_B'(\zeta_B)$ are bounded in modulus above and away from zero. The uniform first two derivative bounds also hold on a fixed neighborhood of the possible central zeros, on shrinking $e_*$ if needed.

**Exterior transform on the scale $1/R$.** Suppose (1) fails. There is a sequence $R\to\infty$ with $e_B\le e_*$ and
\[
    M_R=T_B e^{2R\rho_R}\le K R^m,
           \qquad \zeta_R=\zeta_B,\quad \rho_R=\operatorname{Im}\zeta_R.
\]
Pass to a subsequence with $a_R=C_B'(\zeta_R)\to a\ne0$. The scaled entire function $S_R(w)=R\widehat B(\zeta_R+w/R)$ is a square up to a nonzero scalar. We obtain, for an integer $d>m$ and polynomials of degree at most $d$,
\[
       S_R(w)=a_Rw+e^{-2iw}P_R(w)+o(1),\qquad
       |[w^j]P_R|\le C_j R^{m-j}.                                   \tag{3}
\]
For every fixed $D,L>0$ the remainder tends uniformly to zero on $|\operatorname{Re} w|\le L$, $-D\log R-L\le\operatorname{Im} w\le L$.

To prove (3), the central part contributes $a_Rw+O(|w|^2/R)$ by Taylor's formula at its zero. The negative exterior interval has contribution $O(RT_B)$, uniformly in the prescribed rectangle, because $\operatorname{Im}(\zeta_R+w/R)>0$ for all large $R$, and evenness bounds its unweighted absolute mass by $T_B$. This is exponentially small. On $1\le x\le2R$ push the complex measure $R e^{-i\zeta_R x}B(x)\,dx$ forward by $s=2R-x$, calling the result $\mu_R$. The positive exterior contribution is
\[
             e^{-2iw}\int e^{iws/R}\,d\mu_R(s).
\]
Fix $j\ge0$. On the rectangle, for all sufficiently large $R$, $|w|/R<\rho/4$. The weighted moment satisfies
\[
 \int s^j e^{|w|s/R}\,d|\mu_R|(s)
 \le M_R\sup_{0\le s\le2R-1}\frac{R s^j}{2R-s}e^{-\rho s/4}
 \le C_j M_R.
\]
For $s\le R$ the denominator is at least $R$. For $s\ge R$ it is at least one, and the exponential absorbs $R s^j$. Expanding the last exponential integral through degree $d$ thus gives coefficients as in (3) and a remainder $O(M_R(|w|/R)^{d+1})$. The factor $|e^{-2iw}|$ is bounded by $e^{2L}$ throughout the rectangle, proving (3).

**An elementary zero lemma.** If $U,Q$ are nonzero polynomials and $\lambda\ne0$, the entire function $U(w)+Q(w)e^{\lambda w}$ has a simple zero. Indeed it has zeros of arbitrarily large modulus. Near $w_k=2\pi i k/\lambda$ take the disk of radius $J\log k$, for a sufficiently large fixed $J$. For large $k$ this disk avoids the finitely many zeros and poles of $-U/Q$. Choose its logarithm $\ell_k$ with imaginary part at the center in $[-\pi,\pi]$. At the center $|\ell_k(w_k)|=O(\log k)$ with leading coefficient independent of $J$, and on the disk $|\ell_k'|=O(1/k)$ by the logarithmic derivative of a rational function. Therefore $w\mapsto w_k+\ell_k(w)/\lambda$ is a contraction of the closed disk into itself. Its fixed point satisfies $e^{\lambda w}=-U(w)/Q(w)$. At a multiple zero outside $UQ=0$ the polynomial $U'Q-UQ'-\lambda UQ$ must vanish. It is nonzero since the last term has strictly higher degree than the first two. Only finitely many of the arbitrarily large zeros can be multiple.

**Bounded coefficients.** If the $P_R$ have a bounded subsequence in the space of degree-$d$ polynomials, take $P_R\to P$ there. On compact sets (3) tends to $aw+e^{-2iw}P(w)$. This has a simple zero by the lemma if $P\ne0$, and by $a\ne0$ if $P=0$. A small fixed circle about that zero has exactly one zero of $S_R$ inside for all large $R$, by Rouché. The identity $\widehat B=(\widehat V)^2$ excludes that zero count.

**Diverging coefficients.** Take a remaining subsequence with $\|P_R\|_{|w|\le1}\to\infty$. There is a number $s_R\ge0$ satisfying
\[
     e^{-2s_R}\|P_R(\cdot-is_R)\|_{|w|\le1}=1+s_R,
        \qquad s_R\to\infty,\quad s_R\le D\log R                    \tag{4}
\]
for a fixed $D>m/2$. At $s=0$ the left side exceeds one. At $s=D\log R$ it is $O(R^{m-2D}(1+D\log R)^d)=o(1)$ by (3). Continuity gives a solution. On every bounded $s$ interval translation and its inverse are uniformly bounded linear operators on the finite-dimensional polynomial space, so every such solution tends to infinity.

The polynomials $Q_R(w)=e^{-2s_R}P_R(w-is_R)/(1+s_R)$ have unit norm on the disk, hence converge along a subsequence to a nonzero $Q$. For each fixed compact set, the uniformity in (3) at the shifted arguments gives
\[
       \frac{S_R(w-is_R)}{1+s_R}\longrightarrow -ia+Q(w)e^{-2iw}.
\]
The lemma again gives a simple zero and Rouché again rules out this limit of squares. This exhausts the possibilities and proves (1).

Finally $\rho_R\le\rho+C e_B$. In (1) choose a polynomial power larger than $m+2C\sup_R(Re_B/\log R)$ along a sequence as in (2). This absorbs the displacement and proves (2). In this regime, whenever $T_B\to0$, $(2\rho R-\log(1/T_B))/\log R\to+\infty$. A separate [band-limited argument](band-limited-moment.md) obtains the stronger exponential constant $\rho$ whenever $e_B\to0$, and a matching polynomial factor for the signed relaxation when $e_B$ decreases exponentially.
