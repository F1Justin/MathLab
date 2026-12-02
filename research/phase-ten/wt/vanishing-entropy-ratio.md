# Interior targets with an arbitrarily small fraction of the exact-cover cost

Use the complete normalized cost \(\mathcal C(B)\), the spectral integral \(\mathcal S(B)\), and the target class of [the prescribed autocorrelation theorem](exact-interior-cost.md). There are targets \(B_a\), for arbitrarily small \(a>0\), such that
\[
 \|B_a-A\|_1+\|B_a-A\|_\infty+
      \sup_{\mathbb R}|\widehat B_a/\widehat A-1|\longrightarrow0,\qquad
 0<\mathcal S(B_a)\asymp a^5,\qquad
 0\le\frac{\mathcal C(B_a)}{\mathcal S(B_a)}=O(a^2).                    \tag{1}
\]
In particular the sufficient smallness of a fixed smooth direction for the exact entropy formula is genuinely direction dependent. Even the simultaneous physical and relative spectral norms in (1) allow an arbitrarily large factor between the exactly covering shoulder cost and the optimal cost with both WT inequalities. The construction uses a nonnegative causal factor and a nonnegative smooth surplus on the actual covering half-line.

## A normalized perturbation concentrated on two short intervals

Fix a nonzero nonnegative \(\psi\in C_c^\infty(0,1)\), put \(m_1=\int\psi\), \(m_2=\int\psi^2\), take \(u=1/4\) and \(w=a^3\). Let
\[
  h_1(t)=a\left[\psi\left(\frac{t-u-2w}{w}\right)
                   -\psi\left(\frac{t-u}{w}\right)\right] .
\]
Write \(Ih(t)=\int_{-\infty}^t h\). Then \(h_1\) has zero mass,
\[
  \int t h_1(t)\,dt=2aw^2m_1,\quad
  \|h_1\|_2^2=2a^2w m_2,\quad
  -Ih_1\ge0,\quad \|Ih_1\|_2=O(aw^{3/2}).
\]
Indeed the negative pulse comes first, followed after a gap by its exact positive translate. Its primitive vanishes outside an interval of length \(3w\), and its magnitude is at most \(aw m_1\).

Choose a fixed \(\theta\in C_c^\infty(1/2,3/4)\) with \(\int\theta=0\), \(m=\int t\theta(t)dt>0\), such as the negative derivative of a nonzero nonnegative bump. Put \(d=\|h_1\|_2^2/4-\int t h_1(t)dt>0\) for small \(a\), and choose
\[
     b=\frac{2d}{m+\sqrt{m^2-\|\theta\|_2^2d}}=O(a^2w),
                    \qquad h=h_1+b\theta .
\]
The disjoint supports give \(\int h=0\), \(\int t h(t)dt=\|h\|_2^2/4\). Since \(w_*(t)=2(1-t)\) on the support of \(h\), \(v=w_*+h\) has mass one and energy \(4/3\). It is nonnegative for small \(a\) by positivity of the ramp on the fixed compact region of the perturbation. Set \(B_a=v*\widetilde v\). This is real, even, nonnegative, of mass one and value \(4/3\) at zero. The difference from \(A\) is smooth and compactly supported strictly inside \((-1,1)\) because each cross term has a factor supported strictly inside \((0,1)\). Its \(L^1\) and uniform norms tend to zero by Young's inequality, using \(\|h\|_1=O(aw)\) and boundedness of \(v,w_*\).

The one-sided factor of \(\widehat B_a/\widehat A\) is
\[
                   f=\delta_0+K*h'/2,\qquad v=w_* * f.                 \tag{2}
\]
Indeed \(w_* * K/2=\mathbf1_{[0,\infty)}\). The nonconstant part of \(f\) has \(L^1\) norm \(O(a)\). Indeed the atom of \(K\) contributes \(h'\), of \(L^1\) norm \(O(a)\), the step contributes \(2h\), and the integrable renewal remainder contributes \(g_0*h'\). It is exponentially decreasing for each fixed \(a\). The integral of \(K*h'\) is zero by the same decomposition and \(\int h=\int h'=0\). Thus \(f\) has mass one and an inverse supported on the positive half-line by the Neumann series. Its Fourier modulus squared is \(R_a=\widehat B_a/\widehat A=1+O(a)\) uniformly, which in particular proves strict positivity of \(\widehat B_a\). The causal logarithm \(\log_* f=\sum_{n\ge1}(-1)^{n+1}(f-\delta_0)^{*n}/n\) converges in \(L^1\). Together with its reflection it has Fourier transform \(\log R_a\), by continuation from zero of the real identity. Therefore \(f\) agrees with the factor \(f_+\) of the prescribed-target theorem.

