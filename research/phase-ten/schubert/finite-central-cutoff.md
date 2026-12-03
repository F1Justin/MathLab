# An effective cutoff on the actual central spectrum of two long columns

For every positive zero \(0<r\le1/2\) of \(A_n\), all four present mixed node quotients have the strict Schubert sign whenever **\(K\ge30\,000\) or \(n\ge220\,000\)**. The bounds are simultaneous for every \(1\le H\le K<n\), for all \(p,q\) and independent nonnegative column weights. This is a node-sign theorem. Outside the [bounded-height result](double-large-height.md), any remaining central mixed-sign failure has \(26\le K<30\,000,\ K<n<220\,000\). The proof uses the complete free central certificate and a uniform estimate for the true finite-rank three-piece term.

## The empty single prefix

Use \(u=\sqrt{1-r^2}\), \(z=e^{i\theta}\), \(S_{D,n}=\sum_{j=1}^D A_j V_j/r\), and let \(S_D^*\) replace \(V_j\) by \(U_{j-1}\). Uniformly on the central interval,
\[
 u^2S_D^*<3.39\quad(D\ge0),\qquad u^2S_D^*>0.23\quad(D\ge3),
 \qquad |u^2 S_D^*-2|<9/\sqrt D\quad(D\ge1).                    \tag{1}
\]
The [free Fejér formula](free-frequency-cutoff.md) gives the second bound. Its total weight \(W=\sum_{m\ge1}(m+1)\delta_m\) is at most four. The odd weight \(W_o\) equals \(S_D^*(0)\), as is seen at \(2\theta=\pi\). In the [central Catalan pairing](free-central-blocks.md) write \(c_a=4^{-a}\operatorname{Cat}_a\), so \(\sum_{l>a}c_l=(2a+1)c_a\) by telescoping the Catalan ratio. Therefore \(S_{2a}^*(0)=2-2(2a+1)c_a\) and \(S_{2a+1}^*(0)=2-(2a+1)c_a\), giving \(W_o<2\). For even \(m\) the normalized sine ratio is \(\sin((m+1)\eta)/[(m+1)\sin\eta]\) with \(0\le\eta=\pi-2\theta\le\pi/3\). It can be negative only if \((m+1)\eta>\pi\), giving an absolute bound \(c=2/(3\sqrt3)\) when negative. For odd \(m\) the ratio is at least \(-1\). Hence \(u^2 S_D^*\le[(1+c)W+(1-c)W_o]/2<3+c<3.39\).

