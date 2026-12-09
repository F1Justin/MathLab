# Global cutoff for the iterated Eulerian row

My cutoff is
\[
                         \boxed{\log n\ \ge 1200}.
\]
At this cutoff \(H_n\) has a simple zero at 0 and \(n-1\) **distinct, strictly negative** zeros. I use natural logarithms. This is a row result, not a claim of adjacent-row interlacing.

**Endpoint hypotheses.** The proof texts at the file pointers are not included in the question; in particular I cannot extract a starting hypothesis from either of the old endpoint proofs. I do not use the disk or square-root exterior theorems from those files. Below are replacement proofs. The hypotheses I obtain for the endpoints are:

* For \(\log n\ge1200\), a disk of radius \(\exp(T_*)\), with \(\sqrt n/50\le T_*\le\sqrt n/50+1\), contains only simple real zeros. Its boundary is zero-free.
* For \(n\ge1041\), the region \(\log |x|\ge100\sqrt n\) contains only simple negative zeros.

The second assertion uses the balanced edge input in the question. For the global conclusion the only other regional input is the **stated improved transition theorem**, with its stated start, not an extrapolation of its error estimate. In particular the new endpoint arguments need not preserve any mode labels from the transition proof.

## 1. Two auxiliary real-rooted polynomials

Write \(a_{n,j}=E(n,j-1)\), \(1\le j\le n\). Besides \(A_n\), use the polynomial
\[
 G_n(z)=\sum_{j=1}^n a_{n,j}j!z^j,\qquad K(z)=zG_n(z),\qquad N=n+1 .
\]
Both \(A_n\) and \(G_n\) have a simple zero at 0 and otherwise simple negative zeros. Here are proofs, including the one for the factorial weighting, which matters for the disk estimate.

