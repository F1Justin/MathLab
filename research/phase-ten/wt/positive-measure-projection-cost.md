# Optimal full-table cost at every smooth interior target

Let \(B\) belong to the full target class of the [interior cost theorem](exact-interior-cost.md). Thus \(B\ge0\) is even, \(B-A\in C_c^\infty(-1,1)\), \(B(0)=4/3\), \(\int B=1\), and \(\widehat B>0\) on the real line. Use its cost \(\mathcal C(B)\), entropy integral \(\mathcal S(B)\), signed causal measure \(\mu\), canonical root \(W_B\), and renewal measure \(K\). Then
\[
 \boxed{\displaystyle
 \mathcal C(B)=\mathcal S(B)-\frac23
 \min_{\substack{\tau\ge0,\ \operatorname{supp}\tau\subset[0,\infty)\\
                         \tau-\mu\in H^{-1}(\mathbb R)}}
 \frac1{2\pi}\int_{\mathbb R}\widehat B(\xi)
                         |\widehat{\tau-\mu}(\xi)|^2\,d\xi .}           \tag{1}
\]
The minimizing measure is unique. This evaluates the full cost by a convex Hilbert-space projection even when \(\mu\) changes sign. The minimum in (1) involves only the single target. The left side uses finite, normalized windows and actual complete tables, with only \(L^1\) convergence of the autocorrelations to \(B\).

## The measure and its contact condition

Write \(\|v\|_B=\|W_B*v\|_2\), an equivalent Hilbert norm on the real space \(H^{-1}(\mathbb R)\) since \(\widehat B(\xi)\asymp(1+\xi^2)^{-1}\). The feasible differences \(v=\tau-\mu\) form a closed convex set: distributional limits preserve support and positivity, and positive distributions are Radon measures. It is nonempty since \(K-\mu\) is an exponentially decreasing bounded density. There is a unique minimum-norm \(v_*\). Put \(\tau_*=\mu+v_*,\ G=B*v_*\in H^1(\mathbb R)\), taking its continuous representative.

Adding \(\delta_x\) to the minimizing measure for any \(x\ge0\) shows from the projection inequality that \(G(x)\ge0\). Subtracting \(\chi\tau_*\) for any compactly supported smooth \(0\le\chi\le1\) is also feasible, because a finite measure belongs to \(H^{-1}\) in one dimension. Hence \(\int G\chi\,d\tau_*=0\), so \(\tau_*\) is carried by the zero set of \(G\) on the closed half-line, including its endpoint. Let \(\chi_R\uparrow1\) be smooth cutoffs equal to one on \([-R,R]\), with uniformly bounded derivatives. Since \(\chi_R G\to G\) in \(H^1\),
\[
     \int_{[0,\infty)} G\,d\mu=-\langle G,v_*\rangle=-\|v_*\|_B^2 .   \tag{2}
\]
Indeed the cutoff integrals on the left equal \(-\langle\chi_R G,v_*\rangle\). The atom of \(\mu\) is positive, its density is bounded and tends to two at infinity, so its negative part has finite mass on a compact set. Monotone convergence on the positive part then proves (2) and \(G\in L^1(0,\infty)\).

## A lower bound for finite windows

Choose \(\chi_R=1\) on the entire negative part of \(\mu\) for large \(R\), and let \(v_R=\chi_Rv_*\). Then \(\tau_R=\mu+v_R=\chi_R\tau_*+(1-\chi_R)\mu\) is positive. Also \(v_R\) is a compactly supported finite signed measure and \(v_R\to v_*\) in \(H^{-1}\). The last convergence follows first on smooth compact functions, then by their density and the uniform \(H^{-1}\) multiplier bounds on the cutoffs.

Use \(\lambda_R=(\tau_R-K)/2\), a finite signed measure, in the exact square completion (7) of the interior cost theorem. Its formula remains valid with atoms since the finite window covers and their autocorrelations are continuous. For a sequence of complete windows \(C_m=V_m*V_m\to B\) in \(L^1\), we have in addition \(\|C_m-B\|_\infty\to0\). In fact \(\widehat C_m\to\widehat B\) uniformly, the transforms are nonnegative, and their integrals are all \(2\pi(4/3)\) by the exact energy. Integrating their pointwise minima with \(\widehat B\) gives convergence in frequency \(L^1\), which implies the assertion. Therefore the quadratic measure pairing with \(C_m\) converges even if \(\lambda_R\) has atoms. In the other pairing \(\|K*(C_m-B)\|_\infty\le\|C_m-B\|_\infty+e\|C_m-B\|_1\).

For fixed \(R\), discard the squared residual, the cover surplus against \(\tau_R\), and the nonnegative exterior term. At target \(B\) the reference shoulder \(P_B=W_B*\mu/2\) has exact cover and residual \(d_B=W_B*(\mu-K)/2\), so the affine value left in (7) is \(\|d_B\|_2^2-\|v_R\|_B^2/4\). Passing to the limit in the preceding pairings gives
\[
     \liminf_m\Delta_m\ge\mathcal S(B)-\tfrac23\|v_R\|_B^2,
\]
using \((8/3)\|d_B\|_2^2=\mathcal S(B)\). Let \(R\to\infty\).

## Recovery by complete finite tables

In the infinite shoulder problem add \(w_{\rm opt}=W_B*v_*/2\) to \(P_B\). Its added cover is \(G/2\ge0\) on the closed positive half-line. For a perturbation \(w\) of the reference shoulder the change in the sum “residual squared plus integrated cover surplus” is
\[
                \|w\|_2^2+\int_{[0,\infty)}(W_B*w)\,d\mu .             \tag{3}
\]
This follows by expanding the square using \(d_B=W_B*(\mu-K)/2\). At the displayed increment (2) gives the value \(-\|v_*\|_B^2/4\).

To justify this value with finite tables, take real \(G_i\in C_c^\infty(\mathbb R)\) nonnegative on the closed positive half-line, converging to \(G\) in \(H^1\), in \(L^1(0,\infty)\), and at zero. Construct them by first multiplying by nonnegative \(\chi_R\); for that fixed compactly supported function translate left by \(2\epsilon\) and mollify with a positive kernel supported on \([-\epsilon,\epsilon]\). At every \(x\ge0\) all sampled arguments of \(\chi_RG\) are nonnegative. First let \(\epsilon\downarrow0\), then take a diagonal sequence in \(R\). The half-line \(L^1\) convergence before mollification uses (2); afterwards it follows from uniform convergence on the fixed compact support.

Define \(w_i\) by \(\widehat w_i=\widehat G_i/(2\sqrt{\widehat B})\). Then \(w_i\to w_{\rm opt}\) in \(L^2\), since the inverse multiplier has size \(O(1+|\xi|)\). For each fixed \(i\), analytic continuation on a narrow strip gives exponentially decreasing smooth \(w_i\), and \(W_B*w_i=G_i/2\) on the entire line. The integral in (3) converges to (2) divided by two since \(\mu\) is an endpoint atom plus a bounded density. For each such \(i\), the [finite-cover recovery](exact-interior-cost.md) applied to \(P_B+w_i\) preserves the \(1+G_i/2\) cover to vanishing uniform and integrated error. Its positive correction, exact energy dilation, and two reflected shoulders give actual complete finite tables, with exterior first moment tending to zero and autocorrelations converging to \(B\) in weighted \(L^1\) and uniformly. Taking a diagonal sequence proves the upper bound in (1).