For the last estimate in (1) put \(L=D+1\), \(w=1-T+Tz^2\) with \(T\sim\mathrm{Beta}(3/2,3/2)\), and \(q_L=\mathbb E[w^L/T]\). The same free prefix formula gives \(u^2S_D^*=2-\Re(z^{-1}q_L)/(2r)\). Pair the two halves of the beta integral. On \(0<t<1/2\), \(|w|^L\le e^{-Lu^2t}\) and the summed density divided by its corresponding \(T\) is \(8/(\pi\sqrt{t(1-t)})\). It follows that \(|q_L|\le8\sqrt2/(\sqrt\pi u\sqrt L)\). In addition \(q_L'=2i z^2 Lp_D\), with \(|p_D|\le2.16D^{-3/2}\). The derivative of \(z^{-1}q_L\) thus has modulus \(<16.1/\sqrt D\). Its real part vanishes at the central angle. Integrate over an interval of length \(\arcsin r\le(\pi/3)r\), giving (1).

For \(n\ge257,\ 1\le D\le n/2\) one has
\[
               |u^2(S_{D,n}-S_D^*)|\le274\sqrt D/n .             \tag{2}
\]
Use \(V_j=\gamma_j(U_{j-1}+E_j)\), \(\gamma_1=1,\ 0\le\gamma_{j+1}-\gamma_j\le9/n,\ \gamma_j<2.83,\ |E_j|\le2.4j/n^2\) from the [orthonormal recurrence](../../phase-nine/schubert/central-all-ranks.md). In summation by parts against \(\gamma_j-1\) replace the partial sums by \(u^2 S_j^*-2\), since the first multiplier is zero. By (1) the resulting bound is \(81\sqrt D/n+(81/n)\sum_{j<D}j^{-1/2}<243\sqrt D/n\). At a genuine node \(1/r\le n+3/2\) as in the [finite convolution proof](finite-central-convolution.md). The remaining term costs at most \(2.83(2.4)(1.006)(4.32)\sqrt D/n<30\sqrt D/n\), using \(\sum_{j\le D}j|A_j|<4.32\sqrt D\).

For \(n\ge15\,000\) these bounds imply \(u^2 S_{D,n}>0.12\) at every \(3\le D<n\). For \(3\le D\le36\) the loss in (2) is at most \(274\cdot6/15\,000<0.11\); through \(D=36\), including the first two degrees, its upper bound is \(3.50\). Between \(36\) and \(n/2\), the distance to two is at most \(9/\sqrt D+274\sqrt D/n\). This is convex in \(\sqrt D\) and at both endpoints is below \(1.70\), using \(n\ge15\,000\). Beyond \(n/2\) use the [exact reflection](../../phase-nine/schubert/one-small-double.md)
\[
 u^2 S_{D,n}=\frac{4n(n+1)}{(n+3)(n+4)}-u^2 S_{n-1-D,n}.
\]
The first term is greater than \(4-24/n\) and every reflected prefix is below \(3.70\), including the zero prefix. This proves the claim.

## The decorated prefixes and the unrestricted-height tail

Write \(C_{G,D,n}\) for the nonconstant single correction and \(B_{G,D,n}\) for that correction plus its raw drifts. For \(n\ge257\), the [central single-column estimates](../../phase-nine/schubert/central-all-ranks.md) give \(C_{G,D,n}\ge-55\) for every \(D\). Through \(D\le n/2\) the free partial sums of each grouped correction are in \([-7,10]\). Summation by parts shows that inserting \(\gamma_j\) costs at most \(17(\gamma_D-1)\le153D/n\). The additional \(E_j\) costs at most \(96\sqrt D/n\) by \(|F_j|\le7j^{-3/2}\) for the grouped correction and the same node bound as in (2). Hence
\[
 |C_{G,D,n}-C_{G,D}^*|\le249D/n\quad(D\le n/2).
\]
The one-column drifts differ from their free values by less than \(D/n\) because \(\alpha=(2n+1)/(n-1)=2+3/(n-1)\) and the shifted raw coefficients \(b,y\) have absolute value at most \(1/4\). The [single free margin](free-frequency-cutoff.md) now gives \(B_{G,H,n}>H/16\) for \(n\ge15\,000,\ 3\le H\le n/2\). For \(H>n/2\) the finite drift alone is at least \(0.49(H-2)\) and the correction is at least \(-55\), giving the same assertion.

Assume \(H<K\). The empty quotient has singles \((K-H-1)S_{H,n}+H S_{K,n}\). By (1)–(2) and the [absolute triple bound](finite-central-convolution.md), it exceeds \(0.12(K-1)-1500\) for \(n\ge15\,000\). In a decorated group combine the first singles with their drifts to get \((K-H-1)B_{G,H,n}\). The remaining drift is at least \((H-2)(H-1)/5\): each raw mask contributes its per-pair drift times \((H-s)(H+1-s)/2\), and in the combined group the first-mask drift compensates any negative second-mask drift, since \(1+\alpha b\ge0.49\). The remaining second correction is at least \(-55H\); for the combined group it is \((H-2)(C_{1,K,n}+C_{2,K,n})+C_{1,K,n}\). Thus every decorated quotient is greater than
\[
       (K-H-1)H/16+(H-2)(H-1)/5-55H-5000.                         \tag{3}
\]
At \(K\ge30\,000\) this is positive already using \((H-2)(H-1)/5\ge H^2/16-3H/5\) and \(H\ge3\). The same height bound suffices for the empty group. If \(H=K\), the exact mixed triangle equals that for \(H=K-1\); the case \(H<3\) is included in the one-long-column theorem after absorbing the short columns.

## Transferring the certified free remainder

Fix \(26\le K\le n/2\). To compare the three-piece part at the two ranks, keep \(n-k\) as the reversed piece throughout. In the [lattice interval bound](finite-central-convolution.md) no partition into three regions is then necessary. The change caused by \(\gamma_k-1\) is below \(71(9K/n)\) or \(242(9K/n)\) by its nonnegative expansion over the restrictions \(k\ge h\). For an individual shift, the additional error from \(E_k\) is at most
\[
 \frac{2.83(2.4)(1.006)}{n}\,(33\sqrt K+29)<52K/n .
\]
This uses the first moment of the two forward factors through \(K\). Thus the entire triple changes by at most \(700K/n\) for empty and \(2400K/n\) for decorated. Equation (2) bounds the total empty single changes by \(731K\sqrt H/n\), including the factor \(1/u^2\le4/3\). For the decorated corrections, the combination is \((K-H-1)C_{G,H}\) plus the second prefix or prefixes described above. Both changes together cost at most \(498HK/n\). The change of the raw drifts costs less than \(HK/n\), including the exceptional \(j=2\) row. We have proved
\[
 |Q_{n}-Q^*|\le
 \begin{cases}
 (731\sqrt H+700)K/n & \text{empty},\\
 (510H+2500)K/n & \text{decorated}.
 \end{cases}                                                       \tag{4}
\]

It remains to apply (4) at \(n\ge220\,000\), \(26\le K<30\,000\). Thus \(K<n/2\). In the [record of the full free central calculation](../verification/free-central-all.json), the integer minimum reported in each tested batch, multiplied by four, exceeds \(65536\) times the upper height of that batch. Every individually tested group therefore has \(Q^*>K/4\). For the other pairs the free proof gives sharper analytical bounds. In particular the free triplet costs found here are \(71\) and \(242\) in place of \(77\) and \(258\).

The empty group was tested at every \(K<337\), where its error in (4) is less than \(K/4\). At \(K\ge337\) its free value exceeds \(0.23(K-1)+1.27H-71\), using \(S_K^*>1.50\) from (1). If \(H<36\), the error is less than \(0.024K\), which suffices already at \(K=337,\ H=3\). If \(36\le H<400\), both single prefixes exceed \(0.5\), while the error is less than \(0.07K\). If \(H\ge400\), both exceed \(1.50\), while \(K<30\,000\) makes the error less than \(0.59K\). Subtracting the free triple bound gives strict positivity in each case.

For a decorated group put
\[
 R=(H^2+(K-63)H)/8-257.5 .
\]
The [free drift estimate](free-frequency-cutoff.md) with the free triple bound improved from \(258\) to \(242\) gives \(Q^*>R+16\). In \(26\le K\le749\), all cases with \(R<0\) were individually tested. In this range \(R<0\) implies \(H\le51\) by \(K\ge H+1\); hence the error is less than \(K/4\). For the other cases use
\[
 510HK+2500K
   =4080R+510(2060+63H-H^2)+2500K
   <4080R+3\,430\,000 .
\]
At \(R\ge0,\ n\ge220\,000\) this makes (4) smaller than \(R+16\). For \(K\ge750\), the quantity \(R+16-(510H+2500)K/220\,000\) increases in both \(H\) and \(K\) on \(H\ge3,\ K\ge750\), as is seen from its two partial derivatives. It is positive at \(H=3,\ K=750\). This proves the prescribed rank cutoff. The [all-rank height certificates](double-large-height.md) cover \(K\le25\).
