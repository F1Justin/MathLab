# Every single-column prefix through one eighth of the rank

**Theorem.** If \(n\ge8H\), the weighted board \(1^p,2^q,H\) has \(n\) simple negative \(Z\)-zeros for every pair \(p,q\) and every choice of finite nonnegative weights. The same assertion holds for a nonnegative nonincreasing profile whose last nonzero row is at most \(n/8\).

Use the [three decorated node quotients](large-rank-theorem.md). The [height certificate](last-tenth.md) already covers \(H\le128\). Hereafter \(H\ge129,\ n\ge1032\); in particular \(2<\alpha=(2n+1)/(n-1)<2.01\). Write \(r=\cos\theta,\ u=\sin\theta,\ y=-u^2/4,\ b=r^2+y\). In the three quotients the single summands, with grouping, have the masks
\[
 D=D_{j,1},\quad D_{j,1}+D_{j,2},\quad D_{j,12}.
\]
All three sums may start at \(j=2\): \(D_{2,2}=D_{2,12}=0\).

## Central spectrum

Uniformly on \(|r|\le1/2\) we have
\[
 |D|\le7j^{-3/2},\qquad |D'|\le9j^{-1/2}.                         \tag{1}
\]
For \(2\le j\le63\) the [integer verifier](check_central_masks.py) constructs the Jacobi recurrence and checks \(49-j^3D^2>0,\ 81-j(D')^2>0\) on this interval. Both are even. Substitution \(r^2=s/4\) reduces them to integer Bernstein certificates on \([0,1]\) after clearing positive denominators. The [run](central-masks-result.json) has 372 strict polynomial bounds.

For \(j\ge64\), put \(k=j,j-1,j-2\), \(Y=u^{3/2}A_k\). The energy in Section 3 of the [single-column proof](large-rank-theorem.md) is at most \(3/k\). Indeed \(\binom{2s}{s}/4^s\le1/\sqrt{3s+1}\) by induction, since \(4(s+1)^2(3s+1)-(2s+1)^2(3s+4)=s\). The central energy times \(k\) is bounded by \(2s(2s+3/2)^2/[(s+1)^2(3s+1)]\) for \(k=2s\), and by \((2s+1)^3/[(s+1)^2(3s+1)]\) for \(k=2s+1\), both less than 3. Here the potential \((k+3/2)^2-3/(4u^2)\) is at least \(k^2\). Thus \(|Y|\le\sqrt3 k^{-3/2},\ |Y_\theta|\le\sqrt3 k^{-1/2}\). Since \(u\ge\sqrt3/2,\ k\ge62\), differentiation of \(A_k=u^{-3/2}Y\) gives
\[
 |A_k|<2.16k^{-3/2},\qquad |A_k'|<2.54k^{-1/2}.
\]
The absolute mask coefficients sum to at most \(2+1/2+1/4=2.75\); the absolute derivatives of these coefficients sum to at most \(2.25\). Substitution of \(j-2\ge62j/64\) gives (1).

Compare the reverse Jacobi state \(w_j\) to the free rotation \(w^0_j=(\cos j\theta,\sin j\theta)\). Expanding the product difference has at most \(j\) terms. Each product of stretches has norm at most \(P=(8/7)^3\); its marked difference factor has norm at most \(3/(n-H)\). An angular derivative can hit at most \(j\) rotations including the initial vector. Since \(3P/(n-H)<5.13/n\), this gives \(\|w_j-w^0_j\|\le5.13j/n,\ \|\partial_\theta(w_j-w^0_j)\|\le5.13j^2/n\). For \(E_j=V_j-U_{j-1}=(w_j-w^0_j)_2/u\), it follows on \(|r|\le1/2\) that
\[
 |E_j|\le6j/n,\qquad |E_j'|\le(7j^2+4j)/n.
\]
One of \(D,E_j\) is odd. Integrating its derivative from zero and using (1) on the whole interval yields
\[
 |DE_j/r|\le (54+28/j)\sqrt j/n .
\]
The constant drifts change by at most \(H/n\) on this interval upon replacing \(\alpha\) by 2. Summing the preceding inequality with \(\sum_{2\le j\le H}\sqrt j\le2(H+1)^{3/2}/3,\ \sum_{2\le j\le H}j^{-1/2}\le2\sqrt H\) gives, for each quotient,
\[
 |Q-Q^*|\le38H^{3/2}/n\le4.75\sqrt H<0.42 H.                         \tag{2}
\]

The limiting margin here exceeds \(0.48H\). In the beta representation from Section 2 of the single-column proof, \(t\sim\mathrm{Beta}(3/2,3/2),\ w=1-t+t e^{2i\theta}\). The numerator of \(C_1^*\) contains \(\Im w^H\); factoring \(w^H-\overline w^H\) gives \(|\Im w^H|\le H|\Im w|\,|w|^{H-1}\). Hence \(|C_1^*|\le H\mathbb E |w|^{H-1}\), including the continuous limit at \(r=0\). Now \(|w|^2=1-4u^2t(1-t)\). Integrate over \(t\le1/2\) by symmetry, using \(t(1-t)\ge t/2\) and the bound \(8\sqrt t/\pi\) on the beta density. Integration to infinity gives
\[
 |C_1^*|\le \frac{8H}{\sqrt\pi u^3(H-1)^{3/2}} <7.1/\sqrt H .
\]
Thus \(Q_1^*\ge H-1-7.1/\sqrt H\), and \(Q_{12}^*\ge(H-2)/2-7.1/\sqrt H\) since \(-yD^*\ge0\). The formula \(Q_2^*=(H-2)(1+2b)+Q_0^*+C_1^*-bD^*\), with \(Q_0^*, D^*\ge0,\ u^2D^*\le5\), gives the same lower bound if \(b\le0\). For \(0<b\le1/16\) it gives \(H-2-7.1/\sqrt H-(1/16)(20/3)\). Each expression exceeds \(0.48H\) at \(H\ge129\). Equation (2) suffices.

## Positive interior and the outer edge

For \(1/2\le r\le19/20\) the product bound gives \(|V_j|\le P/u<1.5/u\) through the cut. The summable Jacobi bounds in Section 3 of the [effective proof](effective-onset.md) give \(\sum|A_j|<17/u\), \(\sum|D_{j,1}|<13\) for every \(0<u\le1\). Hence
\[
 |C_1|<\frac{19.5}{ru},\qquad
 |C_{12}|<\frac{19.5}{ru}+\frac{6.375}{r}<79
\]
because \(ru>0.296\). The drifts are \(H-1\) and \((H-2)(1-\alpha u^2/4)\ge127(1-2.01\cdot0.75/4)>79\). From \(D_{j,2}=D_{j,1}+rD_{j-1,1}-yA_{j-2}\) we have
\[
 |C_1+C_2|<\frac{1.5}{ru}\big[(2+r)13+17u/4\big].
\]
For \(r\in[0.5,0.8]\) this is less than \(140\) by \(ru>0.433,\ u<0.867\). The drift is at least \(128+127/8>143\). For \(r\in[0.8,0.95]\) the error is less than \(208\) by \(u\le0.6\), and the drift is at least \(128+127(1.1)>267\). The minimum of \(ru\) in either interval occurs at an endpoint.

For \(r\ge19/20\) the short-prefix estimate in Section 3 of the effective proof applies directly when \(n\ge8H\). All three decorated quotients are positive at every positive Jacobi node. The full alternating-sign count and Abel summation from the single-column proof conclude.
