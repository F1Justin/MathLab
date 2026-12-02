# Pairing the forward and reverse factors at the actual spectral edge

**Theorem.** Every \(K\ge10^{60}\), every \(1\le H\le K<n\), all \(p,q\ge0\) and all independent finite nonnegative column weights give exactly \(n\) simple negative roots on the board \(1^p,2^q,H,K\). Combined with the [true short-proportion theorem](free-all-to-finite.md), this holds without any height condition at every \(n\ge2\cdot10^{63}\). A possible double-column exception has \(26\le K<10^{60}\) and \(K<n<2000K\).

We keep the inherited [finite high-frequency theorem](finite-upper-frequency.md) and replace three estimates in the [earlier effective cutoff](effective-double-height.md): the common continuum margin, the whole-triangle transfer error, and the small-first-row linearization. The signed reverse factor can be large near its reflected endpoint, while its companion forward factors have the compensating Jacobi decay.

As before, it remains to treat \(n<2000K,\ Ku<10^6,\ Y=K\theta\ge1/3\) at a positive anchor \(r=\cos\theta\), \(u=\sin\theta\). For \(K\ge10^{60}\) we have \(\theta<2\cdot10^{-54}\). With \(c\) the positive \(J_1\)-zero of the same index, \(3<c<3\cdot10^9\), \(0<c-n\theta\le 3\theta/2\). Put \(D=10^{15}\), \(g=2J_1(t)/t,\ q(t)=-g(c-t)/g'(c)\), \(\widehat q_i=uV_i/r\). The earlier proof gives
\[
 |g'(c)|^{-1}\le D,\quad |\widehat q_i|\le2D,\quad
 |D_{n,1}/u-g'(c)|<4\theta,\quad |A_{n-i}-g(c-i\theta)|<2\theta .
 \tag{1}
\]
The forward \(A_i\) approximates \(g(i\theta)\) within \(\theta\), and \(F_{i,S}/(m_Su)\) approximates \(g'(i\theta)\) within \(3\theta\).

For \(p=0,1,2\), \(|g^{(p)}(t)|\le16(1+t)^{-3/2}\) for \(t\ge0\). Through \(t=2\) this follows from the semicircle formula; thereafter use \(|g|\le2t^{-3/2},\ |g'|\le3t^{-3/2}\) and \(g''=-g-3g'/t\). The same energy bound as in (1) gives \(|g'(c)|^{-1}\le c^{3/2}\). Thus
\[
 |g^{(a)}(s)q^{(b)}(s)|\le256\quad (a\le2,\ b\le1),
 \qquad
 |g^{(a)}(s)g^{(d)}(t-s)q^{(b)}(t)|<725
 \quad(0\le s\le t\le c,\ a,d\le2,\ b\le1).
 \tag{2}
\]
Indeed \((1+s)(1+c-s)\ge c\), and at least one of \(s,t-s\) is at least \(t/2\). The remaining unpaired derivative is bounded by one.

## A stable denominator in the full triangle

For either continuum summand \(e_0,e_1\) of the earlier proof, apply (2) before subtracting the finite fractions. Every coefficient \(B\) multiplying \(q(i\theta)\) in the two summands satisfies \(|B|\le2,\ |Bq(i\theta)|<1000\). Since \(\widehat q_i=-A_{n-i}/(D_{n,1}/u)\), (1) gives
\[
        |B(\widehat q_i-q(i\theta))|
              \le 2D[2\theta|B|+4\theta|Bq(i\theta)|]<8100D\theta.
\]
The separate forward-factor errors on the two terms total less than \(20D\theta\), and the normalized raw drift costs less than \(5\theta\). Hence each normalized sampled summand differs from its continuum value by less than \(20000D\theta\). By (2) each integrand has magnitude below 1300 and each partial derivative below 4000. The ordinary rectangle comparison, omitting at most two initial mask rows and the diagonal half-cells as in the earlier proof, costs less than
\[
              (20000D+8000)c^2\theta+4000c\theta<6\cdot10^{38}\theta.               \tag{3}
\]
The scalings of the full quotients remain \(u\theta^2\) for empty and \(\theta^2/m_S\) for a nonempty raw mask. The bounds apply separately to the two raw masks of the combined group.

For \(X=H\theta\ge10^{-5}\) the common continuum margin exceeds \(10^{-14}\). Indeed through \(X=1/256\) use the [uniform origin bound](interior-triangle.md), \(E_0>X^2Y/32,\ E_1>XY/16\). Here \(Y\ge1/3\ge16X\). At \(X\ge1/256\) and the first fifty nodes the existing [directed triangle record](../verification/all-bessel-triangles.json) gives the same \(10^{-14}\) by the first-row and integer slack estimates in the earlier effective proof. For \(c>160\) its inherited analytic rectangle, diagonal and reflected bounds exceed \(10^{-9}\) on the lower half and \(10^{-5}\) on the upper half in this range. At \(\theta<2\cdot10^{-54}\) the error (3) is less than \(1.2\cdot10^{-15}\).

## The retained first-row scale

Now suppose \(X<10^{-5}\). For each allowed \(j\le H,\ j<k\le K\), write \(s=j\theta,\ t=k\theta\) and \(L'(t)=1+g'(t)q(t)\). The actual empty pair divided by \(j\), and each decorated pair divided by \(m_S\), differ from \(L'(t)\) by at most
\[
                              2000 X+10^{32}\theta .                              \tag{4}
\]
For empty the first term \(A_j V_j/(rj)\) is within \(10X\) of one by the same short-index Volterra calculation as in the earlier cutoff. Its second term is
\[
    \frac{A_k-A_j A_{k-j}}{ju}\widehat q_k .
\]
The first factor has modulus at most \(1/2\) by the semicircle covariance. Replacing \(\widehat q_k\) by \(q(t)\) costs at most \(10^{31}\theta\) by (1). Telescope \(A_k-A_{k-j}\) into its consecutive differences divided by \(u\). Each differs from \(g'(\ell\theta)\) by \(4\theta\) at most. Multiplying this error by \(|q(t)|\le D\) costs \(4D\theta\). For every \(\beta\in[t-s,t]\) we have \(|g''(\beta)q(t)|<725\): since \(s<10^{-5}\), \(1+\beta\ge(1+t)/2\), and the argument of (2) applies. Moving the averaged derivative to \(g'(t)\) therefore costs at most \(725X\). Finally \(|1-A_j|/(ju)\le X\) and \(|A_{k-j}q(t)|\le725+D\theta<726\), proving (4) for the empty pair.

For a decorated pair the first-row factor obeys \(|F_j|/(m_Su)\le X/4\). Its true companion is \(\widehat q_j-A_{k-j}\widehat q_k\). At \(s\le10^{-5}\), \(|q(s)|\le16\), since \(1+c-s>c\); also \(|A_{k-j}q(t)|<726\) as above. The absolute finite reverse error at either index is below \(10^{31}\theta\). The remaining term \(F_k\widehat q_k/(m_Su)\) approximates \(g'(t)q(t)\) using (1), and the normalized drift is within \(5\theta\) of one. These estimates give (4) also for each original decorated mask.

The [Bessel prefix theorem](../../phase-nine/schubert/large-rank-theorem.md) gives \(L(Y)>Y/8\). From (2), \(|L'|\le257,\ |L''|\le512\). The lower endpoint loss of a right-end sum starting after \(j\) is at most \(257X\), and its quadrature loss is at most \(512Y\theta\). Consequently
\[
 \theta\sum_{k=j+1}^{K} L'(k\theta)
              \ge Y/8-257X-512Y\theta>0.11Y .
\]
The cumulative cost of (4) is below \(0.021Y\) here. Summing each strictly positive normalized \(k\)-row proves the claim at every allowed \(H\), including bounded first heights. The first-mask-only row \(j=2\) in the combined group retains its own summation. The single-column groups and Jacobi endpoints and parity complete the proof.