For this target the exact-cover reference cost is
\[
        \mathcal S(B_a)=\tfrac83\|I(f-\delta_0)\|_2^2
                        =\tfrac23\|K*h\|_2^2
                        \sim\tfrac43m_2\,a^2w .                        \tag{3}
\]
The first equality is the causal-factor formula of that theorem. For the last, subtract \(h_1\) from \(K*h\). The term \(b\theta\) has \(L^2\) norm \(O(a^2w)\), the step contributes \(2Ih_1+2bI\theta\), and the renewal remainder has \(L^2\) norm \(O(\|g_0\|_2\|h\|_1)=O(aw)\). Their sum is \(o(a\sqrt w)\). This proves (3).

## A nonnegative cover surplus cancels the leading residual

Write \(g_a=\sqrt{\widehat B_a}\), \(W_a=\mathcal F^{-1}g_a\) and \(P_a\) for the exactly covering reference shoulder of the prescribed-target theorem. Its residual \(d_a=P_a-K*W_a/2\) obeys, away from real frequency zero,
\[
  g_a(\xi)\widehat d_a(\xi)
     =\frac{\widehat K(\xi)}{\overline{\widehat K(\xi)}}\,
          \overline{\widehat f(\xi)}\,\frac{\widehat h(\xi)}{i\xi}.
                                                                         \tag{4}
\]
Indeed \(\widehat d_a=g_a\widehat K(\widehat f^{-1}-1)/2\), while
\(\widehat f-1=i\xi\widehat K\widehat h/2\) and
\(\widehat A|\widehat K|^2/4=1/\xi^2\). Put \(T=\widehat K/\overline{\widehat K}\). On the real line \(|T|=1\) almost everywhere and \(|T-1|\le C/(1+|\xi|)\). The latter estimate follows at infinity from \(\widehat K=(1-\widehat U)^{-1}\), \(\widehat U=O(1/|\xi|)\), and elsewhere from the modulus-one bound. Uniformly in small \(a\), \(g_a^{-1}\le C(1+|\xi|)\) by (2).

Now prescribe the actual excess \(z=-Ih_1\), a nonnegative smooth function supported in \((0,1)\). Add to the shoulder the real function \(y\) with \(\widehat y=\widehat z/g_a\), so \(W_a*(P_a+y)=1+z\) on every nonnegative lag. For fixed \(a\), \(y\) is exponentially decreasing by inversion in a narrow zero-free strip, since \(z\) is smooth and compactly supported. By (4),
\[
   g_a(\widehat d_a+\widehat y)
    =(T\overline{\widehat f}-1)\widehat{Ih_1}
                         +bT\overline{\widehat f}\,\widehat{I\theta}.
\]
Using \(\|\widehat f-1\|_\infty=O(a)\), the bound on \(T-1\), and Plancherel gives
\[
 \|d_a+y\|_2\le C\big(\|Ih_1\|_2+a\|h_1\|_2
                  +b(\|I\theta\|_2+\|\theta\|_2)\big)
          =O\big(aw^{3/2}+a^2\sqrt w+a^2w\big).
\]
The only other nonzero contribution to the limiting slack is the actual cover integral. The renewal density is at most \(e\) and \(z\) avoids the atom, hence \(0\le\int z\,dK=O(aw^2)\). For each fixed \(a\), the finite recovery of a shoulder with smooth compact nonnegative surplus gives
\[
 \mathcal C(B_a)
    \le \tfrac83 \left(\|d_a+y\|_2^2+\int z\,dK\right)
     =O\big(a^2w^3+a^4w+aw^2\big).
\]
In that recovery the complete tables have exact energy, both covers, and globally nonnegative window autocorrelation converging to \(B_a\) in weighted \(L^1\) and uniform norm. The limiting cost bound is for each fixed target and so requires no common cutoff radius in \(a\). With \(w=a^3\), its right side is \(O(a^7)\), proving (1) by (3). In particular the causal dual measure \(K*f^{-1}\) has negative part for every sufficiently small \(a\), by the exact positivity criterion.