With \(\vartheta=z\partial_z\), the Eulerian recurrence gives
\[
 A_{n+1}=z[(1-z)A_n'+(n+1)A_n],\qquad
 G_{n+1}=\vartheta[(1+(n+1)z)G_n-z^2G_n'] .
\]
In the first bracket the signs at the zeros of \(A_n\) are the signs of \(A_n'\); the leading coefficient is positive. This gives a zero in each intervening interval and one to the left. For the second bracket, divide by \(G_n\), writing its zeros as \(-c\), including \(c=0\). The quotient is
\[
                   1+z+\sum c-\sum_{c>0}\frac{c^2}{z+c}.
\]
It increases strictly from \(-\infty\) to \(+\infty\) on the components cut out by its poles, and has value 1 at 0. All its zeros are simple and negative. The bracket itself has, in addition, the zero at 0. Differentiation and multiplication by \(z\) give the induction, starting with \(G_1=A_1=z\).

Use \(c_1,\ldots,c_{n-1}>0\) for the **nonzero** root moduli of \(G_n\). We need some control on how many \(c_i\) can be close to a specified scale. Define
\[
 B_n(\eta)=\prod_i(1+c_i\eta)
   =\sum_{i=0}^{n-1}E(n,i)\frac{(n-i)!}{n!}\eta^i,\qquad
 \mu(\eta)=\sum_i\frac{c_i\eta}{1+c_i\eta}.
\]
Thus \(\mu\) is the mean index for the normalized terms of this sum. Their consecutive ratios are nonincreasing (the coefficients of a product of positive linear factors are log concave).

Here and below, elementary Eulerian coefficient bounds can be obtained as follows:
\[
 E(n,a-1)=a^n p_n(a),\qquad
           1-(n+1)e^{-n/a}\le p_n(a)\le1,\qquad p_n(a)\text{ nonincreasing in }a .
 \tag{1}
\]
Indeed, \(p_n(a)\) is the fraction of the uniform \(n\)-simplex, in \(n+1\) barycentric coordinates, on which all coordinates are \(\le1/a\). Inclusion-exclusion gives the Eulerian formula \(\sum_k(-1)^k{n+1\choose k}(a-k)_+^n\) after multiplication by \(a^n\) (equivalently, take coefficients in \((1-z)^{n+1}\sum_{a\ge1}a^nz^a=A_n(z)\)). The first union bound gives (1).

Here are quantitative bounds for later use. Throughout the disk proof \(\log n\ge1200\).
\[
 \begin{split}
 0<\eta\le10\sqrt n&:\qquad \mu(\eta)<.0021n; \tag{2}\\
 10\le T\le\sqrt n/49,\quad
 \eta=T/(1+e^T)\ \text{or}\ T e^{-T},\quad u_i=c_i\eta&:\qquad\\[-4pt]
 \#\{1/2\le u_i\le2\}&<6.2\,n/T^2,\qquad
 \sum_i\min(u_i,1/u_i)<5.4\,n/T^2 . \tag{3}
 \end{split}
\]
For (2), the ratio from \(i\) to \(i+1\) is at most
\[
                  \exp(n/(i+1))\,\eta/(n-i)
\]
by (1). At \(\lceil .002n\rceil\) this is \(<1/2\), since \(10 e^{500}/(.997\sqrt n)<1/2\). A geometric upper tail bounds the mean.

For (3) put \(s=\log(n/\eta)\) and use the tilted weights at \(\eta'=\eta e^{\pm1}\), \(s'=\log(n/\eta')\). Their means lie between
\[
                  \frac{n}{s'+.2}-11
        \quad\text{and}\quad
                  \frac{n}{s'-.2}+11.
\]
In fact, at \(i=\lceil n/(s'-.2)\rceil\) the upper ratio bound is \(<e^{-.19}\). For \(i+2\le n/(s'+.2)\) the lower ratio bound from (1) is
\[
        e^{n/(i+2)}(\eta'/n)\,[1-(n+1)e^{-n/(i+2)}]>e^{.19},
\]
since \(\eta'\le 10 e^{-9}\). The mean brackets follow by geometric tails on the two sides (a conditional tail with ratio \(e^{-.19}\) has mean excess at most \(1/(e^{.19}-1)\)). Thus the difference of the tilted means is at most \(2.4n/(s-1.2)^2+22<2.42n/T^2\), using \(s-1.2>T\) and \(n/T^2\ge2401\). The contribution to this difference at \(u=c_i\eta\) is
\[
                   \frac{e-e^{-1}}{u+1/u+e+e^{-1}} .
\]
It is \(>.42\) on \([1/2,2]\), and its product with 2.2 is at least \(\min(u,1/u)\) everywhere. This proves (3).

## 2. Disk: a real phase and its error

Use the pole expansion
\[
                H_n(x)=\sum_{k\in\mathbb Z} K\left(\frac{x-1}{\log x+2\pi i k}\right).
 \tag{4}
\]
For example, periodizing \(v^j e^{-tv}{\bf1}_{v>0}\) on the real line and evaluating its Fourier series at 0 gives \(\sum_{m\ge1}m^je^{-tm}=j!\sum_k(t+2\pi ik)^{-j-1}\) for \(\Re t>0,\ j\ge1\). The Fourier series converges absolutely. Multiplication by \((1-x)^{j+1}\) and continuation give (4), with removable values taken by limits.

At \(x=-r,\ t=-\log r,\ a=1+r\), write \(z_b=a/(t-ib)\) with \(b=\pi,3\pi,\ldots\), and \(M_b=|K(z_b)|\). The other half of the poles are conjugates. We will use
\[
        \sum_{b\ge3\pi} M_b < .3 M_\pi,\qquad
                    -\sqrt n/49\le t\le3\sqrt n .
 \tag{5}
\]
In particular when the continuous phase \(\Phi(r)=\arg K(z_\pi)\) reaches \(k\pi\), the sign is \((-1)^k\). We unwrap the phase by summing the arguments in \((0,\pi)\) of the linear factors, counting the zero factor twice.

Here are details of (5), to quantify in particular the possible near cancellation at a negative root of \(G_n\). Set \(h=\max(10,|t|)\), \(u_i=c_i h/a\), \(v=(t^2+b^2)/(t^2+\pi^2)\). Exactly,
\[
 \log(M_b/M_\pi)=-\tfrac N2\log v+
 \tfrac12\sum_i\log\left(1+\frac{b^2-\pi^2}{(t+h/u_i)^2+\pi^2}\right).
 \tag{6}
\]
For \(3\pi\le b\le10h\), each summand before the factor \(1/2\) is at most \(.11\log v\) if \(u_i\le1/16\): the denominator is \(\ge225h^2\), and \(100/[225\log(1+100/1.1)]<.11\). There are at most \(17\mu(h/a)<.036n\) other indices.

* If \(t\ge10\), the other summands are at most \(\log v\); (6) is \(\le-.42n\log v\).
* If \(|t|\le10\), the other summands are at most \(2\log(b/\pi)\), and \(\log v\ge.49\log(b/\pi)\).
* If \(t=-T\le-10\), the other summands outside \(1/2\le u_i\le2\) are at most \(4\log v\). On the exceptional interval apply (3), bounding each summand by \(2\log(b/\pi)\). Thus (6) is at most
\[
                -.37n\log v+6.2(n/T^2)\log(b/\pi).
\]

For the numerical comparisons, when \(|t|\ge10\),
\[
                t^2\log v\ge49\log(b/\pi).
\]
The ratio on the two sides without the 49 is minimized at \(|t|=10,b=3\pi\): use monotonicity in \(t^2\) of \(t^2\log v\) (or integrate \(t^2/(t^2+s)\) in \(s\)), and convexity of \(\log(t^2+b^2)\) in \(\log b\). The same comparison at 10 gives the bound used for \(|t|\le10\). These estimates give \(M_b/M_\pi\le (b/\pi)^{-2}\) in all three cases, including \(t=3\sqrt n\).

For clarity, one must switch tail bounds at large \(b\), not sum a nominal Gaussian bound out to infinity. At \(b_0=10h\),
\[
                         K(|z_{b_0}|)< e^{-n} M_\pi .
\]
Indeed \(|z_{b_0}|/|z_\pi|<.106\), and for \(u_i\le1/16\) the individual factor ratio \((c_i+|z_{b_0}|)/|c_i+z_\pi|\) is \(<.185\), using \(c_i/|z_\pi|<.066\). For the others the ratio is \(<8\) if \(|t|\le10\) or \(t\ge0\) (use the half-angle cosine). For \(t=-T\le-10\) outside \([1/2,2]\) it is \(<4\) by the modulus gap; inside that interval it is \(<3T\) by the half-angle bound. The exceptional log cost is at most \(6.2n\log(3T)/T^2<.212n\). Together \(.964\log(.185)+.036\log8+.212<-1\). Beyond \(b_0\) use the double zero factor of \(K\): the sum of \((t^2+b_0^2)/(t^2+b^2)\) over those poles is \(<100h\). This proves (5), since \(\sum_{k\ge1}(2k+1)^{-2}\le 1/9+1/6\).

## 3. Starting the disk count near zero

Small negative \(x\) cannot be included by extending (5) to arbitrary \(t>0\). Use instead the exact identity
\[
                 H_n(-r)=a\sum_{m\ge1}(-r)^m A_n(am),\qquad 0<r<1 .
 \tag{7}
\]
This follows by expanding each Eulerian polynomial at \(-r\). For \(l=1,\ldots,L=\lceil\sqrt n/3\rceil\), choose \(t_l\) by
\[
                 t_l=\sum_\lambda\frac1{l+\lambda/a},\qquad
                 a=1+e^{-t_l},
 \tag{8}
\]
where \(-\lambda\) ranges over the zeros of \(A_n\), including 0. The solution is positive and unique (the right side is nonincreasing in \(t_l\)); \(t_l\) decreases strictly with \(l\). For \(f(s)=e^{-t_ls}A_n(as)\), \(s>0\), its log has derivative 0 at \(l\). At least \(n/2\) of the \(\lambda\)'s are \(\le1\), by the reversal symmetry of \(A_n(x)/x\) and the zero at 0. Thus on \([l-1,l+1]\cap(0,\infty)\), \(-(\log f)''\ge n/[2(l+2)^2]>4.4\). The first neighbor terms in (7) are bounded relative to the peak by \(e^{-2.2}\), and subsequent ratios by the same bound, by log concavity. Hence the signs at \(e^{-t_l}\) (in the \(r\) coordinate) are \((-1)^l\).

We record the phase alignment here; just comparing a mode index with a phase divided by \(\pi\) to relative accuracy would not suffice. At \(l=L\) one has \(1.49\sqrt n<t_L\le3\sqrt n\). The mean \(\bar s\) under the density proportional to \(f(s)\) satisfies \(|\bar s-L|<.001\). Indeed on \(|u|=|s-L|\le20\) the log relative density differs from \(-C u^2/2,\ C=-(\log f)''(L)\in[4.4,9]\), by at most \(20^3 n/[3(L-20)^3]<10^{-8}\). Outside, concavity gives a relative density \(\le e^{-870-80(|u|-20)}\), using the curvature bound \(n/[2(L+21)^2]>4.4\) on the central interval. The relative integral over \(|u|\le .1\) exceeds .18; integration of \(u\) against the symmetric approximant on \([-20,20]\) gives zero. These bounds imply the claimed mean error.

Now \(K(a/t)=a\int_0^\infty e^{-ts} A_n(as)\,ds\), so with \(a\) held fixed \(\bar s=(N-\mu(t/a))/t\) at \(t=t_L\). The unwrapped phase is
\[
          N\arctan(\pi/t)-\sum_i\arctan\big(\pi/(t+a/c_i)\big)
                      \qquad(t>0).
\]
It differs from \(\pi\bar s\) by at most \(2N(\pi/t)^3\). Consequently the sign sequence from (7) ends within .005 radians of phase \(L\pi\).

## 4. Closing the disk count on a circle

Sign tests alone would not exclude extra pairs of complex zeros inside the disk. We choose a circle on which the argument-principle count agrees with them.

Put \(T_0=\sqrt n/50,\ T_0\le T\le T_0+1,\ Z=e^T/T,\ g=10^{-10}\), and define
\[
                       D=N-\#\{i:c_i>Z\}.
\]
One can select \(T=T_*\) such that
\[
            |\log(c_i/Z)|>g\quad\text{for every }i,\qquad
                 |D/T-m|<.011\quad\text{for some }m\in\mathbb Z .
 \tag{9}
\]
To see this, (3) at \(T_0\), with \(\eta=1/Z(T_0)\), bounds by \(15000e^2<111000\) the count within log distance 2. Only these indices can cause gap exclusions, of total length \(<.0001\), since \((\log Z)'=1-1/T>.99\). They also bound the change in \(D\). By (2), \(D(T_0)>.995n\). The speed of \(D(T_0)/T\) is between 2380 and 2502, so its time within .01 of an integer exceeds .018 (count the complete unit intervals). Replacing \(D(T_0)\) by \(D\) there costs \(<111000/T<.001\).

Here are the contour details. For \(x=e^{T+i\theta},\ 0\le\theta\le\pi\), set \(z(b)=(x-1)/(T+ib)\), \(b=\theta+2\pi k,\ z_0=z(\theta)\). Factor
\[
 K(z)=C_* z^D J(z),\qquad
          J(z)=\prod_{c_i<Z}(1+c_i/z)\prod_{c_i>Z}(1+z/c_i),\qquad C_*>0.
\]
By (3) the sum of \(\min(c_i/Z,Z/c_i)\) is at most 15000. For \(|b|\le gT/100\) the log of \(J(z(b))/J(z_0)\), continued along the \(b\)-segment, has absolute value bounded by
\[
                       10^{16}(|b|+\pi)/T .
 \tag{10}
\]
Indeed throughout that segment \(\big||z|/Z-1\big|<g/10\), each factor \(1+v\) has \(|v|<1-g/2\), and the sum of \(|v|\) is \(<1.01\cdot15000\). Integrate the log derivative in \(\log z\), using \(|d\log z/db|\le1/T\).

For \(k\ne0,-1\) in this range the power ratio has log modulus at most \(-500(b^2-\theta^2)\), by \(D/T^2>2380\) and the formula \((D/2)\log[(T^2+\theta^2)/(T^2+b^2)]\). Here \(|b|\ge2\pi,\ b^2-\theta^2\ge .75 b^2\). The sum of these relative errors is \(<.001\) even after (10). For \(k=-1\) the power ratio has argument, modulo \(2\pi\), within \(200D/T^3\) of \(2\pi D/T\), by the arctangent expansion. With (9) and (10), this ratio **including \(J\)** has positive real part.

For \(gT/100<|b|\le10T\), the \(J\)-ratio costs at most \(\exp(10^{16})\): in the numerator bound the log by \(12\sum\min(c_i/Z,Z/c_i)\), and in the denominator bound its negative log by \(4g^{-1}\sum\min(c_i/Z,Z/c_i)\). The power ratio is at most \(\exp(-2\cdot10^{-25}n)\), using \(g^2/10^4=10^{-24}\). These terms total \(<.001\), since \(T<\sqrt n,\ \log n\ge1200\). At \(|b|=10T\) the same bounds hold with the numerator replaced by \(K(|z(b)|)\); beyond this point the double zero power again sums the tail at cost \(<100T\). In particular, by (4),
\[
                         \Re[H_n(x)/K(z_0)]>1/2 .
 \tag{11}
\]

The unwrapped argument of \(K(z_0)\) at \(\pi\) is within .05 of \(\pi q\), where
\[
                              q=D-m.
\]
Indeed \(\arg z_0=\pi-\arctan(\pi/T)\) there. All the log factors of \(J\) use the branch real at \(\theta=0\), since \(|v|<1\). At the terminal point compare \(J(z_0)\) with \(J(-Z)>0\) using the same log derivative as in (10) over a log displacement \(<4/T\); the resulting argument is \(<4\cdot10^{16}/T\) in absolute value. This and (9) give the claimed .05 bound. The argument is also the phase used in (5), without an integer-branch ambiguity: \(z_0=(x-1)/\log x=\int_0^1 x^u\,du\) lies in the upper half-plane on the open arc, as do the shifted factors \(z_0+c_i\).

By (11) the unwrapped argument of \(H_n\), starting at 0 in argument on the positive axis, must end at \(\pi q\) exactly, since its terminal value is real. Conjugation and the argument principle therefore count \(q\) zeros, with multiplicities, inside the circle, and none on it. On the negative real radius, after the signs in (7), apply (5) successively at phases \((L+1)\pi,\ldots,(q-1)\pi\), then take the terminal sign \((-1)^q\). These phases occur in order at a choice of increasing radii by continuity; monotonicity of the phase is unnecessary. Here \(q>L+1\) by (2) and (9). This makes \(q-1\) disjoint open sign-change intervals. Finally \(H_n(0)=0,\ H_n'(0)=\sum_j a_{n,j}=n!>0\). Including this zero exhausts the disk count and proves simplicity.

## 5. Square-root exterior: the case not covered by balanced edges

In this section assume first \(\log n\ge1200\). Write \(R_n(w)=w^n H_n(1/w)\). I prove local exclusion of nonreal or multiple zeros, rather than matching ranks at the outside of the transition annulus. The nontrivial range for the proof will be
\[
                  100\sqrt n\le T\le n/C,\qquad C=e^{110}.
 \tag{12}
\]
Index the reciprocal coefficients using reversal of Eulerian rows:
\[
 R_n(w)=\sum_{a,b} E(n,a-1)E(n-a+1,b-1)w^{a+b-2},
 \tag{13}
\]
with the valid row indices understood. On the integer square \(1\le a,b\le n\) maximize
\[
                 W(a,b)=a^n b^{n-a+1}e^{-T(a+b-2)}
\]
at \((P,Q)\). Set \(S=n/T,\ D_0=n/S^2\ge10^4\). Then
\[
               .999S\le P,Q\le1.001S,\qquad S\ge C.
 \tag{14}
\]
In fact each coordinate is within 1 of the continuous scalar maximum, respectively \(n/(T+\log Q)\) and \((n-P+1)/T\) once the first coordinate is bounded. The first bound follows using \(0\le\log Q\le\log n\) and \((\log n)/T<10^{-6}\); the second follows by substitution. The maxima used here lie inside the allowed coordinate ranges (or equivalently one can first use a clipped maximum for the first bound).

For \((p,m,L')=(P,n,T+\log Q),(Q,n-P+1,T)\) define scalar weights and sums by
\[
       u_i=(1+i/p)^m e^{-L'i},\quad i\ge1-p,\qquad U(y)=\sum_i u_i(-e^y)^i ,
\]
using \(v_j,V(y)\) for the second sum. A prime below means a \(y\)-derivative. We need the following **exterior** approximation, not the supplied transition bound:
\[
 \left|F(y)-U(y)V(y)+U'(y)V'(y)/Q\right|< e^{30}/Q^2,\quad |\Re y|\le2 ,
 \qquad
 F(y)=\frac{R_n(-e^{-T+y})}{W(P,Q)(-e^y)^{P+Q-2}} .
 \tag{15}
\]
The width 2 will allow ordinary fixed-radius contours even in a double crossing.

Here is a derivation with tail bounds. Each scalar has \(u_0=1,\ u_{\pm1}\le1\), with the smaller adjacent weight \(<e^{-4900}\), since the log product is \(m\log(1-1/p^2)\le-m/p^2\). Beyond the first neighbors,
\[
                     u_i\le e^{-9000(|i|-1)}\quad(|i|\ge2)
 \tag{16}
\]
and likewise for \(v\): apply the second log difference at \(p\pm1\) and then concavity. The constants follow from (14), in particular \(m/(p+1)^2>9800\).

For \(\max(|i|,|j|)\le Q/2\), with \(a=P+i,b=Q+j\), the exact ratio of \(W\)'s is
\[
                          u_i v_j\,e^{-i\log(1+j/Q)}
\]
where \(i\) in the exponent is the **integer offset**, not the imaginary unit. The relative cost of replacing the two Eulerian factors by the powers is bounded by \(4n e^{-T/2}\) by (1), since \(n/a,(n-a+1)/b\ge T/2\). In this box the error on replacing the exponential coupling by \(1-ij/Q\) is bounded by
\[
                        (|i|+2i^2)j^2 e^{|i|}/Q^2,
\]
using \(|\log(1+s)-s|\le s^2,\ |\log(1+s)|\le2|s|\) for \(|s|\le1/2\). After summing with \(u_i v_j e^{2(|i|+|j|)}\) this costs \(<e^{15}/Q^2\): for example the two sums with factors \((|i|+2i^2)e^{3|i|}\) and \(j^2 e^{2|j|}\) are \(<130\) and \(<16\) by (16). The Eulerian replacement costs \(<4ne^{-T/2}e^{10}<Q^{-3}\).

For the true joint tail, \(\log W\) is concave on \(1\le a\le n/2,\ b\ge1\); its Hessian determinant is \([n(n-a+1)/a^2-1]/b^2\). At the mode each first partial has absolute value \(<.51D_0\), by the one-step mode inequalities \(m\log(1+1/p)\le L'\le-m\log(1-1/p)\). In the square of radius 4 about the mode the Hessian is bounded above as a quadratic form by \(-.98D_0 I\): the diagonal magnitudes exceed \(.99D_0\) by (14), and the mixed entry is \(-1/b\). Thus on the boundary \(\max(|i|,|j|)=4\), even for real offsets, the log ratio is at most
\[
              D_0[.51(|i|+|j|)-.49(i^2+j^2)]<-5D_0 .
\]
Concavity along rays now bounds the log ratio by \(-D_0\max(|i|,|j|)\) beyond this square while \(a\le n/2\). This gives a summed cost \(<Q^{-3}\) beyond radius \(Q/2\), even with the strip tilt (sum \(8d\, e^{-(D_0-4)d}\) over integer radii \(d>Q/2\)). At \(a>n/2\) use \(W(P,Q)\ge1\) and the crude per-term bound \(n^{2n}e^{-T(n/2-2)+4n}<e^{-nT/3}\). These bounds dominate the actual Eulerian tail by (1). The independent scalar tails with the linearized coupling also cost \(<Q^{-3}\) by (16). This proves (15).

### Collision test and simplicity

Each of \(U,V\) is within \(e^{-1000}\), also in its first two derivatives on \(|\Re y|\le2\), of a function
\[
                          1-r e^{s y},\qquad s\in\{-1,1\},\quad 0<r\le1
 \tag{17}
\]
(retain the larger neighbor). Suppose \(F(ib)=0,\ |b|\le\pi\), now using \(i=\sqrt{-1}\). By (15), (17), and (14), one of \(|U(ib)|,|V(ib
