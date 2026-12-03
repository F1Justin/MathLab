# The full weighted two-column theorem at rank \(n\ge256K\)

For all \(1\le H\le K<n,\ n\ge256K\), any counts of short columns and all independent nonnegative finite weights, \(1^p,2^q,H,K\) has exactly \(n\) simple negative zeros. The proof retains the triangular row domain when estimating the transfer error from the free spectrum. No additional fixed-height calculation is required.

Use the notation of the [preceding rank-proportion theorem](short-proportion-512.md). The cases \(K\le33\) and \(r\ge63/64\) are already proved, so take \(K\ge34\). In \(1/2\le r\le63/64\), the same monic comparison gives
\[
       |uV_j-\sin(j\theta)|<\delta j/k,\qquad \delta=0.00592,
                       \qquad 1\le j\le k\le K .
\]
Indeed the amplitude is at most \((256/255)^{3/2}\), and the additive monic error parameter is at most \(3K/[4u(n-K)^2]\le 4.5/(255^2\cdot34)<0.00000204\).

## Retaining the three-piece triangle

With \(T=(9/4)^{2/3}<1.72\) the empty weighted sum still satisfies \(u\sum_{i\le K}(i/K)|A_i|<1.21\). Its weighted triple now obeys
\[
 \frac uK\sum_{i+l\le K,\ i,l\ge1}\frac{i+l}{K}|A_i A_l|<1.25 .       \tag{1}
\]
Split \(i+l\) symmetrically and bound the inner count by \(K-i\), using the unit bound on the other factor. For \(Y=Ku\) this gives the upper bound \((2u/Y)\sum_{i\le K} f(iu)\), where
\[
     f(s)=s(1-s/Y)\min(1,(T/s)^{3/2}),\qquad 0\le s\le Y .
\]
The function is unimodal and has maximum at most \(T\), so the sum exceeds its integral, after the prefactor, by at most \(2T/K\). For \(Y\le T\) the integral times \(2/Y\) is \(Y/3\). For \(Y\ge T\) it equals \(T[8z/3-3z^2+2z^4/3]\), \(z=\sqrt{T/Y}\). The bracket is at most \(2/3\). On \(z\le2/3\) bound \(z^4\le4z^2/9\) and take the quadratic maximum \(48/73\). On \(2/3\le z\le1\) the derivative \(8/3-6z+8z^3/3\) is negative, since it is convex and negative at both endpoints. Thus \((2/3+2/34)1.72<1.25\) proves (1).

For each decorated group write \(E_i\) for the sum of the absolute values of its individually admitted forward masks. The previous proof gives \(\sum E_i<18\). There is also a pointwise envelope
\[
        E_i/u\le\min(1.6,18(iu)^{-3/2}),\qquad
        \sum_{i\le K}(i/K)E_i<5.7 .                                  \tag{2}
\]
The ordinary differentiated envelope applied to \(D_{i,1}\), with \(t=iu\ge5\), gives
\[
 |D_{i,1}|/u <(\sqrt3+3/4)(5/4)^{3/2}t^{-3/2},\quad
 |D_{i-1,1}|/u <(\sqrt3+1)(5/3)^{3/2}t^{-3/2}.
\]
The remaining shift \(u|A_{i-2}|/4\) costs at most \((9/16)(5/3)^{3/2}t^{-3/2}\). Even twice the first bound plus both of the others has coefficient below \(18\). At \(t\le5\), use \(1.6\cdot5^{3/2}<18\). This proves the first bound for both original masks combined, also covering the initial first-mask-only row. For the weighted sum apply the unimodal integral for the empty single in the previous proof with constant height \(L=1.6\) and break point \((18/L)^{2/3}\). The result is at most \((2/3+1/K)18^{2/3}L^{1/3}<5.7\).

For the decorated triple, splitting \(i+l\) gives the bound
\[
 \frac1K\sum_{i+l\le K}\frac{i+l}{K} E_i |A_l|
  \le\min\big((5.7\cdot5.2+18\cdot1.21)/Y,\ 1.6Y/3\big)<5.24 .
\]
The second bound follows by summing \((i+l)/K\) over the full triangle. Counting each single index at most \(K-1\) times, the two downward losses divided by \(K\) are now at most
\[
           \frac{2.46\delta}{ru^2},\qquad
           \frac{10.94\delta}{ru}+\frac{3K}{8(n-1)}.
\]
On the successive bands cut at \(r=32/64,48/64,60/64,63/64\), lower-bound each product in the denominator by its smaller endpoint value. Both \(ru^2\) and \(ru\) have only an interior maximum there. The empty losses are below \(0.045,0.129,0.478\); the decorated losses are below \(0.153,0.201,0.376\). These lie below the original [exact free lower margins](../verification/free-band-proportion.log), respectively \(0.332,0.383,0.509\).

