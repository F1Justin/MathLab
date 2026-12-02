# Every outer decorated row pair, at arbitrary heights

For \(63/64\le r\le1\), every admissible individual row pair \(j<k\) in each original nonempty short mask has strictly positive free mixed quotient, uniformly over \(j,k\). More precisely the quotient divided by its multiplicity \(m_S=1,2,1\) for \(S=\{1\},\{2\},\{1,2\}\) exceeds \(1/200\). The first-mask-only row \(j=2\) in the combined group is included. At every genuine positive node in the same angular band with \(K\le n/2000\) the strict signs still hold for each individual decorated pair. On this outer band only the empty mask can require an additional free sign test.

Let \(u=\sin\theta,\ r=\cos\theta,\ a=e^{i\theta}\) and \(F_i=D_{i,S}\). Here \(u<0.177,\ \theta<0.18,\ u/\theta>0.994\). The last inequality follows from \(\sin\theta/\theta\ge1-\theta^2/6\). If \(Y=k\theta\le\pi\), the [first-half-wave proof](free-scaled-polynomials.md) shows \(F_j A_{k-j}U_{k-1}\le0\), \(|D_{i,1}|/u,|D_{i,12}|/u\le3/7,\ |D_{i,2}|/u\le6/7\). Subtracting the two single-term losses from the three drifts \(1,2-5u^2/2,1-u^2/2\) gives more than \(m_S/200\). The free endpoint \(u=0\) follows directly.

## A bound for the two oscillating sines

For every integer \(l\ge1\),
\[
                         |1-A_l(r)a^l|<1.71 .                      \tag{1}
\]
Write \(z=l\theta\). If \(z\le2.02\), the first-half-wave proof gives \(0\le A_l\le1\). As the squared norm is convex in \(A_l\), its maximum on this interval is at most \(\max\{1,2-2\cos(2.02)\}<1.71^2\), for instance by the alternating cosine series through degree six. If \(z\ge2.02\), then \(lu>.994(2.02)>2\). The [Jacobi energy envelope](free-frequency-cutoff.md) gives \(|A_l|\le2(lu)^{-3/2}<0.71\), proving (1). In particular \(|\sin(j\theta)-A_{k-j}\sin(k\theta)|<1.71\).

## The adverse sign of the later marked factor

For \(g(t)=2J_1(t)/t\),
\[
 g'(t)\le0\ \ (0\le t\le5.1),\qquad
 g'(t)<0.13\ \ (t\ge0),\qquad
 |g'(t)|<0.13\ \ (t\ge5.6).                                      \tag{2}
\]
To check the first bound write \(g'(t)=-t B(t^2/4)/4\) with \(B(v)=\sum_{p\ge0}2(-v)^p/[p!(p+2)!]\). Its derivative is \(-C(v)/3\), where \(C(v)=\sum_{p\ge0}6(-v)^p/[p!(p+3)!]\). Through \(v_0=2601/400\), alternating remainders give \(C(v)\ge1-v/4+v^2/40-v^3/720>0\): this cubic decreases and is positive even at \(v=651/100\). Therefore \(B(v)\ge B(v_0)>0\); the last rational comparison is \(\sum_{p=0}^7 2(-2601/400)^p/[p!(p+2)!]>0\), obtained by clearing its positive denominator. The terms decrease after the linear term in both of these Taylor bounds. For \(5.1\le t\le5.6\), \(|g''|\le1/4\) gives \(g'(t)\le 1/8\). For \(t\ge5.6\), use the [Bessel energy at order two](../../phase-nine/schubert/large-rank-theorem.md):
\[
 |g'(t)|=2|J_2(t)|/t
       \le\frac{2\sqrt{2/\pi}}{t^{3/2}\sqrt{1-15/(4t^2)}}<0.13.
\]
The denominator is increasing there and the claimed comparison holds at \(t=28/5\).

The differentiated [Jacobi–Bessel transfer](../../phase-nine/schubert/sturm-transfer.md) gives, for \(i\ge1\),
\[
 \frac{D_{i,1}}u
 =T\left[\frac{i+1/2}{i+2}g'((i+1/2)\theta)+e_i\right],\qquad
 |e_i|\le 2\theta/(i+2),\quad T=(\theta/u)^{3/2}<1.01 .
\]
Indeed \(|h_{i-1}'-g'|\le\theta/(i+1/2)\), \(|h_{i-1}|\le1\), and \(0\le T'/T\le\theta\) since \(\sin\theta-\theta\cos\theta\le\theta^3/3\).

We claim for every original decorated mask and every \(Y\ge\pi\) that
\[
                  \frac{F_k}{m_S u}\sin(k\theta)\ge-0.155 .       \tag{3}
\]
If \(\pi\le Y\le5\), \(\sin Y\le0\). Both arguments \((k\pm1/2)\theta\) are below \(5.1\), and \(k\ge18\), so \(D_{k,1}/u,\ D_{k-1,1}/u<0.02\) from (2). The exact shifts \(D_{k,12}=D_{k,1}+u^2A_{k-2}/4,\ D_{k,2}=D_{k,12}+rD_{k-1,1}\) add at most \(u/4<0.045\). This gives (3). If \(5\le Y\le2\pi\), \(k\ge28\), so the same two first masks have upper bounds \(1.01(0.13+0.36/29)<0.144\). Now \((k-2)u>0.994(5-0.36)>4.61\), giving \(u|A_{k-2}|/4<(0.177/4)\,2/(4.61)^{3/2}<0.009\). Again the sine is nonpositive. Finally if \(Y\ge2\pi\) both shifted arguments exceed \(5.6\), and the identical estimates bound the absolute values instead. They prove (3) throughout.

## Raw pair signs

Before the harmless positive division by \(r\), a pair divided by its multiplicity is
\[
 \frac{r C_S}{m_S}
 +\frac{F_j}{m_Su}[\sin(j\theta)-A_{k-j}\sin(k\theta)]
 +\frac{F_k}{m_Su}\sin(k\theta).
\]
The semicircle bound \(|D_{j,1}|/u\le4/(3\pi)<0.425\) and the two shift identities place \(|F_j|/(m_Su)\) below \(0.425,0.448,0.470\), respectively. The three drift lower bounds for \(rC_S/m_S\) are \(63/64,\ (63/64)(1-5(0.177)^2/4),\ (63/64)(1-(0.177)^2/2)\). Subtracting \(1.71\) times the corresponding first bound and then \(0.155\) leaves more than \(1/200\) in all three cases. This proves the height-independent free margin.

At a finite node with \(K\le n/2000\), [raw reverse comparison](finite-short-proportion.md) gives \(|uV_j-\sin(j\theta)|<0.00151\) through \(K\). The normalized correction from all three products is below \(3(0.47)(0.00151)/r<0.0022\). The first drift is exact and the second increases. The two-short drift loses only \(3u^2/[4(n-1)]<0.00001\), since \(n\ge6000\). The free margin absorbs both effects.
