# An exterior disk bound with no starting degree for the Eulerian square

Let \(H_n(x)=\sum_{j=1}^n A(n,j)A_j(x)\), where \(A(n,j)\) counts permutations of \(n\) letters with \(j-1\) descents and \(A_j(x)=\sum_k A(j,k)x^k\). For **every** \(n\ge1\), every zero of \(H_n\) satisfying \(\log |x|\ge100\sqrt n\) is simple and strictly negative. Moreover at least
\[
                      \max(0,\lfloor\sqrt n/100\rfloor-5)
\]
distinct zeros belong to this exterior range. The [all-degree unit-disk theorem](all_rows_unit_disk.md) therefore confines any unresolved zero of the original all-row conjecture to \(1<|x|<\exp(100\sqrt n)\). The earlier [paired-rank bound](effective_outer_ranks.md) isolates order \(\sqrt{n/\log n}\) prescribed exterior ranks at arbitrary degrees. The argument here resolves possible collisions of the first two lattice factors with explicit error bounds throughout a square-root range. [Mao and Wang, Section 4](https://arxiv.org/html/2607.01572v1#S4)

Put \(R_n(w)=w^n H_n(1/w)\). At \(w=e^{-T}z,\ T\ge100\sqrt n\), put \(s=n/T\). The double sum for \(R_n\) runs over \(A,B\ge1,\ A+B\le n+1\), with weights \(E(n,A-1)E(n-A+1,B-1)e^{-T(A+B-2)}z^{A+B-2}\), where \(E(m,k)=A(m,k+1)\). Its model weights are
\[
             W(A,B)=A^n B^{\,n-A+1} e^{-T(A+B-2)} .
\]

## Bounded centers

If \(s<1\), each true radial summand at \(|z|=1\) is at most \(q^{A+B-2}\) with \(q=2^n e^{-T}\), by \(A\le2^{A-1},\ B\le2^{B-1}\), and the Eulerian bin bound \(E(m,k)<(k+1)^m\) for \(k>0\), with equality at \(k=0\). Here \(q<1/4\): for \(n\ge5\) use \(T>n\), and otherwise \(T\ge100\sqrt n\). The positive constant term 1 dominates since \((1-q)^{-2}-1<1\).

For \(1\le s\le10^9\) set \(L=\lceil s\rceil+1\). Then
\[
 n\ge10^4s^2>24(L+1)^2\log(8(L+1)),
\]
since \(L+1\le4s\) and \(\log(8(L+1))<23\). The cited paired-rank theorem makes the first \(2L\) roots of \(R_n\), ranked by complex modulus, simple and negative. Its lower modulus bound at the last of those ranks exceeds \((L/(L+1))^n/3\). This is greater than \(e^{-T}\), because \(n(1/s-1/L)\ge10^4s/(s+2)>\log3\). This proves the exterior assertion in this range.

## A two-factor approximation with explicit error

Assume \(s>10^9\). Choose an integer maximum \((P,Q)\) of \(W\) on the original triangle. One-coordinate backward comparisons give \(P,Q\le s+1\). Both forward comparisons are consequently admissible. They give \(P+1\ge n/(T+\log Q)\), \(Q+1\ge(n-P+1)/T\), hence
\[
                  0.99s\le P,Q\le1.01s ,
\]
using \(T\ge10^4s\). As in the [exterior expansion](exterior.md), set \(i=A-P,\ j=B-Q\) and
\[
 u_i=(1+i/P)^n e^{-(T+\log Q)i},\qquad
 v_j=(1+j/Q)^{n-P+1}e^{-Tj},\qquad
 U(z)=\sum_{i\ge1-P}u_i z^i,\quad V(z)=\sum_{j\ge1-Q}v_j z^j .
\]
Both coefficient sequences have maximum one at zero. Write \(D=z\,d/dz\) and \(F(z)=R_n(e^{-T}z)/(W(P,Q)z^{P+Q-2})\). Throughout \(e^{-0.2}\le|z|\le e^{0.2}\),
\[
          \left|F-UV+Q^{-1}(DU)(DV)\right|\le 10^5/Q^2 .          \tag{1}
\]

Here are absolute tail estimates for (1). On \(s/2\le A,B\le2s\), and up to two extra lattice steps at its boundary, the curvature from the scalar log powers is at least \(\kappa=n/(5s^2)\ge2000\). Thus on this range
\[
             u_i\le \exp[-\kappa |i|(|i|-1)/2]
\]
and similarly for \(v_j\), by summing neighboring log ratios outwards. At \(\pm1\) the product of the two weights is at most \(e^{-\kappa}\). Outside the interval the outward ratios are at most \(e^{-\kappa s/4}\) by global log-concavity after reaching an offset of modulus at least \(s/3\); the first exterior weight is at most \(e^{-\kappa s^2/30}\). In particular scalar tails with \(|z|^{i}\) and up to three powers of the offset have total less than \(e^{-s}\). These statements follow by summing their geometric bounds; for example successive ratios after adding these powers and \(e^{0.2|i|}\) are at most \(16e^{0.2-\kappa s/4}<1/2\). On the retained rectangle,
\[
 \sum_i (1+i^2)e^{0.2|i|+0.02i^2}u_i < 7
\]
and the same for \(v\): degrees \(0,\pm1\) contribute less than 6, and both remaining Gaussian tails together are less than 1.

The normalized model multiplier relative to \(u_i v_j\) is \(\exp[-i\log(1+j/Q)]\) with the first \(i\) an integer index. Because \(B/Q\ge0.49\), subtracting \(1-ij/Q\) leaves an absolute error at most
\[
        \frac{10}{Q^2}(|i|j^2+i^2j^2)e^{3|ij|/Q}.
\]
This follows from the real log and exponential Taylor remainders. The two preceding scalar sums and \(3|ij|/Q\le0.02(i^2+j^2)\) put its total below \(1000/Q^2\). Replacing the true Eulerian summands by these model weights in the rectangle costs at most \(200(n+1)e^{-0.45T}<Q^{-2}\). Indeed the exact alternating formula bounds the relative error of \(E(n,A-1)\) versus \(A^n\) by the absolute omitted sum \(\exp((n+1)e^{-n/A})-1\le2(n+1)e^{-n/A}\). Use the same argument for \(E(n-A+1,B-1)\). The true factors are bounded above by the model powers, so the relative errors add. In the rectangle \(n/A\ge T/2,\ (n-A+1)/B\ge0.45T\), and the sum of normalized model moduli is below \(7^2\) by the preceding scalar estimates. Here \((n+1)e^{-0.45T}Q^2\ll1/200\) follows from \(T\ge100\sqrt n\), \(s>10^9\), and \(Q\le n\).

For the exterior of the rectangle bound true weights by the model and use \(B^{1-A}\le1\). After absorbing the factor \(|z|^{i+j}\), each weight is at most
\[
 e^{2T+0.2(P+Q)}
        (A^n e^{-(T-0.2)A})(B^n e^{-(T-0.2)B}).
\]
For \(T'=T-0.2,\ s'=n/T'\), the log loss from an individual real maximum is \(n(v-1-\log v)\) at \(v=A/s'\) or \(B/s'\). An outside coordinate satisfies \(v\le0.501\) or \(v\ge1.99\), costing at least \(0.18n\). Comparing the two scalar maxima to those at \(T\) costs \(2n\log(T/T')<s\). The actual \(W(P,Q)\) is at least the model at \(A=B\) equal to the nearest integer to \(s\), within a loss \(2n/s^2+2s\log(2s)\) of the product of the two real maxima at \(T\), with the common \(e^{2T}\) restored. Each of these losses is smaller than \(0.01n\), since \(T\ge10^4s,\ s>10^9\). Summing at most \(n^2\) outside summands therefore costs less than \(n^2e^{-0.14n}<Q^{-2}\) in the normalized row. Together with the scalar tails this proves (1).