On the omitted strip \(X=Hu\le17/20\) the empty covariance argument still applies since \(1+\delta<1.006\). In the three raw free lower bounds of the preceding proof replace \(3/7\) by \(4/(3\pi)<0.425\) and \(6/7\) by \(0.85\). Direct substitution gives margins before division by \(r\) greater than \(0.017\) for all three masks. The three changes have total magnitude at most \(\delta(2X/2+0.93)\), since the early raw factor divided by \(u\) is at most \(X/2\) for every mask and the late factor divided by \(u\) is below \(0.93\). The possible adverse drift costs less than \(0.00001\). The retained margin is positive. In the \(Y=ku\ge128,\ X>17/20\) tail, the empty losses compared with the four original margins are bounded respectively by
\[
 \delta X(4/128+1/330),\quad
 \delta(5.2\cdot22/128+104/128^{3/2}),\quad
 \delta(5.2\cdot22/128+104/128^{3/2}),\quad
 \delta(1.21+0.22).
\]
These are below \(0.0023X,0.011,0.026,0.01\). The marked losses are below \(3(1.6)\delta H/r+0.001H<0.087H\). This proves all omitted increments, so the inherited starting cases and equal-height identity close the entire band.

## The central perturbation

The orthonormal recurrences on \(r\le1/2\) now have \(\gamma_j<1.006,\ \gamma_{j+1}-\gamma_j<1.52/n,\ |e_j|<0.52j/n^2,\ 1/r<1.001n\). Indeed the amplitude follows from \((256/255)^{3/2}\) and its logarithmic derivative \(3/[2(n-K+1)]\). In the [orthonormal state step](../../phase-nine/schubert/central-all-ranks.md) at degree \(k=n-j\), the entry denoted there by \(e_k=1/a_k-2\) is at most \(1.01\cdot3/[4(255/256)^2 n^2]<0.765/n^2\), and \(0<b_k<7/n^3\). Thus the perturbation matrix has norm at most \(b_k+e_kr/u<0.445/n^2\). Here \(n\ge8704\). Telescoping rotations and dividing their second coordinate by \(u\ge\sqrt3/2\) gives the asserted \(0.52j/n^2\) residual for the reverse polynomial.

In the [central transfer](short-proportion-512.md), the empty single prefix now costs at most \([27(1.52)+1.006(0.52)(1.001)(4.32)]\sqrt D/n<44\sqrt D/n\). For a decorated prefix the bound is \(17(1.52)D/n+1.006(0.52)(1.001)(14)\sqrt D/n<34D/n\). The two singles and the drift therefore cost at most \(118K\sqrt H/n\) or \(69HK/n\), respectively. The triple amplitude costs \(71(1.52)K/n\) or \(242(1.52)K/n\). Its residual per unit shift is below \(1.006(0.52)(1.001)(33\sqrt K+29)/n<3.5K/n\), with shift weights one or at most \(2.75\). Altogether
\[
 |Q_n-Q^*|<
 \begin{cases}
   (118\sqrt H+112)K/n &\text{empty},\\
   (69H+378)K/n &\text{decorated}.
 \end{cases}
\]
At the individually tested empty groups this is below \(K/4\) from \(K=34\). The untested empty lower bound \(0.23(K-1)+1.27H-71\), \(K\ge337\), dominates using \(H=3\) on the lower side and \(H=K\) on the loss side, first at \(337\) and then by monotonicity. For a decorated group through \(K=112\) the tested free bound \(K/3\) exceeds the loss. When \(K>112\) and \(R=(H^2+(K-63)H)/8-257.5<0\), necessarily \(H\le51\) after diagonal reduction and \(K<750\). These cases were tested with free bound \(K/4\), greater than \((69\cdot51+378)/256\). If \(R\ge0\), the free bound exceeds \(R+16\). For \(H\le53\) the loss is below \(16\); above this, \(R\ge H(H-31)/4-257.5\) already exceeds the loss at 54 and grows faster. This completes every central group using the [existing certificates and remainder bounds](finite-central-cutoff.md).

The single-column signs and alternating-node count are the same as for the preceding theorem. Any still unresolved height pair therefore has \(34\le K<2\cdot10^{19}\), \(K<n<256K\), in addition to the separate spectral restrictions. [Tall-column cutoff](normalized-edge-slack.md)