## A real sign at every possible collision

For either scalar series keep its central coefficient and its larger neighbor. The above curvature guarantees
\[
        U(-e^y)=1-a e^{\tau y}+e_U(y),\qquad
     0\le a\le1,\quad \tau=1\ \text{or}\ -1,
 \quad |e_U|+|e_U'|<10^{-40}\quad(|\Re y|\le0.2),                 \tag{2}
\]
and the same holds for \(V\) independently. Indeed the smaller neighbor is at most \(e^{-1000}\); the further terms and derivatives satisfy the preceding geometric and Gaussian bounds. In this coordinate \(D=d/dy\).

Suppose an actual root has \(|z|=1\) and write \(z=-e^y,\ y=i\theta,\ |\theta|\le\pi\). By (1) and (2), \(|UV|<3/Q\), so at least one scalar modulus is less than \(10^{-4}\). Call it \(U\). Formula (2) yields \(a>0.9998\) and \(|\theta|<0.0003\): use \(|1-a e^{i\theta}|^2=(1-a)^2+2a(1-\cos\theta)\). On the real interval \([-0.001,0.001]\) the two endpoint values of \(U\) have opposite signs, so it has a real zero \(A_0\) in that interval. On the complex disk \(|y|\le0.1\), the real part of \(-\tau U'(y)\) exceeds \(0.88\), by (2). Integration on a straight segment shows \(U\) is univalent there and \(|U(y)|\ge0.88|y-A_0|\).

If \(|V(0)|\ge0.01\), on \(|y|\le0.003\) one has \(|V(y)|>0.006\) by (2). On \(|y-A_0|=0.002\) the modulus of \(UV\) consequently exceeds \(10^{-5}\), whereas (1) bounds \(|F-UV|<3/Q\). Rouché isolates one zero including multiplicity. Its disk contains the given point and is invariant under conjugation, so the zero is real and simple in \(y\).

If \(|V(0)|<0.01\), its own coefficient in (2) is greater than \(0.989\). Its values at \(\pm0.02\) have opposite signs and its unique real zero \(B_0\) belongs to this interval. Again the real part of its derivative with the appropriate sign exceeds \(0.88\) on \(|y|\le0.1\). On \(|y|=0.08\) the product is at least \(0.88^2(0.08-0.02)^2\) in modulus. By (1) Rouché counts two roots, including multiplicity, in that disk. Divide \(F\) on the real interval by the product of the two derivative signs (a number equal to \(1\) or \(-1\)). The similarly normalized product \(UV\) is positive at both endpoints \(\pm0.08\), with modulus at least the preceding lower bound. At \((A_0+B_0)/2\) it is nonpositive, including when \(A_0=B_0\). There the mixed term in \(F\) has normalized sign negative, with modulus at least \(0.88^2/Q\), larger than \(10^5/Q^2\) since \(Q>0.99\cdot10^9\). Thus two distinct real crossings account for the exact local count, and the given zero is one of them. This completes the exterior exclusion for every \(n\).

## Counting exterior ranks

Set \(s_0=\sqrt n/100\). If \(5\le s_0\le10^9\), apply the effective paired-rank theorem with \(L=\lfloor s_0\rfloor-1\). Its threshold holds since \(s_0^2=n/10^4\). The upper bracket for the \(2L\)-th reciprocal modulus is at most \(5(L+1)(L/(L+1))^n<e^{-100\sqrt n}\). For this comparison use \(\log(1+1/L)\ge1/(L+1/2)\), obtained by integrating \(1/u\) on \([L,L+1]\) and Jensen's inequality, so \(n(\log(1+1/L)-1/s_0)\ge5000>\log(5(L+1))\). These \(2L\) roots suffice. For \(s_0<5\) the stated lower bound is zero.

If \(s_0>10^9\) use \(T=100\sqrt n\), \(s=s_0\) in (1)–(2). Choose \(\delta\) from \(\{-0.18,-0.10,-0.02\}\) so that it has distance at least \(0.035\) from each real tie value of the two scalar binomials \(1+az^\tau\) in (2), namely \(-\tau\log a\) for \(a>0\). Each such value can exclude at most one candidate. On \(|z|=e^\delta\) each binomial has modulus at least \(1-e^{-0.035}>0.03\). By (1)–(2) the actual centered Laurent expression \(F\) is closer than \(10^{-5}\) to their product (also allowing the \(Q^{-1}DU DV\) contribution). Each binomial winds either zero times or \(\tau\) times; after restoring \(z^{P+Q-2}\) the actual polynomial therefore has at least \(P+Q-4\ge1.98s_0-4\) roots within \(|w|=e^{-T+\delta}\). The Laurent prefactor has no zero or pole on the counting circle, and the winding comparison is justified directly by the nonvanishing straight-line homotopy. The already proved exclusion makes each enclosed root a simple negative one. This proves the stated rank count.
